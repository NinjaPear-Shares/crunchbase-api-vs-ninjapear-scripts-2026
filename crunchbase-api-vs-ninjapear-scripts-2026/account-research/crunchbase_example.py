# /// script
# dependencies = ["requests"]
# ///
import json
import os
import requests

api_key = os.environ.get("CRUNCHBASE_API_KEY", "YOUR_KEY")
headers = {"X-cb-user-key": api_key}
lookup = requests.get(
    "https://api.crunchbase.com/api/v4/entities/organizations/stripe",
    headers=headers,
    timeout=30,
)
print(json.dumps(lookup.json(), indent=2))
