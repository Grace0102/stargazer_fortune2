import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from api.fortune_api import *
from utils.zodiac_helper import get_zodiac_sign
from utils.fortune_generator import generate_daily_fortune
import datetime

# 测试生成运势
print("Testing fortune generation...")
zodiac = "白羊座"
fortune = generate_daily_fortune(zodiac)
print(f"Fortune for {zodiac}:")
print(f"Overall: {fortune['overall']['stars']} - {fortune['overall']['description']}")
print(f"Love: {fortune['love']['description']}")
print(f"Career: {fortune['career']['description']}")

# 测试API函数
print("\nTesting API function...")
from flask import Flask, jsonify, request
app = Flask(__name__)

with app.test_request_context('/api/fortune/daily', method='POST', json={'zodiac': '白羊座'}):
    result = daily_fortune()
    print("API result:", result)