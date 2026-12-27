import os
import json
import urllib.request
import urllib.error

WEBHOOK = os.environ.get("DISCORD_WEBHOOK")

if not WEBHOOK:
    raise RuntimeError("DISCORD_WEBHOOK absent")

def envoyer_discord(message):
    data = json.dumps({"content": message}).encode("utf-8")
    req = urllib.request.Request(
        WEBHOOK,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=20) as response:
        print("Discord :", response.status)

if __name__ == "__main__":
    envoyer_discord(
        "🟢 GPU ALERT BOT connecté.\n"
        "Surveillance prévue : Leboncoin + Vinted.\n"
        "Budget maximum : 500 €."
    )
