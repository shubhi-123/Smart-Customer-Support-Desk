from pathlib import Path
from typing import TypedDict

import joblib
from langgraph.graph import StateGraph, START, END

from backend.rag.answer_query import SmartDeskAssistant


BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_DIR = BASE_DIR / "backend" / "models"


class TicketState(TypedDict, total=False):
    query: str
    category: str
    intent: str
    category_confidence: float
    intent_confidence: float
    priority: str
    needs_review: bool
    response: str
    retrieved_sources: list
    status: str


class SmartDeskWorkflow:

    def __init__(self):

        # Load trained ML models
        self.category_model = joblib.load(
            MODEL_DIR / "category_model.joblib"
        )

        self.intent_model = joblib.load(
            MODEL_DIR / "intent_model.joblib"
        )

        # Initialize RAG assistant
        self.assistant = SmartDeskAssistant()

        # Build LangGraph workflow
        self.graph = self.build_graph()

    def classify_ticket(self, state: TicketState):

        query = state["query"]

        category = self.category_model.predict([query])[0]
        intent = self.intent_model.predict([query])[0]

        category_confidence = float(
            self.category_model.predict_proba([query]).max()
        )

        intent_confidence = float(
            self.intent_model.predict_proba([query]).max()
        )

        print("Classification completed.")

        return {
            "category": category,
            "intent": intent,
            "category_confidence": category_confidence,
            "intent_confidence": intent_confidence
        }

    
    def assess_priority(self, state: TicketState):

        query = state["query"].lower()

        # Critical: suspected account security incidents
        security_keywords = [
            "hacked",
            "unauthorized access",
            "unauthorized login",
            "did not authorize",
            "without permission",
            "someone accessed my account",
            "someone logged into my account",
            "account compromised",
            "account stolen",
            "suspicious login"
        ]

        # High: failed payments, duplicate charges and serious delivery delays
        high_keywords = [
            "deducted twice",
            "charged two times",
            "payment was deducted",
            "amount was deducted twice",
            "money was deducted twice",
            "charged twice",
            "duplicate payment",
            "double charged",
            "payment failed",
            "payment deducted",
            "money deducted",
            "money was taken",
            "card was charged",
            "order failed",
            "package is stuck",
            "expected delivery date has passed"
        ]

        # Medium: requests requiring support or follow-up
        medium_keywords = [
            "refund",
            "cancel my order",
            "cancel now",
            "cancel the order",
            "stop the order",
            "modify my order",
            "change my order",
            "order delayed",
            "package delayed",
            "not delivered",
            "track my order",
            "track my package",
            "tracking my package",
            "where is my package",
            "where can i track",
            "tracking link",
            "delivery delayed",
            "forgot my password",
            "cannot sign in",
            "cannot log in",
            "registration form",
            "registration error",
            "speak with someone",
            "support team",
            "support representative",
            "real support",
            "delivery usually require",
            "unhappy with the service",
            "complaint"
        ]

        if any(word in query for word in security_keywords):
            priority = "Critical"

        elif any(word in query for word in high_keywords):
            priority = "High"

        elif any(word in query for word in medium_keywords):
            priority = "Medium"

        else:
            priority = "Low"

        category_confidence = state["category_confidence"]
        intent_confidence = state["intent_confidence"]

        needs_review = (
            priority == "Critical"
            or category_confidence < 0.25
            or intent_confidence < 0.25
        )

        print(f"Priority: {priority}")
        print(f"Needs human review: {needs_review}")

        return {
            "priority": priority,
            "needs_review": needs_review
        }

    def generate_answer(self, state: TicketState):

        print("Generating RAG response...")

        result = self.assistant.answer(state["query"])

        return {
            "response": result["response"],
            "retrieved_sources": [
                doc["source"]
                for doc in result["retrieved_documents"]
            ],
            "status": "answered"
        }

    def human_review(self, state: TicketState):

        print("Ticket sent for human review.")

        return {
            "response": (
                "Your issue has been flagged for review by our "
                "support team. A support representative will "
                "review your request before further action."
            ),
            "retrieved_sources": [],
            "status": "pending_human_review"
        }

    def route_after_assessment(self, state: TicketState):

        if state["needs_review"]:
            return "human_review"

        return "generate_answer"

    def build_graph(self):

        workflow = StateGraph(TicketState)

        workflow.add_node(
            "classify_ticket",
            self.classify_ticket
        )

        workflow.add_node(
            "assess_priority",
            self.assess_priority
        )

        workflow.add_node(
            "generate_answer",
            self.generate_answer
        )

        workflow.add_node(
            "human_review",
            self.human_review
        )

        workflow.add_edge(START, "classify_ticket")

        workflow.add_edge(
            "classify_ticket",
            "assess_priority"
        )

        workflow.add_conditional_edges(
            "assess_priority",
            self.route_after_assessment,
            {
                "human_review": "human_review",
                "generate_answer": "generate_answer"
            }
        )

        workflow.add_edge("generate_answer", END)
        workflow.add_edge("human_review", END)

        return workflow.compile()

    def process_ticket(self, query: str):

        result = self.graph.invoke({
            "query": query
        })

        return result