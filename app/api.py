# api.py
from flask import Flask, request, jsonify, Response
from flask_cors import CORS
from dotenv import load_dotenv
from agent import ask_agent, save_history
from db_pool import get_conn, release_conn

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()
    session_id = data.get("session_id", "default")

    if not user_message:
        return jsonify({"error": "Message is required"}), 400

    try:
        answer, sources = ask_agent(user_message, session_id)
    except Exception as e:
        print(f"Error in ask_agent: {e}")
        answer = ("Sorry, our AI service is experiencing high demand right now. "
                   "Please try again in a moment.")
        sources = []

    return jsonify({
        "answer": answer,
        "sources": [chunk["id"] for _, chunk in sources]
    })


@app.route("/api/reset", methods=["POST"])
def reset():
    data = request.get_json()
    session_id = data.get("session_id", "default")
    save_history(session_id, [])
    return jsonify({"status": "reset"})


@app.route("/api/image/<phone_id>", methods=["GET"])
def get_image(phone_id):
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            "SELECT image_data, image_mime FROM knowledge_chunks WHERE id = %s",
            (phone_id,)
        )
        row = cur.fetchone()
        cur.close()
    finally:
        release_conn(conn)

    if row is None or row[0] is None:
        return jsonify({"error": "Image not found"}), 404

    image_data, mime_type = row
    return Response(bytes(image_data), mimetype=mime_type)


if __name__ == "__main__":
    app.run(debug=True, port=5000)