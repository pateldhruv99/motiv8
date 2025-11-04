from flask import Flask, jsonify, request
import random

app = Flask(__name__)

QUOTES = [
    {"id": 1, "text": "Do small things with great love. – Mother Teresa"},
    {"id": 2, "text": "The best time to plant a tree was 20 years ago. The next best time is now."},
    {"id": 3, "text": "It always seems impossible until it’s done. – Nelson Mandela"},
]

@app.route("/quote", methods=["GET"])
def get_random_quote():
    return jsonify(random.choice(QUOTES))

@app.route("/quotes", methods=["GET"])
def get_all_quotes():
    return jsonify(QUOTES)

@app.route("/quote", methods=["POST"])
def add_quote():
    data = request.get_json()
    if not data or "text" not in data:
        return jsonify({"error": "Quote text required"}), 400
    new_quote = {"id": len(QUOTES) + 1, "text": data["text"]}
    QUOTES.append(new_quote)
    return jsonify(new_quote), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
