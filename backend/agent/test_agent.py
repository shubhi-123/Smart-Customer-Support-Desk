from backend.agent.workflow import SmartDeskWorkflow


agent = SmartDeskWorkflow()

test_queries = [
    "I was charged twice for my order.",
    "Someone accessed my account without permission.",
    "How long does a refund take?",
    "Where can I track my package?"
]

for query in test_queries:

    print("\n" + "=" * 70)
    print("CUSTOMER QUERY:", query)

    result = agent.process_ticket(query)

    print("\nCATEGORY:", result["category"])
    print("INTENT:", result["intent"])

    print(
        "CATEGORY CONFIDENCE:",
        round(result["category_confidence"], 4)
    )

    print(
        "INTENT CONFIDENCE:",
        round(result["intent_confidence"], 4)
    )

    print("PRIORITY:", result["priority"])
    print("STATUS:", result["status"])

    print("\nRESPONSE:")
    print(result["response"])

    print("\nSOURCES:")
    print(result["retrieved_sources"])