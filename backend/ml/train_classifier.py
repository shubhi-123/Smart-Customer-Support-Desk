
import os
import json
import re
import time

import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_recall_fscore_support,
    classification_report,
    confusion_matrix
)


# --------------------------------------------------
# 1. PATHS AND CONFIGURATION
# --------------------------------------------------

BASE_DIR = "backend"

DATA_PATH = os.path.join(
    BASE_DIR, "data", "raw", "customer_support.csv"
)

PROCESSED_DIR = os.path.join(
    BASE_DIR, "data", "processed"
)

MODEL_DIR = os.path.join(BASE_DIR, "models")

os.makedirs(PROCESSED_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)

RANDOM_STATE = 42
TEST_SIZE = 0.20


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

print("\nLoading dataset...")

df = pd.read_csv(DATA_PATH)

required_columns = [
    "instruction",
    "category",
    "intent"
]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {column}")

print("Original dataset shape:", df.shape)


# --------------------------------------------------
# 3. CLEAN DATA
# --------------------------------------------------

df = df[required_columns].copy()

# Remove rows with missing essential fields
df = df.dropna(subset=required_columns)

# Convert fields to strings and remove whitespace
for column in required_columns:
    df[column] = df[column].astype(str).str.strip()

# Remove empty messages and labels
df = df[
    (df["instruction"] != "") &
    (df["category"] != "") &
    (df["intent"] != "")
]

# Normalize whitespace in customer messages
def clean_text(text):
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["instruction"] = df["instruction"].apply(clean_text)

# Remove duplicate customer messages to reduce
# the risk of identical text appearing in both splits
df = df.drop_duplicates(
    subset=["instruction"],
    keep="first"
)

df = df.reset_index(drop=True)

print("\nCleaned dataset shape:", df.shape)
print("Number of categories:", df["category"].nunique())
print("Number of intents:", df["intent"].nunique())


# --------------------------------------------------
# 4. CHECK CLASS DISTRIBUTION
# --------------------------------------------------

intent_counts = df["intent"].value_counts()

print("\nIntent distribution:")
print(intent_counts)

if intent_counts.min() < 2:
    raise ValueError(
        "Some intent classes have fewer than 2 samples. "
        "Review the dataset before stratified splitting."
    )


# --------------------------------------------------
# 5. SAVE CLEANED DATA
# --------------------------------------------------

processed_path = os.path.join(
    PROCESSED_DIR,
    "cleaned_customer_support.csv"
)

df.to_csv(processed_path, index=False)

print("\nCleaned dataset saved:", processed_path)


# --------------------------------------------------
# 6. TRAIN-TEST SPLIT
# --------------------------------------------------

X = df["instruction"]

y_category = df["category"]
y_intent = df["intent"]

# Stratify using intent to preserve its class distribution.
# Category distribution is also preserved where categories
# consistently correspond to intents.

X_train, X_test, y_cat_train, y_cat_test, y_int_train, y_int_test = (
    train_test_split(
        X,
        y_category,
        y_intent,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y_intent
    )
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# --------------------------------------------------
# 7. CREATE CLASSIFICATION PIPELINE
# --------------------------------------------------


def create_model():

    from sklearn.pipeline import FeatureUnion

    word_features = TfidfVectorizer(
        analyzer="word",
        ngram_range=(1, 2),
        max_features=50000,
        min_df=2,
        sublinear_tf=True
    )

    character_features = TfidfVectorizer(
        analyzer="char_wb",
        ngram_range=(3, 5),
        max_features=50000,
        min_df=2,
        sublinear_tf=True
    )

    features = FeatureUnion([
        ("word", word_features),
        ("character", character_features)
    ])

    model = Pipeline([
        ("features", features),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                random_state=RANDOM_STATE
            )
        )
    ])

    return model



# --------------------------------------------------
# 8. TRAIN AND EVALUATE
# --------------------------------------------------

def train_and_evaluate(
    model_name,
    X_train,
    X_test,
    y_train,
    y_test
):

    print(f"\nTraining {model_name} model...")

    model = create_model()

    start_time = time.perf_counter()

    model.fit(X_train, y_train)

    training_time = time.perf_counter() - start_time

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    precision, recall, macro_f1, _ = (
        precision_recall_fscore_support(
            y_test,
            predictions,
            average="macro",
            zero_division=0
        )
    )

    print(f"\n{model_name} RESULTS")
    print("-" * 45)

    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"Macro F1:  {macro_f1:.4f}")
    print(f"Training time: {training_time:.2f} seconds")

    print("\nClassification report:")
    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )

    # Save model
    model_path = os.path.join(
        MODEL_DIR,
        f"{model_name.lower()}_model.joblib"
    )

    joblib.dump(model, model_path)

    # Save confusion matrix
    labels = sorted(y_test.unique())

    matrix = confusion_matrix(
        y_test,
        predictions,
        labels=labels
    )

    matrix_df = pd.DataFrame(
        matrix,
        index=labels,
        columns=labels
    )

    matrix_path = os.path.join(
        PROCESSED_DIR,
        f"{model_name.lower()}_confusion_matrix.csv"
    )

    matrix_df.to_csv(matrix_path)

    # Save metrics
    metrics = {
        "model": model_name,
        "accuracy": float(accuracy),
        "macro_precision": float(precision),
        "macro_recall": float(recall),
        "macro_f1": float(macro_f1),
        "training_time_seconds": float(training_time),
        "training_samples": int(len(X_train)),
        "testing_samples": int(len(X_test))
    }

    metrics_path = os.path.join(
        PROCESSED_DIR,
        f"{model_name.lower()}_metrics.json"
    )

    with open(metrics_path, "w") as file:
        json.dump(metrics, file, indent=4)

    print("\nSaved model:", model_path)
    print("Saved metrics:", metrics_path)

    return model


# --------------------------------------------------
# 9. TRAIN CATEGORY MODEL
# --------------------------------------------------

category_model = train_and_evaluate(
    "category",
    X_train,
    X_test,
    y_cat_train,
    y_cat_test
)


# --------------------------------------------------
# 10. TRAIN INTENT MODEL
# --------------------------------------------------

intent_model = train_and_evaluate(
    "intent",
    X_train,
    X_test,
    y_int_train,
    y_int_test
)


# --------------------------------------------------
# 11. COMPLETE
# --------------------------------------------------

print("\n" + "=" * 50)
print("SMARTDESK ML TRAINING COMPLETED")
print("=" * 50)

print("\nModels saved in:", MODEL_DIR)
print("Evaluation results saved in:", PROCESSED_DIR)
