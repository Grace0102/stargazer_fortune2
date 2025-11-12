import sys
import os

# 将src目录添加到Python路径中
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from utils.zodiac_helper import get_zodiac_sign
from utils.fortune_generator import generate_daily_fortune
from utils.compatibility_analyzer import analyze_zodiac_compatibility, analyze_business_compatibility
from utils.hexagram_calculator import calculate_hexagram, generate_hexagram_analysis

def test_zodiac_calculation():
    """测试星座计算功能"""
    print("=== 测试星座计算功能 ===")
    from datetime import datetime
    
    # 测试几个不同的日期
    test_dates = [
        datetime(1990, 3, 25),  # 白羊座
        datetime(1995, 7, 15),  # 巨蟹座
        datetime(2000, 12, 25), # 摩羯座
    ]
    
    for date in test_dates:
        zodiac = get_zodiac_sign(date)
        print(f"{date.strftime('%Y-%m-%d')} 出生的人是 {zodiac}")
    print()

def test_fortune_generation():
    """测试运势生成功能"""
    print("=== 测试运势生成功能 ===")
    zodiacs = ['白羊座', '巨蟹座', '天秤座']
    
    for zodiac in zodiacs:
        fortune = generate_daily_fortune(zodiac)
        print(f"{zodiac} 运势:")
        print(f"  整体运势: {fortune['overall']['stars']}")
        print(f"  爱情运势: {fortune['love']['rating']}")
        print(f"  事业运势: {fortune['career']['rating']}")
        print(f"  财运: {fortune['wealth']['rating']}")
        print(f"  健康运势: {fortune['health']['rating']}")
        print(f"  幸运颜色: {fortune['lucky']['color']}")
        print(f"  幸运数字: {fortune['lucky']['number']}")
        print()

def test_compatibility_analysis():
    """测试配对分析功能"""
    print("=== 测试星座配对分析功能 ===")
    
    # 爱情配对测试
    love_result = analyze_zodiac_compatibility('白羊座', '狮子座')
    print(f"白羊座 ❤️ 狮子座 爱情配对:")
    print(f"  匹配指数: {love_result['score']}")
    print(f"  评级: {love_result['rating']}")
    print(f"  描述: {love_result['description']}")
    print()
    
    # 事业配对测试
    business_result = analyze_business_compatibility('金牛座', '处女座')
    print(f"金牛座 👥 处女座 事业配对:")
    print(f"  匹配指数: {business_result['score']}")
    print(f"  评级: {business_result['rating']}")
    print(f"  描述: {business_result['description']}")
    print()

def test_hexagram_calculation():
    """测试卦象计算功能"""
    print("=== 测试卦象计算功能 ===")
    
    # 计算卦象
    hexagram = calculate_hexagram(1990, 5, 15, 14, '张三')
    print(f"张三 (1990年5月15日14时出生) 的卦象:")
    print(f"  干支: {hexagram['gan_zhi']}")
    print(f"  五行: {hexagram['element']}")
    print(f"  上卦: {hexagram['upper_trigram']['chinese']} ({hexagram['upper_trigram']['symbol']})")
    print(f"  下卦: {hexagram['lower_trigram']['chinese']} ({hexagram['lower_trigram']['symbol']})")
    print(f"  六十四卦: {hexagram['hexagram']['name']} ({hexagram['hexagram']['chinese']})")
    print()

def test_hexagram_analysis():
    """测试卦象分析功能"""
    print("=== 测试卦象分析功能 ===")
    
    # 计算并分析卦象
    hexagram = calculate_hexagram(1990, 5, 15, 14, '张三')
    analysis = generate_hexagram_analysis(hexagram)
    
    print("卦象分析结果:")
    print(f"  爱情分析: {analysis['love'][:100]}...")
    print(f"  事业分析: {analysis['career'][:100]}...")
    print(f"  五行分析: {analysis['element'][:100]}...")
    print()

if __name__ == '__main__':
    print("星运先知功能测试")
    print("=" * 50)
    
    test_zodiac_calculation()
    test_fortune_generation()
    test_compatibility_analysis()
    test_hexagram_calculation()
    test_hexagram_analysis()
    
    print("所有测试完成!")