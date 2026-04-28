# /// script
# dependencies = ["requests"]
# ///
import json
import os
import requests

api_key = os.environ.get("NINJAPEAR_API_KEY", "YOUR_API_KEY")
headers = {"Authorization": f"Bearer {api_key}"}
resp = requests.get(
    "https://nubela.co/api/v1/company/updates",
    headers=headers,
    params={"website": "https://stripe.com"},
    timeout=100,
)
print(json.dumps(resp.json(), indent=2))
