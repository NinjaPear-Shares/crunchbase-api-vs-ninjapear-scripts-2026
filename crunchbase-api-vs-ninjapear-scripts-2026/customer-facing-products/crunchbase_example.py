# /// script
# dependencies = ["requests"]
# ///
import os
import requests

api_key = os.environ.get("CRUNCHBASE_API_KEY", "YOUR_KEY")
headers = {"X-cb-user-key": api_key}
resp = requests.get(
    "https://api.crunchbase.com/api/v4/entities/organizations/crunchbase",
    headers=headers,
    timeout=30,
)
print(resp.status_code)
print(resp.text[:800])
