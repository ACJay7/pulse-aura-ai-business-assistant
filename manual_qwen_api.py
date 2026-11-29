import json
import urllib.request

payload = {
    "question": "What products does Pulse Aura sell?",
    "context": (
        "Pulse Aura is an online business selling men's gym wear "
        "and perfumes."
    )
}

request = urllib.request.Request(
    "http://127.0.0.1:8001/generate",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

print("Sending question to Qwen3...")

with urllib.request.urlopen(request, timeout=180) as response:
    result = json.loads(response.read().decode("utf-8"))

print("\nQWEN API RESPONSE:")
print(result["answer"])

print("\nModel:", result["model"])
