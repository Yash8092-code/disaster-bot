from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simple disaster FAQ knowledge base
def get_response(user_text):
    text = user_text.lower()
    if "earthquake" in text:
        return (
            "🌍 Earthquake Safety:\n"
            "- Drop, Cover, and Hold On.\n"
            "- Stay away from windows.\n"
            "- If outside, move to an open area."
        )
    elif "flood" in text:
        return (
            "🌊 Flood Safety:\n"
            "- Move to higher ground immediately.\n"
            "- Avoid walking/driving through floodwater.\n"
            "- Store clean drinking water."
        )
    elif "fire" in text:
        return (
            "🔥 Fire Safety:\n"
            "- Stay low to avoid smoke.\n"
            "- Use the stairs, not elevators.\n"
            "- Call emergency services immediately."
        )
    else:
        return (
            "🤖 I can provide safety tips about disasters like earthquakes, "
            "floods, and fires. Try asking:\n"
            "- What should I do during an earthquake?\n"
            "- Flood precautions\n"
            "- Fire safety measures"
        )

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_input = data.get("message", "")
    response = get_response(user_input)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)