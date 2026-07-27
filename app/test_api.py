# test_api.py
import requests

response = requests.post(
    "http://127.0.0.1:5000/api/chat",
    json={"message": "What phones do you have under 50000?", "session_id": "test1"}
)

print(response.status_code)
print(response.json())