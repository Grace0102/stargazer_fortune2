import random

# 星座元素属性
ZODIAC_ELEMENTS = {
    '白羊座': '火',
    '金牛座': '土',
    '双子座': '风',
    '巨蟹座': '水',
    '狮子座': '火',
    '处女座': '土',
    '天秤座': '风',
    '天蝎座': '水',
    '射手座': '火',
    '摩羯座': '土',
    '水瓶座': '风',
    '双鱼座': '水'
}

# 星座特性描述
ZODIAC_TRAITS = {
    '白羊座': {'character': '果断', 'approach': '主动积极', 'strength': '领导力', 'challenge': '急躁'},
    '金牛座': {'character': '稳重', 'approach': '踏实可靠', 'strength': '持久力', 'challenge': '固执'},
    '双子座': {'character': '灵活', 'approach': '善于沟通', 'strength': '适应力', 'challenge': '多变'},
    '巨蟹座': {'character': '温柔', 'approach': '情感丰富', 'strength': '同理心', 'challenge': '敏感'},
    '狮子座': {'character': '自信', 'approach': '热情大方', 'strength': '魅力', 'challenge': '自大'},
    '处女座': {'character': '细致', 'approach': '精益求精', 'strength': '分析力', 'challenge': '挑剔'},
    '天秤座': {'character': '平衡', 'approach': '协调和谐', 'strength': '社交力', 'challenge': '犹豫'},
    '天蝎座': {'character': '深沉', 'approach': '洞察深刻', 'strength': '洞察力', 'challenge': '猜疑'},
    '射手座': {'character': '自由', 'approach': '乐观开朗', 'strength': '探索力', 'challenge': '冲动'},
    '摩羯座': {'character': '务实', 'approach': '目标导向', 'strength': '执行力', 'challenge': '严肃'},
    '水瓶座': {'character': '创新', 'approach': '独特思维', 'strength': '创造力', 'challenge': '疏离'},
    '双鱼座': {'character': '感性', 'approach': '直觉敏锐', 'strength': '共情力', 'challenge': '逃避'}
}

def analyze_zodiac_compatibility(zodiac1, zodiac2):
    """
    分析两个星座的爱情配对指数
    """
    # 获取星座元素
    element1 = ZODIAC_ELEMENTS.get(zodiac1)
    element2 = ZODIAC_ELEMENTS.get(zodiac2)
    
    # 计算匹配分数（1-100）
    compatibility_score = calculate_compatibility_score(zodiac1, zodiac2)
    
    # 生成配对描述
    description = generate_love_description(zodiac1, zodiac2, element1, element2, compatibility_score)
    
    # 生成建议
    advice = generate_love_advice(zodiac1, zodiac2, element1, element2)
    
    return {
        'score': compatibility_score,
        'rating': get_compatibility_rating(compatibility_score),
        'description': description,
        'advice': advice
    }

def analyze_business_compatibility(zodiac1, zodiac2):
    """
    分析两个星座的工作伙伴配对指数
    """
    # 获取星座元素
    element1 = ZODIAC_ELEMENTS.get(zodiac1)
    element2 = ZODIAC_ELEMENTS.get(zodiac2)
    
    # 计算工作匹配分数（1-100）
    compatibility_score = calculate_business_compatibility_score(zodiac1, zodiac2)
    
    # 生成工作配对描述
    description = generate_business_description(zodiac1, zodiac2, element1, element2, compatibility_score)
    
    # 生成工作建议
    advice = generate_business_advice(zodiac1, zodiac2, element1, element2)
    
    return {
        'score': compatibility_score,
        'rating': get_compatibility_rating(compatibility_score),
        'description': description,
        'advice': advice
    }

def calculate_compatibility_score(zodiac1, zodiac2):
    """
    计算爱情匹配分数
    """
    # 基础分数
    base_score = 50
    
    # 元素相性影响
    element1 = ZODIAC_ELEMENTS.get(zodiac1)
    element2 = ZODIAC_ELEMENTS.get(zodiac2)
    
    if element1 == element2:
        # 同元素：+10分
        base_score += 10
    elif (element1 == '火' and element2 == '风') or (element1 == '风' and element2 == '火'):
        # 火风相配：+15分
        base_score += 15
    elif (element1 == '水' and element2 == '土') or (element1 == '土' and element2 == '水'):
        # 水土相配：+12分
        base_score += 12
    elif (element1 == '火' and element2 == '土') or (element1 == '土' and element2 == '火'):
        # 火土相克：-10分
        base_score -= 10
    elif (element1 == '水' and element2 == '火') or (element1 == '火' and element2 == '水'):
        # 水火相克：-15分
        base_score -= 15
    
    # 特定星座配对修正
    special_combinations = {
        ('白羊座', '狮子座'): 15,  # 火象组合
        ('狮子座', '白羊座'): 15,
        ('射手座', '白羊座'): 12,
        ('白羊座', '射手座'): 12,
        ('金牛座', '处女座'): 18,  # 土象组合
        ('处女座', '金牛座'): 18,
        ('金牛座', '摩羯座'): 16,
        ('摩羯座', '金牛座'): 16,
        ('双子座', '天秤座'): 20,  # 风象组合
        ('天秤座', '双子座'): 20,
        ('双子座', '水瓶座'): 15,
        ('水瓶座', '双子座'): 15,
        ('巨蟹座', '天蝎座'): 18,  # 水象组合
        ('天蝎座', '巨蟹座'): 18,
        ('巨蟹座', '双鱼座'): 16,
        ('双鱼座', '巨蟹座'): 16,
        ('白羊座', '巨蟹座'): -10,  # 火水相克
        ('巨蟹座', '白羊座'): -10,
        ('金牛座', '天蝎座'): -12,  # 土水相克
        ('天蝎座', '金牛座'): -12,
        ('双子座', '射手座'): 8,  # 风火组合
        ('射手座', '双子座'): 8,
        ('处女座', '双鱼座'): 10,  # 土水组合
        ('双鱼座', '处女座'): 10,
    }
    
    combination_key = (zodiac1, zodiac2)
    if combination_key in special_combinations:
        base_score += special_combinations[combination_key]
    
    # 确保分数在合理范围内
    return max(1, min(100, base_score + random.randint(-10, 10)))

def calculate_business_compatibility_score(zodiac1, zodiac2):
    """
    计算工作匹配分数
    """
    # 基础分数
    base_score = 50
    
    # 元素相性影响
    element1 = ZODIAC_ELEMENTS.get(zodiac1)
    element2 = ZODIAC_ELEMENTS.get(zodiac2)
    
    if element1 == element2:
        # 同元素：+8分
        base_score += 8
    elif (element1 == '火' and element2 == '土') or (element1 == '土' and element2 == '火'):
        # 火土相配（火激发土的潜能）：+12分
        base_score += 12
    elif (element1 == '风' and element2 == '土') or (element1 == '土' and element2 == '风'):
        # 风土相配（风促进土的成长）：+10分
        base_score += 10
    elif (element1 == '水' and element2 == '火') or (element1 == '火' and element2 == '水'):
        # 水火相克：-12分
        base_score -= 12
    elif (element1 == '风' and element2 == '火') or (element1 == '火' and element2 == '风'):
        # 风火相配（风助火势）：+14分
        base_score += 14
    
    # 特定星座配对修正（工作场景）
    special_combinations = {
        ('白羊座', '狮子座'): 12,  # 火象领导组合
        ('狮子座', '白羊座'): 12,
        ('处女座', '摩羯座'): 20,  # 土象执行组合
        ('摩羯座', '处女座'): 20,
        ('双子座', '天秤座'): 18,  # 风象沟通组合
        ('天秤座', '双子座'): 18,
        ('巨蟹座', '双鱼座'): 15,  # 水象情感组合
        ('双鱼座', '巨蟹座'): 15,
        ('射手座', '水瓶座'): 14,  # 自由创新组合
        ('水瓶座', '射手座'): 14,
        ('金牛座', '处女座'): 16,  # 稳健细致组合
        ('处女座', '金牛座'): 16,
        ('白羊座', '天蝎座'): -10,  # 领导与深度冲突
        ('天蝎座', '白羊座'): -10,
        ('双子座', '巨蟹座'): -8,  # 理性与感性冲突
        ('巨蟹座', '双子座'): -8,
    }
    
    combination_key = (zodiac1, zodiac2)
    if combination_key in special_combinations:
        base_score += special_combinations[combination_key]
    
    # 确保分数在合理范围内
    return max(1, min(100, base_score + random.randint(-8, 8)))

def get_compatibility_rating(score):
    """
    根据分数返回评级
    """
    if score >= 85:
        return '完美匹配'
    elif score >= 70:
        return '非常匹配'
    elif score >= 55:
        return '比较匹配'
    elif score >= 40:
        return '一般匹配'
    else:
        return '不太匹配'

def generate_love_description(zodiac1, zodiac2, element1, element2, score):
    """
    生成爱情配对描述
    """
    trait1 = ZODIAC_TRAITS[zodiac1]
    trait2 = ZODIAC_TRAITS[zodiac2]
    
    # 根据分数生成描述
    if score >= 85:
        desc = f"{zodiac1}与{zodiac2}是天作之合，{trait1['approach']}的{zodiac1}与{trait2['approach']}的{zodiac2}在情感上高度契合。"
    elif score >= 70:
        desc = f"{zodiac1}与{zodiac2}有很好的情感共鸣，{trait1['character']}的{zodiac1}能够欣赏{trait2['character']}的{zodiac2}。"
    elif score >= 55:
        desc = f"{zodiac1}与{zodiac2}性格互补，{trait1['strength']}的{zodiac1}可以补充{trait2['challenge']}的{zodiac2}。"
    elif score >= 40:
        desc = f"{zodiac1}与{zodiac2}需要更多磨合，{trait1['approach']}的{zodiac1}与{trait2['approach']}的{zodiac2}在某些方面存在差异。"
    else:
        desc = f"{zodiac1}与{zodiac2}性格差异较大，{trait1['challenge']}的{zodiac1}与{trait2['challenge']}的{zodiac2}需要付出更多努力才能和谐相处。"
    
    # 添加元素相性描述
    if element1 == element2:
        desc += f"同属{element1}象星座，彼此理解更加深刻。"
    elif (element1 == '火' and element2 == '风') or (element1 == '风' and element2 == '火'):
        desc += "火风相配，能相互激发活力与创意。"
    elif (element1 == '水' and element2 == '土') or (element1 == '土' and element2 == '水'):
        desc += "水土相配，能营造稳定温馨的关系。"
    elif (element1 == '火' and element2 == '土') or (element1 == '土' and element2 == '火'):
        desc += "火土相配需要平衡，火的热情与土的稳重需要磨合。"
    elif (element1 == '水' and element2 == '火') or (element1 == '火' and element2 == '水'):
        desc += "水火相克，需要更多的包容与理解。"
    
    return desc

def generate_business_description(zodiac1, zodiac2, element1, element2, score):
    """
    生成工作配对描述
    """
    trait1 = ZODIAC_TRAITS[zodiac1]
    trait2 = ZODIAC_TRAITS[zodiac2]
    
    # 根据分数生成描述
    if score >= 85:
        desc = f"{zodiac1}与{zodiac2}是完美的工作伙伴，{trait1['strength']}的{zodiac1}与{trait2['strength']}的{zodiac2}能创造巨大价值。"
    elif score >= 70:
        desc = f"{zodiac1}与{zodiac2}在工作中配合默契，{trait1['approach']}的{zodiac1}能与{trait2['approach']}的{zodiac2}形成良好协作。"
    elif score >= 55:
        desc = f"{zodiac1}与{zodiac2}在工作中可以互补，{trait1['character']}的{zodiac1}与{trait2['character']}的{zodiac2}能形成有效配合。"
    elif score >= 40:
        desc = f"{zodiac1}与{zodiac2}在合作中需要磨合，{trait1['approach']}的{zodiac1}与{trait2['approach']}的{zodiac2}在工作方式上有所不同。"
    else:
        desc = f"{zodiac1}与{zodiac2}在工作风格上差异较大，{trait1['challenge']}的{zodiac1}与{trait2['challenge']}的{zodiac2}需要特别注意沟通方式。"
    
    # 添加元素相性描述
    if element1 == element2:
        desc += f"同属{element1}象星座，在工作理念上更容易达成一致。"
    elif (element1 == '火' and element2 == '土') or (element1 == '土' and element2 == '火'):
        desc += "火土相配，火的创新与土的执行相结合，能产生强大动力。"
    elif (element1 == '风' and element2 == '土') or (element1 == '土' and element2 == '风'):
        desc += "风土相配，风的创意与土的实践相结合，适合创新项目。"
    elif (element1 == '水' and element2 == '火') or (element1 == '火' and element2 == '水'):
        desc += "水火相克，在工作上可能产生冲突，需要建立有效沟通机制。"
    elif (element1 == '风' and element2 == '火') or (element1 == '火' and element2 == '风'):
        desc += "风火相配，创意与激情结合，适合需要创新和活力的项目。"
    
    return desc

def generate_love_advice(zodiac1, zodiac2, element1, element2):
    """
    生成爱情建议
    """
    advice_list = []
    
    # 根据元素生成建议
    if element1 == element2:
        advice_list.append(f"同属{element1}象星座，你们有相似的价值观和生活方式，继续保持这种默契。")
    elif (element1 == '火' and element2 == '风') or (element1 == '风' and element2 == '火'):
        advice_list.append("火风相配，你们的关系充满活力，但要避免过于急躁，给彼此一些稳定感。")
    elif (element1 == '水' and element2 == '土') or (element1 == '土' and element2 == '水'):
        advice_list.append("水土相配，你们能营造温馨的家庭氛围，注意在稳定中寻求一些变化。")
    elif (element1 == '火' and element2 == '土') or (element1 == '土' and element2 == '火'):
        advice_list.append("火土相配需要平衡，火的热情与土的稳重要相互尊重，找到中间点。")
    elif (element1 == '水' and element2 == '火') or (element1 == '火' and element2 == '水'):
        advice_list.append("水火相克，需要更多的包容与理解，学会在冲突中寻找共同点。")
    
    # 添加星座特有建议
    if (zodiac1 in ['白羊座', '狮子座', '射手座'] and zodiac2 in ['白羊座', '狮子座', '射手座']) or \
       (zodiac2 in ['白羊座', '狮子座', '射手座'] and zodiac1 in ['白羊座', '狮子座', '射手座']):
        advice_list.append("两个火象星座在一起，热情高涨，但要注意避免同时爆发情绪，学会冷静沟通。")
    elif (zodiac1 in ['金牛座', '处女座', '摩羯座'] and zodiac2 in ['金牛座', '处女座', '摩羯座']) or \
          (zodiac2 in ['金牛座', '处女座', '摩羯座'] and zodiac1 in ['金牛座', '处女座', '摩羯座']):
        advice_list.append("两个土象星座在一起，关系稳定，但要适当增加一些浪漫和变化，避免过于沉闷。")
    elif (zodiac1 in ['双子座', '天秤座', '水瓶座'] and zodiac2 in ['双子座', '天秤座', '水瓶座']) or \
          (zodiac2 in ['双子座', '天秤座', '水瓶座'] and zodiac1 in ['双子座', '天秤座', '水瓶座']):
        advice_list.append("两个风象星座在一起，思想交流丰富，但要避免过于理性，多关注情感层面。")
    elif (zodiac1 in ['巨蟹座', '天蝎座', '双鱼座'] and zodiac2 in ['巨蟹座', '天蝎座', '双鱼座']) or \
          (zodiac2 in ['巨蟹座', '天蝎座', '双鱼座'] and zodiac1 in ['巨蟹座', '天蝎座', '双鱼座']):
        advice_list.append("两个水象星座在一起，情感共鸣强烈，但要避免过于敏感，保持一定的理性。")
    
    return random.sample(advice_list, min(len(advice_list), 3))

def generate_business_advice(zodiac1, zodiac2, element1, element2):
    """
    生成工作建议
    """
    advice_list = []
    
    # 根据元素生成建议
    if element1 == element2:
        advice_list.append(f"同属{element1}象星座，在工作理念上更容易达成一致，可以充分发挥共同优势。")
    elif (element1 == '火' and element2 == '土') or (element1 == '土' and element2 == '火'):
        advice_list.append("火土相配，火的创新想法与土的实际执行能力相结合，可以创造卓越成果。")
    elif (element1 == '风' and element2 == '土') or (element1 == '土' and element2 == '风'):
        advice_list.append("风土相配，风的创意想法与土的实践能力相结合，适合推进创新项目。")
    elif (element1 == '水' and element2 == '火') or (element1 == '火' and element2 == '水'):
        advice_list.append("水火相克，在工作中可能产生冲突，建议建立明确的分工和沟通机制。")
    elif (element1 == '风' and element2 == '火') or (element1 == '火' and element2 == '风'):
        advice_list.append("风火相配，创意与激情结合，适合需要创新和活力的工作项目。")
    
    # 添加星座特有建议
    if (zodiac1 in ['白羊座', '狮子座', '射手座'] and zodiac2 in ['金牛座', '处女座', '摩羯座']) or \
       (zodiac2 in ['白羊座', '狮子座', '射手座'] and zodiac1 in ['金牛座', '处女座', '摩羯座']):
        advice_list.append("火象与土象组合，一个负责创新想法，一个负责实际执行，分工明确可提高效率。")
    elif (zodiac1 in ['双子座', '天秤座', '水瓶座'] and zodiac2 in ['巨蟹座', '天蝎座', '双鱼座']) or \
          (zodiac2 in ['双子座', '天秤座', '水瓶座'] and zodiac1 in ['巨蟹座', '天蝎座', '双鱼座']):
        advice_list.append("风象与水象组合，理性思考与感性洞察相结合，适合需要创意与同理心的工作。")
    
    return random.sample(advice_list, min(len(advice_list), 3))