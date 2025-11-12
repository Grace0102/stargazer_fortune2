import random
from datetime import date
from utils.zodiac_helper import LUCKY_COLORS, LUCKY_NUMBERS, DAILY_ADVICE

def generate_daily_fortune(zodiac, target_date=None):
    """
    生成每日运势
    """
    if target_date is None:
        target_date = date.today()
    
    # 随机生成整体评星（1-5星）
    overall_rating = random.randint(1, 5)
    stars = '★' * overall_rating + '☆' * (5 - overall_rating)
    
    # 获取幸运颜色
    lucky_colors = LUCKY_COLORS.get(zodiac, ['未知'])
    lucky_color = random.choice(lucky_colors)
    
    # 获取幸运数字
    lucky_numbers = LUCKY_NUMBERS.get(zodiac, [1])
    lucky_number = random.choice(lucky_numbers)
    
    # 获取宜忌事项
    daily_advice = DAILY_ADVICE.get(zodiac, {
        'do': ['保持积极心态'],
        'avoid': ['过度焦虑']
    })
    
    # 随机选择宜忌事项
    do_suggestions = random.sample(daily_advice['do'], min(2, len(daily_advice['do'])))
    avoid_suggestions = random.sample(daily_advice['avoid'], min(1, len(daily_advice['avoid'])))
    
    # 生成运势描述
    descriptions = {
        '白羊座': '今日能量充沛，适合主动出击，但需注意避免冲动决策',
        '金牛座': '今日财运平稳，适合理财规划，注意保持情绪稳定',
        '双子座': '今日沟通运佳，适合学习交流，但需专注完成任务',
        '巨蟹座': '今日情感丰富，适合家庭时光，注意情绪管理',
        '狮子座': '今日魅力四射，适合展现才华，但需避免过于强势',
        '处女座': '今日细致入微，适合处理细节工作，注意劳逸结合',
        '天秤座': '今日人缘佳，适合社交活动，注意决策果断',
        '天蝎座': '今日洞察力强，适合深度思考，注意控制情绪',
        '射手座': '今日自由洒脱，适合探索新领域，注意安全',
        '摩羯座': '今日目标明确，适合执行计划，注意适当放松',
        '水瓶座': '今日创意无限，适合创新思考，注意人际关系',
        '双鱼座': '今日感性丰富，适合艺术创作，注意现实考量'
    }
    
    description = descriptions.get(zodiac, f'{zodiac}今日运势解析')
    
    # 生成各方面的运势
    love_fortune = _generate_aspect_fortune('love', zodiac)
    career_fortune = _generate_aspect_fortune('career', zodiac)
    wealth_fortune = _generate_aspect_fortune('wealth', zodiac)
    health_fortune = _generate_aspect_fortune('health', zodiac)
    
    return {
        'overall': {
            'rating': overall_rating,
            'stars': stars,
            'description': description
        },
        'love': love_fortune,
        'career': career_fortune,
        'wealth': wealth_fortune,
        'health': health_fortune,
        'lucky': {
            'color': lucky_color,
            'number': lucky_number
        },
        'advice': {
            'do': do_suggestions,
            'avoid': avoid_suggestions
        }
    }

def _generate_aspect_fortune(aspect, zodiac):
    """
    生成特定方面的运势
    """
    ratings = ['很差', '较差', '一般', '较好', '很好']
    rating = random.choice(ratings)
    
    descriptions = {
        'love': {
            '很差': '情感波折较大，需要耐心沟通',
            '较差': '情感状态不稳定，需自我调整',
            '一般': '情感平稳，保持现状为宜',
            '较好': '情感和谐，适合深入交流',
            '很好': '桃花运旺，感情生活丰富'
        },
        'career': {
            '很差': '工作压力大，需调整策略',
            '较差': '事业发展缓慢，需积蓄力量',
            '一般': '工作平稳，按部就班即可',
            '较好': '职场运势上升，适合展现能力',
            '很好': '事业运佳，有机会获得突破'
        },
        'wealth': {
            '很差': '财务状况紧张，需谨慎理财',
            '较差': '财运一般，避免高风险投资',
            '一般': '财务平稳，合理规划开支',
            '较好': '财运不错，可适当投资',
            '很好': '财运亨通，投资收益可观'
        },
        'health': {
            '很差': '身体状态不佳，需及时就医',
            '较差': '健康状况需关注，注意休息',
            '一般': '身体健康状况一般，注意保养',
            '较好': '身体状态不错，继续保持',
            '很好': '身体健康，精力充沛'
        }
    }
    
    # 根据星座和运势方面，生成具体建议
    advice_descriptions = {
        '白羊座': {
            'love': '白羊座今日爱情运势充满活力，但需注意不要过于急躁',
            'career': '白羊座今日事业运佳，适合积极主动表现',
            'wealth': '白羊座今日财运平稳，适合大胆投资',
            'health': '白羊座今日健康运佳，适合运动健身'
        },
        '金牛座': {
            'love': '金牛座今日情感稳定，适合深造感情',
            'career': '金牛座今日事业运平稳，适合稳健发展',
            'wealth': '金牛座今日财运旺，适合理财规划',
            'health': '金牛座今日健康运势一般，注意饮食'
        },
        '双子座': {
            'love': '双子座今日感情运势多变，需沟通理解',
            'career': '双子座今日职场运佳，适合多线发展',
            'wealth': '双子座今日财运平稳，注意理性消费',
            'health': '双子座今日健康运势一般，注意劳逸结合'
        },
        '巨蟹座': {
            'love': '巨蟹座今日情感丰富，适合温馨时光',
            'career': '巨蟹座今日事业运平稳，注意情绪管理',
            'wealth': '巨蟹座今日财运一般，适合稳健理财',
            'health': '巨蟹座今日健康运佳，注意情绪'
        },
        '狮子座': {
            'love': '狮子座今日魅力四射，桃花运旺',
            'career': '狮子座今日职场运佳，适合领导角色',
            'wealth': '狮子座今日财运不错，适合投资',
            'health': '狮子座今日精力充沛，注意适度'
        },
        '处女座': {
            'love': '处女座今日感情细腻，适合深入交流',
            'career': '处女座今日事业运佳，适合精细工作',
            'wealth': '处女座今日财运平稳，注意理财',
            'health': '处女座今日健康运一般，注意保健'
        },
        '天秤座': {
            'love': '天秤座今日人缘佳，感情和谐',
            'career': '天秤座今日职场运佳，适合协调工作',
            'wealth': '天秤座今日财运平稳，避免冲动消费',
            'health': '天秤座今日健康运佳，注意平衡'
        },
        '天蝎座': {
            'love': '天蝎座今日情感深沉，适合深度交流',
            'career': '天蝎座今日职场运佳，适合深度工作',
            'wealth': '天蝎座今日财运一般，注意保守',
            'health': '天蝎座今日健康运一般，注意情绪'
        },
        '射手座': {
            'love': '射手座今日感情自由，适合拓展社交',
            'career': '射手座今日事业运佳，适合探索新领域',
            'wealth': '射手座今日财运平稳，注意理性',
            'health': '射手座今日健康运佳，适合运动'
        },
        '摩羯座': {
            'love': '摩羯座今日感情务实，适合长远规划',
            'career': '摩羯座今日事业运旺，适合目标执行',
            'wealth': '摩羯座今日财运佳，适合长期投资',
            'health': '摩羯座今日健康运一般，注意劳逸'
        },
        '水瓶座': {
            'love': '水瓶座今日感情创新，适合独特交流',
            'career': '水瓶座今日职场运佳，适合创新思维',
            'wealth': '水瓶座今日财运一般，注意理性',
            'health': '水瓶座今日健康运佳，注意心态'
        },
        '双鱼座': {
            'love': '双鱼座今日情感丰富，适合浪漫时光',
            'career': '双鱼座今日事业运一般，注意现实',
            'wealth': '双鱼座今日财运平稳，注意理财',
            'health': '双鱼座今日健康运佳，注意情绪'
        }
    }
    
    aspect_description = advice_descriptions.get(zodiac, {}).get(aspect, f'{zodiac}今日{aspect}运势')
    
    return {
        'rating': rating,
        'description': aspect_description
    }