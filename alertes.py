import os
import json
import urllib.request

WEBHOOK = os.environ.get("DISCORD_WEBHOOK", "").strip()

def envoyer_annonce(annonce):
    if not WEBHOOK:
        raise RuntimeError("DISCORD_WEBHOOK absent")

    message = (
        "🎮 **NOUVELLE CARTE GRAPHIQUE**\n"
        f"**Titre :** {annonce['titre']}\n"
        f"**Prix :** {annonce['prix']} €\n"
        f"**État :** {annonce.get('etat', 'Non précisé')}\n"
        f"**Lieu :** {annonce.get('lieu', 'Non précisé')}\n"
        f"**Plateforme :** {annonce['plateforme']}\n"
        f"**Lien :** {annonce['url']}"
    )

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

    with urllib.request.urlopen(req, timeout=20) as response:
        print("Annonce envoyée :", response.status)
