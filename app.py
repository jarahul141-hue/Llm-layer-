import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None
MODEL_NAME = os.environ.get("GEMINI_MODEL", "gemini-1.5-flash")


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

    if not client:
        return jsonify({"error": "Missing GEMINI_API_KEY environment variable"}), 500

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
        )
        reply = response.text or ""
        return jsonify({"reply": reply, "response": reply}), 200
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
    
