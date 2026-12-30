from backend.rag.answer_query import SmartDeskAssistant


assistant = SmartDeskAssistant()

query = "I was charged twice for my order. What should I do?"

result = assistant.answer(query)

print("\nCUSTOMER QUERY:")
print(result["query"])

print("\nGENERATED RESPONSE:")
print(result["response"])

print("\nRETRIEVED SOURCES:")
for doc in result["retrieved_documents"]:
    print("-", doc["source"])