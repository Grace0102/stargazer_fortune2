import requests
import json

# 测试API
url = "http://127.0.0.1:5000/api/fortune/daily"
headers = {"Content-Type": "application/json"}
data = {"zodiac": "白羊座"}

try:
    response = requests.post(url, headers=headers, data=json.dumps(data))
    print("Status Code:", response.status_code)
    print("Response:", response.json())
except Exception as e:
    print("Error:", e)