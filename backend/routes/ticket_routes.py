from flask import Blueprint, request, jsonify

from backend.agent.workflow import SmartDeskWorkflow


ticket_bp = Blueprint("tickets", __name__)

# Initialize workflow once when the application starts
agent = SmartDeskWorkflow()


@ticket_bp.route("/tickets", methods=["POST"])
def create_ticket():

    data = request.get_json(silent=True) or {}

    query = data.get("query", "").strip()

    if not query:
        return jsonify({
            "error": "Customer query is required."
        }), 400

    try:
        result = agent.process_ticket(query)

        return jsonify({
            "query": result["query"],
            "category": result["category"],
            "intent": result["intent"],
            "category_confidence": result["category_confidence"],
            "intent_confidence": result["intent_confidence"],
            "priority": result["priority"],
            "status": result["status"],
            "response": result["response"],
            "retrieved_sources": result["retrieved_sources"]
        }), 200

    except Exception as error:
        return jsonify({
            "error": "Unable to process ticket.",
            "details": str(error)
        }), 500