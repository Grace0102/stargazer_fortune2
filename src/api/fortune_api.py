import datetime
from flask import Blueprint, jsonify, request
from utils.zodiac_helper import get_zodiac_sign, get_zodiac_info
from utils.fortune_generator import generate_daily_fortune

fortune_bp = Blueprint('fortune', __name__)

@fortune_bp.route('/daily', methods=['POST'])
def daily_fortune():
    """
    获取星座每日运势
    """
    try:
        data = request.get_json()
        
        # 获取用户输入
        if 'date' in data:
            birth_date = datetime.datetime.strptime(data['date'], '%Y-%m-%d')
            zodiac = get_zodiac_sign(birth_date)
        elif 'zodiac' in data:
            zodiac = data['zodiac']
        else:
            return jsonify({'error': '请提供出生日期或星座'}), 400
        
        # 生成每日运势
        fortune = generate_daily_fortune(zodiac)
        
        return jsonify({
            'zodiac': zodiac,
            'date': datetime.date.today().strftime('%Y-%m-%d'),
            'fortune': fortune
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@fortune_bp.route('/weekly', methods=['POST'])
def weekly_fortune():
    """
    获取星座每周运势
    """
    try:
        data = request.get_json()
        
        if 'date' in data:
            birth_date = datetime.datetime.strptime(data['date'], '%Y-%m-%d')
            zodiac = get_zodiac_sign(birth_date)
        elif 'zodiac' in data:
            zodiac = data['zodiac']
        else:
            return jsonify({'error': '请提供出生日期或星座'}), 400
        
        # 生成每周运势
        weekly_fortune_data = []
        today = datetime.date.today()
        for i in range(7):
            day = today + datetime.timedelta(days=i)
            day_fortune = generate_daily_fortune(zodiac, day)
            weekly_fortune_data.append({
                'date': day.strftime('%Y-%m-%d'),
                'day_of_week': day.strftime('%A'),
                'fortune': day_fortune
            })
        
        return jsonify({
            'zodiac': zodiac,
            'weekly_fortune': weekly_fortune_data
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@fortune_bp.route('/monthly', methods=['POST'])
def monthly_fortune():
    """
    获取星座每月运势
    """
    try:
        data = request.get_json()
        
        if 'date' in data:
            birth_date = datetime.datetime.strptime(data['date'], '%Y-%m-%d')
            zodiac = get_zodiac_sign(birth_date)
        elif 'zodiac' in data:
            zodiac = data['zodiac']
        else:
            return jsonify({'error': '请提供出生日期或星座'}), 400
        
        # 生成每月运势
        # 这里简化处理，实际应用中应该有更详细的月度分析
        fortune = generate_daily_fortune(zodiac)
        fortune['overall']['description'] = f"{zodiac}座本月整体运势分析：{fortune['overall']['description']}"
        
        return jsonify({
            'zodiac': zodiac,
            'month': datetime.date.today().strftime('%Y-%m'),
            'fortune': fortune
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500