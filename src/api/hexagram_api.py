from flask import Blueprint, jsonify, request
from utils.hexagram_calculator import calculate_hexagram, generate_hexagram_analysis, generate_hexagram_compatibility_analysis, get_element_relation
import random

hexagram_bp = Blueprint('hexagram', __name__)

def calculate_compatibility_score(hexagram1, hexagram2):
    """
    计算卦象兼容性分数
    """
    # 获取五行关系
    element_relation = get_element_relation(hexagram1['element'], hexagram2['element'])
    
    # 根据五行关系计算分数
    if '相生' in element_relation:
        base_score = 80
    elif '比和' in element_relation:
        base_score = 75
    elif '相克' in element_relation:
        base_score = 60
    else:
        base_score = 70
    
    # 添加一些随机性使结果更自然
    score = base_score + random.randint(-5, 5)
    
    # 确保分数在合理范围内
    return max(50, min(100, score))

def get_compatibility_rating(score):
    """
    根据分数获取评级
    """
    if score >= 90:
        return '完美匹配'
    elif score >= 80:
        return '极佳匹配'
    elif score >= 70:
        return '良好匹配'
    elif score >= 60:
        return '一般匹配'
    return '需要努力'

@hexagram_bp.route('/by-birth', methods=['POST'])
def hexagram_by_birth():
    """
    根据出生信息生成卦象
    """
    try:
        data = request.get_json()
        
        birth_year = data.get('birth_year')
        birth_month = data.get('birth_month')
        birth_day = data.get('birth_day')
        birth_hour = data.get('birth_hour', 0)  # 24小时制，0-23
        name = data.get('name', '')
        
        if not all([birth_year, birth_month, birth_day]):
            return jsonify({'error': '请提供完整的出生年月日信息'}), 400
        
        # 计算卦象
        hexagram_data = calculate_hexagram(birth_year, birth_month, birth_day, birth_hour, name)
        
        # 生成分析
        analysis = generate_hexagram_analysis(hexagram_data)
        
        return jsonify({
            'hexagram': hexagram_data,
            'analysis': analysis
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@hexagram_bp.route('/compatibility', methods=['POST'])
def hexagram_compatibility():
    """
    基于卦象的配对分析
    """
    try:
        data = request.get_json()
        
        user1_data = data.get('user1')
        user2_data = data.get('user2')
        
        if not user1_data or not user2_data:
            return jsonify({'error': '请提供两个人的出生信息'}), 400
        
        # 计算两个人的卦象
        hexagram1 = calculate_hexagram(
            user1_data['birth_year'],
            user1_data['birth_month'],
            user1_data['birth_day'],
            user1_data.get('birth_hour', 0),
            user1_data.get('name', '')
        )
        
        hexagram2 = calculate_hexagram(
            user2_data['birth_year'],
            user2_data['birth_month'],
            user2_data['birth_day'],
            user2_data.get('birth_hour', 0),
            user2_data.get('name', '')
        )
        
        # 生成配对分析
        compatibility_analysis = generate_hexagram_compatibility_analysis(hexagram1, hexagram2)
        
        return jsonify({
            'user1': {
                'name': user1_data.get('name', ''),
                'hexagram': hexagram1
            },
            'user2': {
                'name': user2_data.get('name', ''),
                'hexagram': hexagram2
            },
            'compatibility': {
                'score': calculate_compatibility_score(hexagram1, hexagram2),
                'rating': get_compatibility_rating(calculate_compatibility_score(hexagram1, hexagram2)),
                'description': compatibility_analysis.get('overall_analysis', ''),
                'advice': compatibility_analysis.get('advice', '').split('\n'),
                'element_analysis': compatibility_analysis.get('element_relation', ''),
                'love_analysis': compatibility_analysis.get('love_analysis', ''),
                'career_analysis': compatibility_analysis.get('career_analysis', '')
            }
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500