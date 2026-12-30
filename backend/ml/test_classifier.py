
import joblib
import os

BASE_DIR = "backend/models"

category_model = joblib.load(
    os.path.join(BASE_DIR, "category_model.joblib")
)

intent_model = joblib.load(
    os.path.join(BASE_DIR, "intent_model.joblib")
)


def predict_ticket(message):

    category_probabilities = category_model.predict_proba(
        [message]
    )[0]

    intent_probabilities = intent_model.predict_proba(
        [message]
    )[0]

    category_index = category_probabilities.argmax()
    intent_index = intent_probabilities.argmax()

    category = category_model.classes_[category_index]
    intent = intent_model.classes_[intent_index]

    category_confidence = category_probabilities[category_index]
    intent_confidence = intent_probabilities[intent_index]

    print("\nCustomer message:", message)

    print("\nPredicted category:", category)
    print("Category confidence:", round(category_confidence, 4))

    print("\nPredicted intent:", intent)
    print("Intent confidence:", round(intent_confidence, 4))


if __name__ == "__main__":

    test_messages = [
        "I want to get a refund for my order",
        "Where can I track my package?",
        "I cannot log into my account",
        "My payment was deducted twice"
    ]

    for message in test_messages:
        predict_ticket(message)
        print("-" * 50)
