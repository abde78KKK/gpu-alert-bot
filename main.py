import os
import json
import urllib.request
import urllib.error

webhook = os.environ.get("DISCORD_WEBHOOK", "").strip()

if not webhook:
    raise RuntimeError("DISCORD_WEBHOOK absent")

def envoyer_discord(message):
    data = json.dumps({"content": message}).encode("utf-8")

    req = urllib.request.Request(
        webhook,
        data=data,
        headers={
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0"
},
        method="POST"
    )

    try:
        with urllib.request.urlopen(req) as response:
            print("Discord :", response.status)
    except urllib.error.HTTPError as e:
        print("Erreur Discord :", e.code)
        print("Détail :", e.read().decode("utf-8"))
        raise

envoyer_discord("🟢 GPU ALERT BOT : test de connexion")
