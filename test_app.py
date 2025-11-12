import time
import requests

# 等待应用启动
time.sleep(3)

# 测试主页
try:
    response = requests.get('http://127.0.0.1:5000/')
    print("Homepage status:", response.status_code)
except Exception as e:
    print("Homepage error:", e)

# 测试卦象配对分析API
try:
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
    
    response = requests.post(
        'http://127.0.0.1:5000/api/hexagram/compatibility',
        json=data
    )
    print("API status:", response.status_code)
    if response.status_code == 200:
        print("API success:", response.json())
    else:
        print("API error:", response.text)
except Exception as e:
    print("API error:", e)