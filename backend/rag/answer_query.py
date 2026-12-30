from backend.rag.retrieve import KnowledgeRetriever
from backend.services.llm_service import LLMService


class SmartDeskAssistant:

    def __init__(self):
        self.retriever = KnowledgeRetriever()
        self.llm = LLMService()

    def answer(self, query):

        results = self.retriever.search(query, top_k=3)

        context = "\n\n".join([
            f"Source: {result['source']}\n{result['text']}"
            for result in results
        ])

        response = self.llm.generate_response(
            query=query,
            context=context
        )

        return {
            "query": query,
            "retrieved_documents": results,
            "response": response
        }