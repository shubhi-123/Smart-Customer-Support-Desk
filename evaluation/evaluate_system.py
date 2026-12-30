
from pathlib import Path
import time

import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, classification_report

from backend.agent.workflow import SmartDeskWorkflow


BASE_DIR = Path(__file__).resolve().parents[1]

TEST_FILE = BASE_DIR / "evaluation" / "manual_test_cases.csv"
RESULT_FILE = BASE_DIR / "evaluation" / "evaluation_results.csv"


def main():
    test_data = pd.read_csv(TEST_FILE)

    workflow = SmartDeskWorkflow()

    results = []

    print(f"\nEvaluating {len(test_data)} test cases...\n")

    for index, row in test_data.iterrows():

        query = row["query"]

        start_time = time.perf_counter()

        # Run ML classification
        classification = workflow.classify_ticket({
            "query": query
        })

        # Run priority assessment
        assessment = workflow.assess_priority({
            "query": query,
            **classification
        })

        elapsed_time = time.perf_counter() - start_time

        category_correct = (
            classification["category"] == row["expected_category"]
        )

        intent_correct = (
            classification["intent"] == row["expected_intent"]
        )

        priority_correct = (
            assessment["priority"] == row["expected_priority"]
        )

        results.append({
            "query": query,
            "expected_category": row["expected_category"],
            "predicted_category": classification["category"],
            "category_correct": category_correct,

            "expected_intent": row["expected_intent"],
            "predicted_intent": classification["intent"],
            "intent_correct": intent_correct,

            "expected_priority": row["expected_priority"],
            "predicted_priority": assessment["priority"],
            "priority_correct": priority_correct,

            "category_confidence": classification["category_confidence"],
            "intent_confidence": classification["intent_confidence"],

            "needs_review": assessment["needs_review"],
            "processing_time_seconds": round(elapsed_time, 4)
        })

        print(
            f"{index + 1:02d}/{len(test_data)} | "
            f"Category: {'PASS' if category_correct else 'FAIL'} | "
            f"Intent: {'PASS' if intent_correct else 'FAIL'} | "
            f"Priority: {'PASS' if priority_correct else 'FAIL'}"
        )

    results_df = pd.DataFrame(results)

    results_df.to_csv(RESULT_FILE, index=False)

    # Calculate evaluation metrics
    category_accuracy = accuracy_score(
        results_df["expected_category"],
        results_df["predicted_category"]
    )

    intent_accuracy = accuracy_score(
        results_df["expected_intent"],
        results_df["predicted_intent"]
    )

    priority_accuracy = accuracy_score(
        results_df["expected_priority"],
        results_df["predicted_priority"]
    )

    category_f1 = f1_score(
        results_df["expected_category"],
        results_df["predicted_category"],
        average="macro",
        zero_division=0
    )

    intent_f1 = f1_score(
        results_df["expected_intent"],
        results_df["predicted_intent"],
        average="macro",
        zero_division=0
    )

    print("\n========== EVALUATION SUMMARY ==========")

    print(f"Total test cases: {len(results_df)}")

    print(f"\nCategory accuracy: {category_accuracy:.4f}")
    print(f"Category macro F1: {category_f1:.4f}")

    print(f"\nIntent accuracy: {intent_accuracy:.4f}")
    print(f"Intent macro F1: {intent_f1:.4f}")

    print(f"\nPriority accuracy: {priority_accuracy:.4f}")

    print(
        "\nAverage classification and priority time:",
        round(results_df["processing_time_seconds"].mean(), 4),
        "seconds"
    )

    print(
        "\nHuman review cases:",
        results_df["needs_review"].sum()
    )

    print("\nCategory classification report:")
    print(classification_report(
        results_df["expected_category"],
        results_df["predicted_category"],
        zero_division=0
    ))

    print("\nIntent classification report:")
    print(classification_report(
        results_df["expected_intent"],
        results_df["predicted_intent"],
        zero_division=0
    ))

    print(f"\nDetailed results saved to: {RESULT_FILE}")


if __name__ == "__main__":
    main()
