import datetime
import math

# 天干
HEAVENLY_STEMS = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸']
# 地支
EARTHLY_BRANCHES = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戌', '亥']
# 五行
FIVE_ELEMENTS = ['木', '木', '火', '火', '土', '土', '金', '金', '水', '水']

# 八卦对应
TRIGRAMS = {
    1: {'name': '乾', 'symbol': '☰', 'chinese': '乾为天', 'pinyin': 'qián', 'element': '金', 'direction': '西北', 'family': '父'},
    2: {'name': '兑', 'symbol': '☱', 'chinese': '兑为泽', 'pinyin': 'duì', 'element': '金', 'direction': '西', 'family': '少女'},
    3: {'name': '离', 'symbol': '☲', 'chinese': '离为火', 'pinyin': 'lí', 'element': '火', 'direction': '南', 'family': '中女'},
    4: {'name': '震', 'symbol': '☳', 'chinese': '震为雷', 'pinyin': 'zhèn', 'element': '木', 'direction': '东', 'family': '长男'},
    5: {'name': '巽', 'symbol': '☴', 'chinese': '巽为风', 'pinyin': 'xùn', 'element': '木', 'direction': '东南', 'family': '长女'},
    6: {'name': '坎', 'symbol': '☵', 'chinese': '坎为水', 'pinyin': 'kǎn', 'element': '水', 'direction': '北', 'family': '中男'},
    7: {'name': '艮', 'symbol': '☶', 'chinese': '艮为山', 'pinyin': 'gèn', 'element': '土', 'direction': '东北', 'family': '少男'},
    8: {'name': '坤', 'symbol': '☷', 'chinese': '坤为地', 'pinyin': 'kūn', 'element': '土', 'direction': '西南', 'family': '母'}
}

# 六十四卦
HEXAGRAMS = {
    (1, 1): {'name': '乾为天', 'chinese': '䷀', 'judgment': '元亨利贞', 'image': '天行健，君子以自强不息'},
    (2, 1): {'name': '天泽履', 'chinese': '䷉', 'judgment': '履虎尾，不咥人，亨', 'image': '上天下泽，履。君子以辨上下，定民志'},
    (3, 1): {'name': '天火同人', 'chinese': '䷌', 'judgment': '同人于野，亨。利涉大川，利君子贞', 'image': '天与火，同人。君子以类族辨物'},
    (4, 1): {'name': '天雷无妄', 'chinese': '䷘', 'judgment': '元亨利贞。其匪正有眚，利有攸往', 'image': '天下雷行，物与无妄。先王以茂对时，育万物'},
    (5, 1): {'name': '天风姤', 'chinese': '䷫', 'judgment': '女壮，勿用取女', 'image': '天下有风，姤。后以施命诰四方'},
    (6, 1): {'name': '天水讼', 'chinese': '䷅', 'judgment': '有孚窒惕，中吉，终凶。利见大人，不利涉大川', 'image': '天与水违行，讼。君子以作事谋始'},
    (7, 1): {'name': '天山遁', 'chinese': '䷠', 'judgment': '亨，小利贞', 'image': '天下有山，遁。君子以远小人，不恶而严'},
    (8, 1): {'name': '天地否', 'chinese': '䷋', 'judgment': '否之匪人，不利君子贞，大往小来', 'image': '天地不交，否。君子以俭德辟难，不可荣以禄'},
    (1, 2): {'name': '泽天夬', 'chinese': '䷪', 'judgment': '扬于王庭，孚号有厉。告自邑，不利即戎，利有攸往', 'image': '泽上于天，夬。君子以施禄及下，居德则忌'},
    (2, 2): {'name': '兑为泽', 'chinese': '䷹', 'judgment': '亨，利贞', 'image': '丽泽，兑。君子以朋友讲习'},
    (3, 2): {'name': '泽火革', 'chinese': '䷰', 'judgment': '己日乃孚，元亨利贞，悔亡', 'image': '泽中有火，革。君子以治历明时'},
    (4, 2): {'name': '泽雷随', 'chinese': '䷐', 'judgment': '元亨利贞，无咎', 'image': '泽中有雷，随。君子以向晦入宴息'},
    (5, 2): {'name': '泽风大过', 'chinese': '䷛', 'judgment': '栋桡，利有攸往，亨', 'image': '泽灭木，大过。君子以独立不惧，遯世无闷'},
    (6, 2): {'name': '泽水困', 'chinese': '䷮', 'judgment': '亨，贞，大人吉，无咎，有言不信', 'image': '泽无水，困。君子以致命遂志'},
    (7, 2): {'name': '泽山咸', 'chinese': '䷞', 'judgment': '亨，利贞，取女吉', 'image': '山上有泽，咸。君子以虚受人'},
    (8, 2): {'name': '泽地萃', 'chinese': '䷬', 'judgment': '亨。王假有庙，利见大人，亨，利贞，用大牲吉，利有攸往', 'image': '泽上于地，萃。君子以除戎器，戒不虞'},
    (1, 3): {'name': '火天大有', 'chinese': '䷍', 'judgment': '元亨', 'image': '火在天上，大有。君子以遏恶扬善，顺天休命'},
    (2, 3): {'name': '火泽睽', 'chinese': '䷥', 'judgment': '小事吉', 'image': '上火下泽，睽。君子以同而异'},
    (3, 3): {'name': '离为火', 'chinese': '䷝', 'judgment': '利贞，亨。畜牝牛吉', 'image': '明两作，离。大人以继明照于四方'},
    (4, 3): {'name': '火雷噬嗑', 'chinese': '䷔', 'judgment': '亨，利用狱', 'image': '雷电噬嗑。先王以明罚敕法'},
    (5, 3): {'name': '火风鼎', 'chinese': '䷱', 'judgment': '元吉亨', 'image': '木上火下，鼎。君子以正位凝命'},
    (6, 3): {'name': '火水未济', 'chinese': '䷿', 'judgment': '亨，小狐汔济，濡其尾，无攸利', 'image': '火在水上，未济。君子以慎辨物居方'},
    (7, 3): {'name': '火山旅', 'chinese': '䷷', 'judgment': '小亨，旅贞吉', 'image': '山上有火，旅。君子以明慎用刑，而不留狱'},
    (8, 3): {'name': '火地晋', 'chinese': '䷢', 'judgment': '康侯用锡马蕃庶，昼日三接', 'image': '明出地上，晋。君子以自昭明德'},
    (1, 4): {'name': '雷天大壮', 'chinese': '䷡', 'judgment': '利贞', 'image': '雷在天上，大壮。君子以非礼勿履'},
    (2, 4): {'name': '雷泽归妹', 'chinese': '䷺', 'judgment': '征凶，无攸利', 'image': '泽上有雷，归妹。君子以永终知敝'},
    (3, 4): {'name': '雷火丰', 'chinese': '䷶', 'judgment': '亨，王假之，勿忧，宜日中', 'image': '雷电皆至，丰。君子以折狱致刑'},
    (4, 4): {'name': '震为雷', 'chinese': '䷲', 'judgment': '亨。震来虩虩，笑言哑哑。震惊百里，不丧匕鬯', 'image': '洊雷，震。君子以恐惧修省'},
    (5, 4): {'name': '雷风恒', 'chinese': '䷟', 'judgment': '亨，无咎，利贞，利有攸往', 'image': '雷风，恒。君子以立不易方'},
    (6, 4): {'name': '雷水解', 'chinese': '䷧', 'judgment': '利西南，无所往，其来复吉。有攸往，夙吉', 'image': '雷雨作，解。君子以赦过宥罪'},
    (7, 4): {'name': '雷山小过', 'chinese': '䷽', 'judgment': '亨，利贞，可小事，不可大事。飞鸟遗之音，不宜上宜下，大吉', 'image': '山上有雷，小过。君子以行过乎恭，丧过乎哀，用过乎俭'},
    (8, 4): {'name': '雷地豫', 'chinese': '䷏', 'judgment': '利建侯行师', 'image': '雷出地奋，豫。先王以作乐崇德，殷荐之上帝，以配祖考'},
    (1, 5): {'name': '风天小畜', 'chinese': '䷈', 'judgment': '亨。密云不雨，自我西郊', 'image': '风行天上，小畜。君子以懿文德'},
    (2, 5): {'name': '风泽中孚', 'chinese': '䷼', 'judgment': '豚鱼吉，利涉大川，利贞', 'image': '泽上有风，中孚。君子以议狱缓死'},
    (3, 5): {'name': '风火家人', 'chinese': '䷤', 'judgment': '利女贞', 'image': '风自火出，家人。君子以言有物而行有恒'},
    (4, 5): {'name': '风雷益', 'chinese': '䷩', 'judgment': '利有攸往，利涉大川', 'image': '风雷，益。君子以见善则迁，有过则改'},
    (5, 5): {'name': '巽为风', 'chinese': '䷸', 'judgment': '小亨，利攸贞，利见大人', 'image': '随风，巽。君子以申命行事'},
    (6, 5): {'name': '风水涣', 'chinese': '䷺', 'judgment': '亨。王假有庙，利涉大川，利贞', 'image': '风行水上，涣。先王以享于帝立庙'},
    (7, 5): {'name': '风山渐', 'chinese': '䷴', 'judgment': '女归吉，利贞', 'image': '山上有木，渐。君子以居贤德善俗'},
    (8, 5): {'name': '风地观', 'chinese': '䷓', 'judgment': '盥而不荐，有孚顒若', 'image': '风行地上，观。先王以省方，观民设教'},
    (1, 6): {'name': '水天需', 'chinese': '䷄', 'judgment': '有孚光亨，贞吉。利涉大川', 'image': '云上于天，需。君子以饮食宴乐'},
    (2, 6): {'name': '水泽节', 'chinese': '䷻', 'judgment': '亨。苦节不可贞', 'image': '泽上有水，节。君子以制数度，议德行'},
    (3, 6): {'name': '水火既济', 'chinese': '䷾', 'judgment': '亨，小利贞，初吉终乱', 'image': '水在火上，既济。君子以思患而预防之'},
    (4, 6): {'name': '水雷屯', 'chinese': '䷂', 'judgment': '元亨利贞，勿用有攸往，利建侯', 'image': '云雷，屯。君子以经纶'},
    (5, 6): {'name': '水风井', 'chinese': '䷯', 'judgment': '改邑不改井，无丧无得，往来井井。汔至亦未繘井，羸其瓶，凶', 'image': '木上有水，井。君子以劳民劝相'},
    (6, 6): {'name': '坎为水', 'chinese': '䷜', 'judgment': '习坎，有孚，维心亨，行有尚', 'image': '水洊至，习坎。君子以常德行，习教事'},
    (7, 6): {'name': '水山蹇', 'chinese': '䷦', 'judgment': '利西南，不利东北，利见大人，贞吉', 'image': '山上有水，蹇。君子以反身修德'},
    (8, 6): {'name': '水地比', 'chinese': '䷇', 'judgment': '吉。原筮元永贞，无咎。不宁方来，后夫凶', 'image': '地上有水，比。先王以建万国，亲诸侯'},
    (1, 7): {'name': '山天大畜', 'chinese': '䷙', 'judgment': '利贞，不家食吉，利涉大川', 'image': '天在山中，大畜。君子以多识前言往行，以畜其德'},
    (2, 7): {'name': '山泽损', 'chinese': '䷨', 'judgment': '有孚，元吉，无咎，可贞，利有攸往。曷之用，二簋可用享', 'image': '山下有泽，损。君子以惩忿窒欲'},
    (3, 7): {'name': '山火贲', 'chinese': '䷕', 'judgment': '亨，小利有攸往', 'image': '山下有火，贲。君子以明庶政，无敢折狱'},
    (4, 7): {'name': '山雷颐', 'chinese': '䷚', 'judgment': '贞吉，观颐，自求口实', 'image': '山下有雷，颐。君子以慎言语，节饮食'},
    (5, 7): {'name': '山风蛊', 'chinese': '䷑', 'judgment': '元亨，利涉大川。先甲三日，后甲三日', 'image': '山下有风，蛊。君子以振民育德'},
    (6, 7): {'name': '山水蒙', 'chinese': '䷃', 'judgment': '亨。匪我求童蒙，童蒙求我。初筮告，再三渎，渎则不告。利贞', 'image': '山下出泉，蒙。君子以果行育德'},
    (7, 7): {'name': '艮为山', 'chinese': '䷳', 'judgment': '艮其背，不获其身，行其庭，不见其人，无咎', 'image': '兼山，艮。君子以思不出其位'},
    (8, 7): {'name': '山地剥', 'chinese': '䷖', 'judgment': '不利有攸往', 'image': '山附于地，剥。上以薄厚下，安宅'},
    (1, 8): {'name': '地天泰', 'chinese': '䷊', 'judgment': '小往大来，吉亨', 'image': '天地交，泰。后以财成天地之道，辅相天地之宜，以左右民'},
    (2, 8): {'name': '地泽临', 'chinese': '䷒', 'judgment': '元亨利贞，至于八月有凶', 'image': '泽上有地，临。君子以教思无穷，容保民无疆'},
    (3, 8): {'name': '地火明夷', 'chinese': '䷣', 'judgment': '利艰贞', 'image': '明入地中，明夷。君子以莅众，用晦而明'},
    (4, 8): {'name': '地雷复', 'chinese': '䷗', 'judgment': '亨。出入无疾，朋来无咎。反复其道，七日来复，利有攸往', 'image': '雷在地中，复。先王以至日闭关，商旅不行，后不省方'},
    (5, 8): {'name': '地风升', 'chinese': '䷭', 'judgment': '元亨，用见大人，勿恤，南征吉', 'image': '地中生木，升。君子以顺德，积小以高大'},
    (6, 8): {'name': '地水师', 'chinese': '䷆', 'judgment': '师，贞丈人吉，无咎', 'image': '地中有水，师。君子以容民畜众'},
    (7, 8): {'name': '地山谦', 'chinese': '䷎', 'judgment': '亨，君子有终', 'image': '地中有山，谦。君子以裒多益寡，称物平施'},
    (8, 8): {'name': '坤为地', 'chinese': '䷁', 'judgment': '元亨，利牝马之贞。君子有攸往，先迷后得主，利西南得朋，东北丧朋。安贞吉', 'image': '地势坤，君子以厚德载物'}
}

def calculate_hexagram(birth_year, birth_month, birth_day, birth_hour=0, name=''):
    """
    根据出生信息计算卦象
    """
    # 计算干支
    gan_index = (birth_year - 4) % 10
    zhi_index = (birth_year - 4) % 12
    gan = HEAVENLY_STEMS[gan_index]
    zhi = EARTHLY_BRANCHES[zhi_index]
    
    # 计算五行
    element = FIVE_ELEMENTS[gan_index]
    
    # 根据出生信息计算上卦和下卦
    name_value = sum(ord(c) for c in name) if name else 0
    
    # 上卦：年+月+日 除以8的余数
    upper_trigram_num = (birth_year + birth_month + birth_day) % 8
    if upper_trigram_num == 0:
        upper_trigram_num = 8
    
    # 下卦：年+月+日+时 除以8的余数
    lower_trigram_num = (birth_year + birth_month + birth_day + birth_hour) % 8
    if lower_trigram_num == 0:
        lower_trigram_num = 8
    
    # 动爻：年+月+日+时 除以6的余数
    moving_line = (birth_year + birth_month + birth_day + birth_hour) % 6
    if moving_line == 0:
        moving_line = 6
    
    # 获取八卦信息
    upper_trigram = TRIGRAMS[upper_trigram_num]
    lower_trigram = TRIGRAMS[lower_trigram_num]
    
    # 获取六十四卦信息
    hexagram_key = (lower_trigram_num, upper_trigram_num)  # 注意顺序，下卦在前
    hexagram_info = HEXAGRAMS.get(hexagram_key, {
        'name': '未知卦',
        'chinese': '未知',
        'judgment': '无',
        'image': '无'
    })
    
    return {
        'gan_zhi': f'{gan}{zhi}',
        'element': element,
        'upper_trigram': upper_trigram,
        'lower_trigram': lower_trigram,
        'hexagram': hexagram_info,
        'moving_line': moving_line,
        'birth_info': {
            'year': birth_year,
            'month': birth_month,
            'day': birth_day,
            'hour': birth_hour
        }
    }

def generate_hexagram_analysis(hexagram_data):
    """
    根据卦象生成分析
    """
    upper = hexagram_data['upper_trigram']
    lower = hexagram_data['lower_trigram']
    hexagram = hexagram_data['hexagram']
    element = hexagram_data['element']
    
    # 生成爱情分析
    love_analysis = generate_love_analysis(upper, lower, element)
    
    # 生成事业分析
    career_analysis = generate_career_analysis(upper, lower, element)
    
    # 生成五行分析
    element_analysis = generate_element_analysis(element, upper, lower)
    
    return {
        'love': love_analysis,
        'career': career_analysis,
        'element': element_analysis,
        'hexagram_meaning': hexagram['judgment'],
        'image_meaning': hexagram['image']
    }

def generate_love_analysis(upper, lower, element):
    """
    生成爱情分析
    """
    upper_name = upper['name']
    lower_name = lower['name']
    
    # 根据上卦下卦生成爱情分析
    analysis = f"根据您的卦象{upper['chinese']}({upper_name})上{lower['chinese']}({lower_name})下，"
    
    # 上卦分析
    if upper_name == '乾':
        analysis += "上卦为乾，代表刚健、主动，您在感情中可能表现得较为主动，有领导力，但需要注意不要过于强势。"
    elif upper_name == '坤':
        analysis += "上卦为坤，代表柔顺、包容，您在感情中善于包容对方，重视家庭，能营造温馨的情感氛围。"
    elif upper_name == '震':
        analysis += "上卦为震，代表行动、冲动，您在感情中充满活力，但也可能情绪波动较大，需要学会控制情绪。"
    elif upper_name == '巽':
        analysis += "上卦为巽，代表顺从、灵活，您在感情中善于适应对方，但也要保持自己的独立性。"
    elif upper_name == '坎':
        analysis += "上卦为坎，代表智慧、挑战，您在感情中善于洞察对方内心，但也可能过于敏感多疑。"
    elif upper_name == '离':
        analysis += "上卦为离，代表光明、热情，您在感情中充满热情，善于表达爱意，是很好的情感引导者。"
    elif upper_name == '艮':
        analysis += "上卦为艮，代表稳重、停止，您在感情中较为稳重，重视长期关系，但有时可能过于保守。"
    elif upper_name == '兑':
        analysis += "上卦为兑，代表喜悦、交流，您在感情中善于沟通，能为关系带来欢乐，是很好的情感调节者。"
    
    # 下卦分析
    if lower_name == '乾':
        analysis += f"下卦为{lower_name}，说明您感情的基础是建立在自强不息、积极向上的态度上。"
    elif lower_name == '坤':
        analysis += f"下卦为{lower_name}，说明您感情的基础是建立在温暖包容、稳重可靠的根基上。"
    elif lower_name == '震':
        analysis += f"下卦为{lower_name}，说明您感情的基础是建立在积极行动、勇于突破的动力上。"
    elif lower_name == '巽':
        analysis += f"下卦为{lower_name}，说明您感情的基础是建立在灵活变通、和谐共处的模式上。"
    elif lower_name == '坎':
        analysis += f"下卦为{lower_name}，说明您感情的基础是建立在深刻理解、智慧沟通的层面上。"
    elif lower_name == '离':
        analysis += f"下卦为{lower_name}，说明您感情的基础是建立在热情洋溢、光明正大的基础上。"
    elif lower_name == '艮':
        analysis += f"下卦为{lower_name}，说明您感情的基础是建立在稳重踏实、持久专一的根基上。"
    elif lower_name == '兑':
        analysis += f"下卦为{lower_name}，说明您感情的基础是建立在愉悦交流、和谐相处的基础上。"
    
    # 五行分析
    if element == '金':
        analysis += "五行属金，代表您在感情中注重品质和价值，可能比较实际，重视物质基础。"
    elif element == '木':
        analysis += "五行属木，代表您在感情中注重成长和发展，富有生机和活力，善于滋养关系。"
    elif element == '水':
        analysis += "五行属水，代表您在感情中善于适应和包容，情感丰富，但也可能变化无常。"
    elif element == '火':
        analysis += "五行属火，代表您在感情中热情奔放，善于表达，但需注意不要过于急躁。"
    elif element == '土':
        analysis += "五行属土，代表您在感情中稳重可靠，重视安全感和稳定性，是很好的情感支撑。"
    
    return analysis

def generate_career_analysis(upper, lower, element):
    """
    生成事业分析
    """
    upper_name = upper['name']
    lower_name = lower['name']
    
    # 根据上卦下卦生成事业分析
    analysis = f"根据您的卦象{upper['chinese']}({upper_name})上{lower['chinese']}({lower_name})下，"
    
    # 上卦分析
    if upper_name == '乾':
        analysis += "上卦为乾，代表领导力和开创精神，您适合从事领导性工作，或需要创新突破的行业。"
    elif upper_name == '坤':
        analysis += "上卦为坤，代表包容和承载能力，您适合从事管理协调、服务支持类工作。"
    elif upper_name == '震':
        analysis += "上卦为震，代表行动力和执行力，您适合从事需要快速反应和行动的工作。"
    elif upper_name == '巽':
        analysis += "上卦为巽，代表沟通和适应能力，您适合从事销售、公关、咨询等需要灵活应对的工作。"
    elif upper_name == '坎':
        analysis += "上卦为坎，代表智慧和挑战，您适合从事研究、技术、金融等需要深度思考的工作。"
    elif upper_name == '离':
        analysis += "上卦为离，代表热情和表达能力，您适合从事教育、媒体、艺术等需要表达和展示的工作。"
    elif upper_name == '艮':
        analysis += "上卦为艮，代表稳重和专注，您适合从事技术、工程、财务等需要精确和持久的工作。"
    elif upper_name == '兑':
        analysis += "上卦为兑，代表交流和协调能力，您适合从事团队合作、客户服务等工作。"
    
    # 下卦分析
    if lower_name == '乾':
        analysis += f"下卦为{lower_name}，说明您事业的基础建立在自强不息、积极进取的态度上。"
    elif lower_name == '坤':
        analysis += f"下卦为{lower_name}，说明您事业的基础建立在稳重可靠、厚德载物的根基上。"
    elif lower_name == '震':
        analysis += f"下卦为{lower_name}，说明您事业的基础建立在勇于行动、敢于突破的动力上。"
    elif lower_name == '巽':
        analysis += f"下卦为{lower_name}，说明您事业的基础建立在灵活变通、顺势而为的策略上。"
    elif lower_name == '坎':
        analysis += f"下卦为{lower_name}，说明您事业的基础建立在深度思考、智慧应对的基础上。"
    elif lower_name == '离':
        analysis += f"下卦为{lower_name}，说明您事业的基础建立在热情专注、光明正大的原则上。"
    elif lower_name == '艮':
        analysis += f"下卦为{lower_name}，说明您事业的基础建立在稳扎稳打、专一持久的根基上。"
    elif lower_name == '兑':
        analysis += f"下卦为{lower_name}，说明您事业的基础建立在和谐合作、开放交流的基础上。"
    
    # 五行分析
    if element == '金':
        analysis += "五行属金，代表您在事业上注重效率和成果，适合金融、工程、管理等领域。"
    elif element == '木':
        analysis += "五行属木，代表您在事业上注重发展和创新，适合教育、文化、环保等领域。"
    elif element == '水':
        analysis += "五行属水，代表您在事业上善于变通和适应，适合贸易、物流、咨询等领域。"
    elif element == '火':
        analysis += "五行属火，代表您在事业上充满热情和活力，适合营销、娱乐、餐饮等领域。"
    elif element == '土':
        analysis += "五行属土，代表您在事业上稳重踏实，适合建筑、地产、农业等稳定发展领域。"
    
    return analysis

def generate_element_analysis(element, upper, lower):
    """
    生成五行分析
    """
    analysis = f"您的五行属性为{element}，"
    
    if element == '金':
        analysis += "金象征贵重、坚固，代表您性格中有坚定、果断的特质。金能生水，您善于为他人提供支持和价值；但金克木，需要注意与创新变化相关的事务。"
        analysis += f"上卦{upper['name']}属{upper['element']}，下卦{lower['name']}属{lower['element']}，"
        if upper['element'] == '金' or lower['element'] == '金':
            analysis += "金金相生，增强了您的果断和坚定特质。"
        elif upper['element'] == '木' or lower['element'] == '木':
            analysis += "金木相克，提醒您在坚持原则与灵活变通之间找到平衡。"
        elif upper['element'] == '水' or lower['element'] == '水':
            analysis += "金水相生，增强了您的智慧和决断力。"
        elif upper['element'] == '火' or lower['element'] == '火':
            analysis += "火克金，提醒您在面对挑战时保持冷静和坚定。"
        elif upper['element'] == '土' or lower['element'] == '土':
            analysis += "土生金，增强了您的稳定和价值创造能力。"
    elif element == '木':
        analysis += "木象征生长、发展，代表您性格中有生机勃勃、积极向上的特质。木能生火，您善于激发他人的热情；但木克土，需要注意与稳定基础相关的事务。"
        analysis += f"上卦{upper['name']}属{upper['element']}，下卦{lower['name']}属{lower['element']}，"
        if upper['element'] == '木' or lower['element'] == '木':
            analysis += "木木相生，增强了您的成长和发展能力。"
        elif upper['element'] == '土' or lower['element'] == '土':
            analysis += "木土相克，提醒您在追求发展与维护稳定之间找到平衡。"
        elif upper['element'] == '火' or lower['element'] == '火':
            analysis += "木火相生，增强了您的创造力和热情。"
        elif upper['element'] == '金' or lower['element'] == '金':
            analysis += "金克木，提醒您在面对挑战时保持灵活性和韧性。"
        elif upper['element'] == '水' or lower['element'] == '水':
            analysis += "水生木，增强了您的生长和发展潜力。"
    elif element == '水':
        analysis += "水象征流动、智慧，代表您性格中有灵活应变、深思熟虑的特质。水能生木，您善于滋养和培育事物；但水克火，需要注意与热情活力相关的事务。"
        analysis += f"上卦{upper['name']}属{upper['element']}，下卦{lower['name']}属{lower['element']}，"
        if upper['element'] == '水' or lower['element'] == '水':
            analysis += "水水相生，增强了您的智慧和适应能力。"
        elif upper['element'] == '火' or lower['element'] == '火':
            analysis += "水火相克，提醒您在冷静与热情之间找到平衡。"
        elif upper['element'] == '木' or lower['element'] == '木':
            analysis += "水木相生，增强了您的创造力和洞察力。"
        elif upper['element'] == '土' or lower['element'] == '土':
            analysis += "土克水，提醒您在灵活与稳定之间保持平衡。"
        elif upper['element'] == '金' or lower['element'] == '金':
            analysis += "金生水，增强了您的智慧和决断力。"
    elif element == '火':
        analysis += "火象征热情、光明，代表您性格中有积极活跃、富有感染力的特质。火能生土，您善于将想法转化为实际成果；但火克金，需要注意与坚定决断相关的事务。"
        analysis += f"上卦{upper['name']}属{upper['element']}，下卦{lower['name']}属{lower['element']}，"
        if upper['element'] == '火' or lower['element'] == '火':
            analysis += "火火相生，增强了您的热情和创造力。"
        elif upper['element'] == '金' or lower['element'] == '金':
            analysis += "火金相克，提醒您在热情与理性之间找到平衡。"
        elif upper['element'] == '土' or lower['element'] == '土':
            analysis += "火土相生，增强了您的执行力和转化能力。"
        elif upper['element'] == '水' or lower['element'] == '水':
            analysis += "水克火，提醒您在热情与冷静之间保持平衡。"
        elif upper['element'] == '木' or lower['element'] == '木':
            analysis += "木生火，增强了您的活力和创造力。"
    elif element == '土':
        analysis += "土象征稳定、承载，代表您性格中有稳重可靠、包容厚德的特质。土能生金，您善于为他人提供支持和基础；但土克水，需要注意与灵活变通相关的事务。"
        analysis += f"上卦{upper['name']}属{upper['element']}，下卦{lower['name']}属{lower['element']}，"
        if upper['element'] == '土' or lower['element'] == '土':
            analysis += "土土相生，增强了您的稳定和包容能力。"
        elif upper['element'] == '水' or lower['element'] == '水':
            analysis += "土水相克，提醒您在稳定与变化之间找到平衡。"
        elif upper['element'] == '金' or lower['element'] == '金':
            analysis += "土金相生，增强了您的价值创造和承载能力。"
        elif upper['element'] == '木' or lower['element'] == '木':
            analysis += "木克土，提醒您在包容与坚持原则之间保持平衡。"
        elif upper['element'] == '火' or lower['element'] == '火':
            analysis += "火生土，增强了您的稳定和转化能力。"
    
    return analysis

def generate_hexagram_compatibility_analysis(hexagram1, hexagram2):
    """
    生成卦象配对分析
    """
    # 获取两个人的五行
    element1 = hexagram1['element']
    element2 = hexagram2['element']
    
    # 计算五行相生相克关系
    element_relation = get_element_relation(element1, element2)
    
    # 获取上卦下卦
    upper1, lower1 = hexagram1['upper_trigram'], hexagram1['lower_trigram']
    upper2, lower2 = hexagram2['upper_trigram'], hexagram2['lower_trigram']
    
    analysis = f"根据双方的卦象分析，{hexagram1['gan_zhi']}年生人卦象为{hexagram1['hexagram']['name']}，"
    analysis += f"{hexagram2['gan_zhi']}年生人卦象为{hexagram2['hexagram']['name']}。\n\n"
    
    # 五行分析
    analysis += f"五行关系：您的五行属{element1}，对方五行属{element2}，两者{element_relation}。\n\n"
    
    # 爱情配对分析
    analysis += "爱情配对分析：\n"
    if element_relation in ['相生', '比和']:
        analysis += "双方五行相生或比和，情感基础稳固，能够相互滋养和支持。\n"
    elif element_relation == '相克':
        analysis += "双方五行相克，需要更多包容和理解，通过沟通化解潜在冲突。\n"
    else:
        analysis += "双方五行关系普通，需要通过其他方面来增进感情。\n"
    
    # 事业配对分析
    analysis += "\n事业配对分析：\n"
    if upper1['element'] == upper2['element'] or lower1['element'] == lower2['element']:
        analysis += "双方卦象元素相似，工作理念接近，合作默契度高。\n"
    elif (upper1['element'], lower1['element']) == ('木', '火') and (upper2['element'], lower2['element']) == ('火', '木'):
        analysis += "双方卦象元素相生，一个提供创意，一个执行实现，合作潜力大。\n"
    else:
        analysis += "双方卦象元素互补，能够从不同角度促进事业发展。\n"
    
    # 提供建议
    analysis += "\n关系建议：\n"
    if element_relation == '相生':
        analysis += "双方五行相生，是很好的搭配。建议继续保持互助精神，共同成长。\n"
    elif element_relation == '相克':
        analysis += "双方五行相克，需要特别注意沟通方式。建议多关注对方需求，避免直接冲突。\n"
    elif element_relation == '比和':
        analysis += "双方五行相同，有很多共同点。建议在保持共同点的同时，也要尊重彼此差异。\n"
    else:
        analysis += "双方五行关系普通，需要通过其他方式增进了解。建议多交流，发现彼此的优点。\n"
    
    return {
        'element_relation': element_relation,
        'love_analysis': analysis.split("事业配对分析：")[0].split("爱情配对分析：")[1].strip(),
        'career_analysis': analysis.split("关系建议：")[0].split("事业配对分析：")[1].strip(),
        'advice': analysis.split("关系建议：")[1].strip(),
        'overall_analysis': analysis
    }

def get_element_relation(element1, element2):
    """
    获取五行关系
    """
    if element1 == element2:
        return '比和（同类）'
    
    # 五行相生关系
    if (element1 == '木' and element2 == '火') or \
       (element1 == '火' and element2 == '土') or \
       (element1 == '土' and element2 == '金') or \
       (element1 == '金' and element2 == '水') or \
       (element1 == '水' and element2 == '木'):
        return '相生'
    
    # 五行相克关系
    if (element1 == '木' and element2 == '土') or \
       (element1 == '土' and element2 == '水') or \
       (element1 == '水' and element2 == '火') or \
       (element1 == '火' and element2 == '金') or \
       (element1 == '金' and element2 == '木'):
        return '相克'
    
    return '普通关系'