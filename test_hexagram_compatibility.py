import requests
import json

# 测试卦象配对分析API
url = "http://127.0.0.1:5000/api/hexagram/compatibility"
headers = {"Content-Type": "application/json"}

data = {
    "user1": {
        "name": "张三",
        "birth_year": 1990,
        "birth_month": 5,
        "birth_day": 15,
        "birth_hour": 14
    },
    "user2": {
        "name": "李四",
        "birth_year": 1992,
        "birth_month": 8,
        "birth_day": 20,
        "birth_hour": 10
    }
}

try:
    response = requests.post(url, headers=headers, data=json.dumps(data))
    print("Status Code:", response.status_code)
    if response.status_code == 200:
        result = response.json()
        print("Success: Response received")
        print("User1:", result['user1']['name'])
        print("User2:", result['user2']['name'])
        print("Compatibility Score:", result['compatibility']['score'])
        print("Compatibility Rating:", result['compatibility']['rating'])
    else:
        print("Error:", response.text)
except Exception as e:
    print("Error:", e)