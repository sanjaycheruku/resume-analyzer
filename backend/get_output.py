import requests
import json
import os

url = "http://127.0.0.1:5000/analyze"
file_path = os.path.join(os.path.dirname(__file__), "mock_resume.txt")

if not os.path.exists(file_path):
    print(f"Error: File not found at {file_path}")
    exit(1)

with open(file_path, "rb") as f:
    files = {"resume": f}
    response = requests.post(url, files=files)

if response.status_code == 200:
    print(json.dumps(response.json(), indent=4))
else:
    print(f"Error {response.status_code}: {response.text}")
