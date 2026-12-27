import os
import json
import urllib.request
import urllib.error

webhook = os.environ.get("DISCORD_WEBHOOK", "").strip()

print("Webhook présent :", bool(webhook))
print("Début de l'adresse :", webhook[:35])

message = {"content": "✅ Test GPU Bot : connexion réussie !"}

data = json.dumps(message).encode("utf-8")

request = urllib.request.Request(
    webhook,
    data=data,
    headers={
        "Content-Type": "application/json",
        "User-Agent": "GPUAlertBot/1.0"
    },
    method="POST"
)

try:
    with urllib.request.urlopen(request) as response:
        print("Succès :", response.status)
except urllib.error.HTTPError as error:
    print("Erreur HTTP :", error.code)
    print("Réponse Discord :", error.read().decode())
    raise
