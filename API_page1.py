import os
import requests

url = "https://api.example.com/v1/orders"
headers = {
    "Authorization": f"Bearer {os.environ['API_TOKEN']}",
    "Accept": "application/json",
}
params = {
    "date": "2026-06-26",
    "page": 1,
    "page_size": 100,
}

response = requests.get(url, headers=headers, params=params, timeout=30)
response.raise_for_status()
payload = response.json()