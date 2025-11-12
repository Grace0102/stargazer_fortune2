import datetime

# 星座信息
ZODIAC_SIGNS = {
    '白羊座': {'start_month': 3, 'start_day': 21, 'end_month': 4, 'end_day': 19, 'element': '火'},
    '金牛座': {'start_month': 4, 'start_day': 20, 'end_month': 5, 'end_day': 20, 'element': '土'},
    '双子座': {'start_month': 5, 'start_day': 21, 'end_month': 6, 'end_day': 21, 'element': '风'},
    '巨蟹座': {'start_month': 6, 'start_day': 22, 'end_month': 7, 'end_day': 22, 'element': '水'},
    '狮子座': {'start_month': 7, 'start_day': 23, 'end_month': 8, 'end_day': 22, 'element': '火'},
    '处女座': {'start_month': 8, 'start_day': 23, 'end_month': 9, 'end_day': 22, 'element': '土'},
    '天秤座': {'start_month': 9, 'start_day': 23, 'end_month': 10, 'end_day': 23, 'element': '风'},
    '天蝎座': {'start_month': 10, 'start_day': 24, 'end_month': 11, 'end_day': 22, 'element': '水'},
    '射手座': {'start_month': 11, 'start_day': 23, 'end_month': 12, 'end_day': 21, 'element': '火'},
    '摩羯座': {'start_month': 12, 'start_day': 22, 'end_month': 1, 'end_day': 19, 'element': '土'},
    '水瓶座': {'start_month': 1, 'start_day': 20, 'end_month': 2, 'end_day': 18, 'element': '风'},
    '双鱼座': {'start_month': 2, 'start_day': 19, 'end_month': 3, 'end_day': 20, 'element': '水'}
}

def get_zodiac_sign(birth_date):
    """
    根据出生日期计算星座
    """
    month = birth_date.month
    day = birth_date.day
    
    for sign, info in ZODIAC_SIGNS.items():
        if (month == info['start_month'] and day >= info['start_day']) or \
           (month == info['end_month'] and day <= info['end_day']):
            return sign
    
    # 处理跨年的情况（摩羯座）
    if (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return '摩羯座'
    
    return None

def get_zodiac_info(zodiac):
    """
    获取星座信息
    """
    return ZODIAC_SIGNS.get(zodiac, {})

# 幸运颜色映射
LUCKY_COLORS = {
    '白羊座': ['红色', '金色'],
    '金牛座': ['绿色', '粉色'],
    '双子座': ['黄色', '蓝色'],
    '巨蟹座': ['白色', '银色'],
    '狮子座': ['橙色', '金色'],
    '处女座': ['灰色', '棕色'],
    '天秤座': ['粉色', '蓝色'],
    '天蝎座': ['深红色', '黑色'],
    '射手座': ['紫色', '蓝色'],
    '摩羯座': ['棕色', '黑色'],
    '水瓶座': ['蓝色', '银色'],
    '双鱼座': ['海绿色', '紫色']
}

# 幸运数字映射
LUCKY_NUMBERS = {
    '白羊座': [1, 9, 18],
    '金牛座': [2, 6, 15],
    '双子座': [3, 5, 14],
    '巨蟹座': [2, 7, 11],
    '狮子座': [1, 5, 14],
    '处女座': [6, 15, 24],
    '天秤座': [3, 6, 9],
    '天蝎座': [4, 8, 13],
    '射手座': [3, 7, 12],
    '摩羯座': [4, 8, 13],
    '水瓶座': [4, 7, 11],
    '双鱼座': [3, 9, 12]
}

# 宜忌事项映射
DAILY_ADVICE = {
    '白羊座': {
        'do': ['适合主动出击', '适合开展新项目', '适合运动健身'],
        'avoid': ['避免冲动消费', '避免与人争执', '避免拖延']
    },
    '金牛座': {
        'do': ['适合理财规划', '适合享受美食', '适合整理收纳'],
        'avoid': ['避免频繁变动', '避免过度消费', '避免急躁']
    },
    '双子座': {
        'do': ['适合沟通交流', '适合学习新知识', '适合社交活动'],
        'avoid': ['避免言多必失', '避免三心二意', '避免轻率决定']
    },
    '巨蟹座': {
        'do': ['适合家庭聚会', '适合情感交流', '适合烹饪美食'],
        'avoid': ['避免情绪化', '避免过度敏感', '避免封闭自己']
    },
    '狮子座': {
        'do': ['适合展现才华', '适合领导团队', '适合创意发挥'],
        'avoid': ['避免自大傲慢', '避免独断专行', '避免虚荣心']
    },
    '处女座': {
        'do': ['适合精细工作', '适合健康管理', '适合制定计划'],
        'avoid': ['避免过分挑剔', '避免完美主义', '避免焦虑']
    },
    '天秤座': {
        'do': ['适合美学创作', '适合人际交往', '适合平衡协调'],
        'avoid': ['避免犹豫不决', '避免妥协过度', '避免表面功夫']
    },
    '天蝎座': {
        'do': ['适合深度思考', '适合调查研究', '适合情感专一'],
        'avoid': ['避免猜疑嫉妒', '避免报复心理', '避免过度保密']
    },
    '射手座': {
        'do': ['适合旅行探索', '适合哲学思考', '适合扩展视野'],
        'avoid': ['避免粗心大意', '避免承诺过多', '避免缺乏耐心']
    },
    '摩羯座': {
        'do': ['适合职业规划', '适合长期投资', '适合目标执行'],
        'avoid': ['避免过于严肃', '避免拒绝变化', '避免压力过大']
    },
    '水瓶座': {
        'do': ['适合创新发明', '适合公益事业', '适合独立思考'],
        'avoid': ['避免特立独行', '避免忽视情感', '避免固执己见']
    },
    '双鱼座': {
        'do': ['适合艺术创作', '适合心灵疗愈', '适合梦想规划'],
        'avoid': ['避免逃避现实', '避免感情用事', '避免缺乏主见']
    }
}
