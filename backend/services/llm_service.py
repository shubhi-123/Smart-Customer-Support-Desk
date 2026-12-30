import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()


class LLMService:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env")

        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.5-flash-lite",
            google_api_key=api_key
        )

    def generate_response(self, query, context):

        system_prompt = """
        You are SmartDesk, a professional customer support assistant.

        Answer customer questions using ONLY the provided knowledge base context.

        Rules:
        1. Do not invent policies, refund timelines, or guarantees.
        2. If the context does not contain enough information, say that
           the issue needs to be checked by the support team.
        3. Be polite, concise, and helpful.
        4. Never ask customers for passwords or OTPs.
        5. If an issue involves unauthorized account access, recommend
           immediate escalation to the security support team.
        """

        user_prompt = f"""
        CUSTOMER QUERY:
        {query}

        RETRIEVED KNOWLEDGE BASE CONTEXT:
        {context}

        Generate an appropriate customer support response.
        """

        response = self.llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ])

        if isinstance(response.content, list):
            return "\n".join(
                block["text"]
                for block in response.content
                if block.get("type") == "text"
            )

        return response.content