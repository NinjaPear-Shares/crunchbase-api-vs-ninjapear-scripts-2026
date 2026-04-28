# /// script
# dependencies = ["requests"]
# ///
import json
import os
import requests

api_key = os.environ.get("CRUNCHBASE_API_KEY", "YOUR_KEY")
headers = {"X-cb-user-key": api_key, "Content-Type": "application/json"}
url = "https://api.crunchbase.com/api/v4/searches/organizations"
payload = {
    "field_ids": ["identifier", "short_description", "rank_org_company"],
    "query": [
        {
            "type": "predicate",
            "field_id": "facet_ids",
            "operator_id": "includes",
            "values": ["company"]
        }
    ],
    "limit": 5
}

resp = requests.post(url, headers=headers, json=payload, timeout=30)
print(json.dumps(resp.json(), indent=2))
