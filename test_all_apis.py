import requests
import json

# 测试所有API接口
base_url = "http://127.0.0.1:5000/api/fortune"

# 测试每日运势
print("Testing daily fortune...")
url = f"{base_url}/daily"
headers = {"Content-Type": "application/json"}
data = {"zodiac": "白羊座"}

try:
    response = requests.post(url, headers=headers, data=json.dumps(data))
    print("Daily - Status Code:", response.status_code)
    if response.status_code == 200:
        print("Daily - Success: Response received")
    else:
        print("Daily - Error:", response.text)
except Exception as e:
    print("Daily - Error:", e)

# 测试每周运势
print("\nTesting weekly fortune...")
url = f"{base_url}/weekly"
try:
    response = requests.post(url, headers=headers, data=json.dumps(data))
    print("Weekly - Status Code:", response.status_code)
    if response.status_code == 200:
        print("Weekly - Success: Response received")
    else:
        print("Weekly - Error:", response.text)
except Exception as e:
    print("Weekly - Error:", e)

# 测试每月运势
print("\nTesting monthly fortune...")
url = f"{base_url}/monthly"
try:
    response = requests.post(url, headers=headers, data=json.dumps(data))
    print("Monthly - Status Code:", response.status_code)
    if response.status_code == 200:
        print("Monthly - Success: Response received")
    else:
        print("Monthly - Error:", response.text)
except Exception as e:
    print("Monthly - Error:", e)