import requests

url = "https://httpbin.org/delay/3"

# Set headers and timeout
headers = {"Authorization": "Bearer XXXXX"}
try:
    response = requests.get(url, headers=headers, timeout=5)
    print(response.json())
except requests.exceptions.Timeout:
    print("Request timed out!")