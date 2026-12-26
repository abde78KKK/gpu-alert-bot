import os
import json
import urllib.request

webhook = os.environ.get("DISCORD_WEBHOOK")

if not webhook:
    raise RuntimeError("DISCORD_WEBHOOK non configuré")

message = {
    "content": "✅ GPU Alert Bot est connecté à Discord !"
}

data = json.dumps(message).encode("utf-8")

request = urllib.request.Request(
    webhook,
    data=data,
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(request) as response:
    print("Message envoyé :", response.status)
