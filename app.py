import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})


@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "ok", "message": "Middleware is active"}), 200


@app.route("/chat", methods=["POST"])
@app.route("/", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    prompt = (data.get("prompt") or data.get("message") or "").strip()

    if not prompt:
        return jsonify({"error": "Missing prompt"}), 400

    # Replace this placeholder with your actual LLM / model call
    reply = f"Received: {prompt}"
    return jsonify({"reply": reply, "response": reply}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
  
