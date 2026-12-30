import pandas as pd
import re

path = "backend/data/raw/customer_support.csv"

df = pd.read_csv(path)

print("\n1. FLAG DISTRIBUTION")
print(df["flags"].value_counts().head(20))

print("\n2. UNIQUE FLAG COUNT")
print(df["flags"].nunique())

print("\n3. EXAMPLES FROM EACH INTENT")

for intent in ["track_order", "track_refund", "delete_account",
               "recover_password", "cancel_order"]:

    print(f"\n--- {intent} ---")

    samples = df[df["intent"] == intent]["instruction"].head(8)

    for sample in samples:
        print("-", sample)

print("\n4. CATEGORY-INTENT MAPPING")

print(
    df.groupby("category")["intent"]
    .nunique()
    .sort_values(ascending=False)
)

print("\n5. PLACEHOLDER DISTRIBUTION")

df["has_placeholder"] = df["instruction"].str.contains(
    r"\{\{.*?\}\}",
    regex=True
)

print(df["has_placeholder"].value_counts())