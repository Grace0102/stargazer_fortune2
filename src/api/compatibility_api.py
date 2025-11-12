from flask import Blueprint, jsonify, request
from utils.compatibility_analyzer import analyze_zodiac_compatibility, analyze_business_compatibility

compatibility_bp = Blueprint('compatibility', __name__)

@compatibility_bp.route('/love', methods=['POST'])
def love_compatibility():
    """
    分析两个星座的爱情配对指数
    """
    try:
        data = request.get_json()
        
        zodiac1 = data.get('zodiac1')
        zodiac2 = data.get('zodiac2')
        
        if not zodiac1 or not zodiac2:
            return jsonify({'error': '请提供两个星座信息'}), 400
        
        # 分析爱情配对
        result = analyze_zodiac_compatibility(zodiac1, zodiac2)
        
        return jsonify({
            'zodiac1': zodiac1,
            'zodiac2': zodiac2,
            'compatibility': result
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@compatibility_bp.route('/business', methods=['POST'])
def business_compatibility():
    """
    分析两个星座的工作伙伴配对指数
    """
    try:
        data = request.get_json()
        
        zodiac1 = data.get('zodiac1')
        zodiac2 = data.get('zodiac2')
        
        if not zodiac1 or not zodiac2:
            return jsonify({'error': '请提供两个星座信息'}), 400
        
        # 分析工作伙伴配对
        result = analyze_business_compatibility(zodiac1, zodiac2)
        
        return jsonify({
            'zodiac1': zodiac1,
            'zodiac2': zodiac2,
            'compatibility': result
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500