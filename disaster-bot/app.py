from flask import Flask, request
import requests
import os

# Get TOKEN from environment variable (safer than hardcoding)
TOKEN = os.environ.get("BOT_TOKEN")
URL = f"https://api.telegram.org/bot{TOKEN}/"

app = Flask(__name__)

# Function to send a message back to the user
def send_message(chat_id, text):
    requests.post(URL + "sendMessage", {
        "chat_id": chat_id,
        "text": text
    })

@app.route("/", methods=["POST"])
def webhook():
    data = request.get_json()

    # Make sure it’s a proper message
    if "message" in data and "text" in data["message"]:
        chat_id = data["message"]["chat"]["id"]
        user_text = data["message"]["text"].lower()

        # Simple disaster knowledge base
        if "earthquake" in user_text:
            reply = (
                "🌍 Earthquake Safety:\n"
                "- Drop, Cover, and Hold On.\n"
                "- Stay away from windows.\n"
                "- If outside, move to an open area."
            )
        elif "flood" in user_text:
            reply = (
                "🌊 Flood Safety:\n"
                "- Move to higher ground immediately.\n"
                "- Avoid walking/driving through floodwater.\n"
                "- Store clean drinking water."
            )
        elif "fire" in user_text:
            reply = (
                "🔥 Fire Safety:\n"
                "- Stay low to avoid smoke.\n"
                "- Use the stairs, not elevators.\n"
                "- Call emergency services immediately."
            )
        else:
            reply = (
                "🤖 I can provide safety tips about disasters like "
                "earthquakes, floods, and fires.\n"
                "Ask me: 'What should I do during an earthquake?'"
            )

        send_message(chat_id, reply)
    
    return {"ok": True}

@app.route("/")
def index():
    return "Disaster Bot is running!"
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)