import json
import requests

data = {
    "target": "realization",
    "type": "name",
    "text": "python",
    "dateFrom": "",
    "dateTo": "",
    "filters": [],
    "show": True
}

response = requests.post(
    "https://lukkarit.haaga-helia.fi/rest/realizations", data=json.dumps(data), timeout=15)

response_json = response.json()
courses = response_json["data"]

for course in courses:
    print(course["name"], course["code"], "٭"*5)
