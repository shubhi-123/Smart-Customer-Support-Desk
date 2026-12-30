from backend.rag.retrieve import KnowledgeRetriever


retriever = KnowledgeRetriever()

queries = [
    "I was charged twice for my order.",
    "How long does a refund take?",
    "I want to cancel my order.",
    "Someone accessed my account without permission.",
    "Where can I track my package?",
]

for query in queries:
    print("\n" + "=" * 70)
    print("CUSTOMER QUERY:", query)

    results = retriever.search(query, top_k=3)

    for i, result in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("Source:", result["source"])
        print("Similarity:", round(result["similarity"], 4))
        print("Text:", result["text"])