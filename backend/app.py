from flask import Flask, jsonify
from flask_cors import CORS

from backend.routes.ticket_routes import ticket_bp


def create_app():

    app = Flask(__name__)

    CORS(app)

    app.register_blueprint(
        ticket_bp,
        url_prefix="/api"
    )

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({
            "status": "running",
            "application": "SmartDesk"
        })

    return app


if __name__ == "__main__":

    app = create_app()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )