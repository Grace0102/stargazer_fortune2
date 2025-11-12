import time
import requests

# 等待应用启动
time.sleep(5)

# 测试应用
try:
    response = requests.get('http://127.0.0.1:5000/')
    print("Status:", response.status_code)
    if response.status_code == 200:
        print("Response:", response.text[:100])
    else:
        print("Error: App returned status", response.status_code)
except Exception as e:
    print("Error:", e)