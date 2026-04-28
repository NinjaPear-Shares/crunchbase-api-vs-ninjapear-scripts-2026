# /// script
# dependencies = ["requests"]
# ///
import json
import os
import requests

api_key = os.environ.get("NINJAPEAR_API_KEY", "YOUR_API_KEY")
headers = {"Authorization": f"Bearer {api_key}"}
url = "https://nubela.co/api/v1/customer/listing"
params = {"website": "https://stripe.com"}

resp = requests.get(url, headers=headers, params=params, timeout=100)
print(json.dumps(resp.json(), indent=2))
