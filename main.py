import os
import time
import requests
from flask import Flask
from threading import Thread

TOKEN = os.environ.get("BOT_TOKEN")
API = f"https://api.telegram.org/bot{TOKEN}/"

app = Flask(__name__)

@app.route("/")
def home():
    return "TikTok AI Studio Bot is Running!"

def bot():
    offset = None

    while True:
        try:
            data = requests.get(
                API + "getUpdates",
                params={"offset": offset, "timeout": 30}
            ).json()

            for update in data.get("result", []):
                offset = update["update_id"] + 1
                msg = update.get("message", {})
                chat = msg.get("chat", {}).get("id")
                text = msg.get("text", "")

                if not chat:
                    continue

                if text == "/start":
                    reply = (
                        "🎬 Welcome to TikTok AI Studio!\n\n"
                        "Choose your video style:\n"
                        "🌹 Sad Video\n"
                        "❤️ Love Video\n"
                        "🌹 Romantic Video\n"
                        "🔥 Attitude Video\n"
                        "😂 Funny Video"
                    )
                else:
                    reply = "Your selection: " + text

                requests.post(
                    API + "sendMessage",
                    data={"chat_id": chat, "text": reply}
                )

        except Exception as e:
            print(e)
            time.sleep(5)

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    Thread(target=bot, daemon=True).start()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
