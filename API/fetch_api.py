import requests
import json

url = "https://github.com"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print(json.dumps(data, indent=4))
else:
    print("Failed to fetch data:", response.status_code)
