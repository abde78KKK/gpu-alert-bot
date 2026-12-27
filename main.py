import os
import json
import urllib.request
from datetime import datetime

WEBHOOK = os.environ.get("DISCORD_WEBHOOK")

CARTES = [
    "RX 7800 XT",
    "RX 7900 GRE",
    "RX 7700 XT",
    "RTX 4070 SUPER",
    "RTX 4070",
]

def envoyer_discord(message):
    data = json.dumps({"content": message}).encode("utf-8")
    req = urllib.request.Request(
        WEBHOOK,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
 try:
    with urllib.request.urlopen(req) as response:
        print("Discord :", response.status)
except urllib.error.HTTPError as e:
    print("Erreur Discord :", e.code)
    print("Détail :", e.read().decode("utf-8"))
    raise

print("Bot GPU démarré")
print("Cartes surveillées :", ", ".join(CARTES))
print("Date :", datetime.now().strftime("%d/%m/%Y %H:%M"))

envoyer_discord(
    "🟢 **GPU ALERT BOT ACTIVÉ**\n"
    "Surveillance préparée pour Leboncoin et Vinted.\n"
    "Cartes : " + ", ".join(CARTES)
)
