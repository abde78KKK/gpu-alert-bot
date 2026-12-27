import os
import json
import urllib.request
import urllib.error

WEBHOOK = os.environ.get("DISCORD_WEBHOOK", "").strip()

if not WEBHOOK:
    raise RuntimeError("DISCORD_WEBHOOK absent")

def envoyer_discord(message):
    data = json.dumps({"content": message}).encode("utf-8")

    req = urllib.request.Request(
        WEBHOOK,
        data=data,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            print("Discord :", response.status)
    except urllib.error.HTTPError as e:
        print("Erreur Discord :", e.code)
        print("Détail :", e.read().decode("utf-8"))
        raise

if __name__ == "__main__":
    envoyer_discord("🟢 GPU ALERT BOT : connexion réussie")
