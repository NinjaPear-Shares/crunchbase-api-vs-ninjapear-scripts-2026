# /// script
# dependencies = ["requests"]
# ///
import json
import os
import requests

api_key = os.environ.get("CRUNCHBASE_API_KEY", "YOUR_KEY")
headers = {"X-cb-user-key": api_key}
url = "https://api.crunchbase.com/api/v4/entities/organizations/openai"
params = {"card_ids": "raised_funding_rounds"}

resp = requests.get(url, headers=headers, params=params, timeout=30)
print(json.dumps(resp.json(), indent=2))
