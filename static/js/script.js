// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', function() {
    // 导航标签切换功能
    const navLinks = document.querySelectorAll('nav ul li a');
    const tabContents = document.querySelectorAll('.tab-content');
    
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            
            // 移除所有激活状态
            navLinks.forEach(l => l.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));
            
            // 添加当前激活状态
            this.classList.add('active');
            
            // 显示对应的内容区域
            const targetId = this.getAttribute('href').substring(1);
            document.getElementById(targetId).classList.add('active');
        });
    });
    
    // 每日运势功能
    document.getElementById('get-fortune').addEventListener('click', getDailyFortune);
    
    // 星座选择功能
    setupZodiacSelection();
    
    // 星座配对功能
    setupCompatibilitySelection();
    document.getElementById('love-compatibility').addEventListener('click', getLoveCompatibility);
    document.getElementById('business-compatibility').addEventListener('click', getBusinessCompatibility);
    
    // 卦象解析功能
    document.getElementById('get-hexagram').addEventListener('click', getHexagram);
    document.getElementById('hexagram-compatibility').addEventListener('click', getHexagramCompatibility);
});

// 获取每日运势
async function getDailyFortune() {
    const birthDate = document.getElementById('birth-date').value;
    const zodiacSelect = document.getElementById('zodiac-select').value;
    const timeframe = document.getElementById('timeframe').value;
    
    if (!birthDate && !zodiacSelect) {
        alert('请提供出生日期或选择星座');
        return;
    }
    
    try {
        const data = birthDate ? { date: birthDate } : { zodiac: zodiacSelect };
        
        const response = await fetch(`/api/fortune/${timeframe}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (response.ok) {
            displayFortune(result);
        } else {
            alert(`获取运势失败: ${result.error}`);
        }
    } catch (error) {
        alert(`获取运势时发生错误: ${error.message}`);
    }
}

// 显示运势结果
function displayFortune(data) {
    document.getElementById('zodiac-name').textContent = `${data.zodiac}运势`;
    document.getElementById('fortune-date').textContent = data.date || new Date().toISOString().split('T')[0];
    
    // 处理每日运势数据
    if (data.fortune) {
        const fortune = data.fortune;
        
        document.getElementById('overall-stars').textContent = fortune.overall.stars;
        document.getElementById('overall-desc').textContent = fortune.overall.description;
        
        document.getElementById('love-fortune').textContent = fortune.love.description;
        document.getElementById('career-fortune').textContent = fortune.career.description;
        document.getElementById('wealth-fortune').textContent = fortune.wealth.description;
        document.getElementById('health-fortune').textContent = fortune.health.description;
        
        document.getElementById('lucky-color').textContent = fortune.lucky.color;
        document.getElementById('lucky-number').textContent = fortune.lucky.number;
        
        document.getElementById('do-advice').textContent = fortune.advice.do.join(', ');
        document.getElementById('avoid-advice').textContent = fortune.advice.avoid.join(', ');
    }
    
    document.getElementById('fortune-result').classList.remove('hidden');
}

// 获取爱情配对分析
async function getLoveCompatibility() {
    const zodiac1 = document.getElementById('zodiac1').value;
    const zodiac2 = document.getElementById('zodiac2').value;
    
    if (!zodiac1 || !zodiac2) {
        alert('请选择两个星座');
        return;
    }
    
    try {
        const response = await fetch('/api/compatibility/love', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                zodiac1: zodiac1,
                zodiac2: zodiac2
            })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            displayCompatibility(result);
        } else {
            alert(`获取配对分析失败: ${result.error}`);
        }
    } catch (error) {
        alert(`获取配对分析时发生错误: ${error.message}`);
    }
}

// 获取事业伙伴配对分析
async function getBusinessCompatibility() {
    const zodiac1 = document.getElementById('zodiac1').value;
    const zodiac2 = document.getElementById('zodiac2').value;
    
    if (!zodiac1 || !zodiac2) {
        alert('请选择两个星座');
        return;
    }
    
    try {
        const response = await fetch('/api/compatibility/business', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                zodiac1: zodiac1,
                zodiac2: zodiac2
            })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            displayCompatibility(result);
        } else {
            alert(`获取配对分析失败: ${result.error}`);
        }
    } catch (error) {
        alert(`获取配对分析时发生错误: ${error.message}`);
    }
}

// 显示配对结果
function displayCompatibility(data) {
    document.getElementById('zodiac1-name').textContent = data.zodiac1;
    document.getElementById('zodiac2-name').textContent = data.zodiac2;
    document.getElementById('compatibility-score').textContent = `匹配指数：${data.compatibility.score}%`;
    document.getElementById('compatibility-rating').textContent = data.compatibility.rating;
    document.getElementById('compatibility-desc').textContent = data.compatibility.description;
    
    const adviceList = document.getElementById('compatibility-advice-list');
    adviceList.innerHTML = '';
    data.compatibility.advice.forEach(advice => {
        const li = document.createElement('li');
        li.textContent = advice;
        adviceList.appendChild(li);
    });
    
    document.getElementById('compatibility-result').classList.remove('hidden');
}

// 获取卦象解析
async function getHexagram() {
    const name = document.getElementById('user-name').value;
    const birthYear = document.getElementById('birth-year').value;
    const birthMonth = document.getElementById('birth-month').value;
    const birthDay = document.getElementById('birth-day').value;
    const birthHour = document.getElementById('birth-hour').value || 0;
    
    if (!birthYear || !birthMonth || !birthDay) {
        alert('请提供完整的出生年月日信息');
        return;
    }
    
    try {
        const response = await fetch('/api/hexagram/by-birth', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                birth_year: parseInt(birthYear),
                birth_month: parseInt(birthMonth),
                birth_day: parseInt(birthDay),
                birth_hour: parseInt(birthHour),
                name: name
            })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            displayHexagram(result);
        } else {
            alert(`获取卦象解析失败: ${result.error}`);
        }
    } catch (error) {
        alert(`获取卦象解析时发生错误: ${error.message}`);
    }
}

// 显示卦象结果
function displayHexagram(data) {
    const hexagramData = data.hexagram;
    
    document.getElementById('gan-zhi').textContent = hexagramData.gan_zhi + '年';
    
    // 显示上卦
    document.getElementById('upper-trigram-symbol').textContent = hexagramData.upper_trigram.symbol;
    document.getElementById('upper-trigram-name').textContent = hexagramData.upper_trigram.chinese;
    
    // 显示下卦
    document.getElementById('lower-trigram-symbol').textContent = hexagramData.lower_trigram.symbol;
    document.getElementById('lower-trigram-name').textContent = hexagramData.lower_trigram.chinese;
    
    // 显示六十四卦
    document.getElementById('hexagram-symbol').textContent = hexagramData.hexagram.chinese;
    document.getElementById('hexagram-name').textContent = hexagramData.hexagram.name;
    
    // 显示分析结果
    document.getElementById('love-analysis').textContent = data.analysis.love;
    document.getElementById('career-analysis').textContent = data.analysis.career;
    document.getElementById('element-analysis').textContent = data.analysis.element;
    
    document.getElementById('hexagram-result').classList.remove('hidden');
}

// 获取卦象配对分析
async function getHexagramCompatibility() {
    const user1Name = document.getElementById('user-name').value;
    const user1BirthYear = document.getElementById('birth-year').value;
    const user1BirthMonth = document.getElementById('birth-month').value;
    const user1BirthDay = document.getElementById('birth-day').value;
    const user1BirthHour = document.getElementById('birth-hour').value || 0;
    
    const user2Name = document.getElementById('user2-name').value;
    const user2BirthMonth = document.getElementById('user2-birth-month').value;
    const user2BirthYear = document.getElementById('user2-birth-year').value;
    const user2BirthDay = document.getElementById('user2-birth-day').value;
    const user2BirthHour = document.getElementById('user2-birth-hour').value || 0;
    
    if (!user1BirthYear || !user1BirthMonth || !user1BirthDay || !user2BirthYear || !user2BirthMonth || !user2BirthDay) {
        alert('请提供完整的双方出生信息');
        return;
    }
    
    try {
        const response = await fetch('/api/hexagram/compatibility', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                user1: {
                    name: user1Name,
                    birth_year: parseInt(user1BirthYear),
                    birth_month: parseInt(user1BirthMonth),
                    birth_day: parseInt(user1BirthDay),
                    birth_hour: parseInt(user1BirthHour)
                },
                user2: {
                    name: user2Name,
                    birth_year: parseInt(user2BirthYear),
                    birth_month: parseInt(user2BirthMonth),
                    birth_day: parseInt(user2BirthDay),
                    birth_hour: parseInt(user2BirthHour)
                }
            })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            displayHexagramCompatibility(result);
        } else {
            alert(`获取卦象配对分析失败: ${result.error}`);
        }
    } catch (error) {
        alert(`获取卦象配对分析时发生错误: ${error.message}`);
    }
}

// 显示卦象配对分析结果
function displayHexagramCompatibility(data) {
    // 创建或更新配对分析结果区域
    let compatibilityResult = document.getElementById('hexagram-compatibility-result');
    if (!compatibilityResult) {
        // 创建配对分析结果容器
        compatibilityResult = document.createElement('div');
        compatibilityResult.id = 'hexagram-compatibility-result';
        compatibilityResult.className = 'result-section';
        document.querySelector('#hexagram .hexagram-buttons').after(compatibilityResult);
    }
    
    // 构建配对分析结果HTML
    compatibilityResult.innerHTML = `
        <div class="hexagram-card">
            <div class="card-header">
                <h3>${data.user1.name || '用户1'} 与 ${data.user2.name || '用户2'} 卦象配对分析</h3>
                <span>配对指数：${data.compatibility.score}%</span>
            </div>
            <div class="hexagram-compatibility-info">
                <div class="compatibility-overview">
                    <h4>配对评级：<span style="color: #f72585;">${data.compatibility.rating}</span></h4>
                    <p>${data.compatibility.description}</p>
                </div>
                <div class="compatibility-details">
                    <div class="user1-hexagram">
                        <h4>${data.user1.name || '用户1'}的卦象</h4>
                        <div class="trigrams">
                            <div class="trigram">
                                <h5>上卦</h5>
                                <div class="trigram-symbol">${data.user1.hexagram.upper_trigram.symbol}</div>
                                <p>${data.user1.hexagram.upper_trigram.chinese}</p>
                            </div>
                            <div class="trigram">
                                <h5>下卦</h5>
                                <div class="trigram-symbol">${data.user1.hexagram.lower_trigram.symbol}</div>
                                <p>${data.user1.hexagram.lower_trigram.chinese}</p>
                            </div>
                        </div>
                        <div class="hexagram-representation">
                            <div class="hexagram-symbol">${data.user1.hexagram.hexagram.chinese}</div>
                            <p>${data.user1.hexagram.hexagram.name}</p>
                        </div>
                    </div>
                    <div class="user2-hexagram">
                        <h4>${data.user2.name || '用户2'}的卦象</h4>
                        <div class="trigrams">
                            <div class="trigram">
                                <h5>上卦</h5>
                                <div class="trigram-symbol">${data.user2.hexagram.upper_trigram.symbol}</div>
                                <p>${data.user2.hexagram.upper_trigram.chinese}</p>
                            </div>
                            <div class="trigram">
                                <h5>下卦</h5>
                                <div class="trigram-symbol">${data.user2.hexagram.lower_trigram.symbol}</div>
                                <p>${data.user2.hexagram.lower_trigram.chinese}</p>
                            </div>
                        </div>
                        <div class="hexagram-representation">
                            <div class="hexagram-symbol">${data.user2.hexagram.hexagram.chinese}</div>
                            <p>${data.user2.hexagram.hexagram.name}</p>
                        </div>
                    </div>
                </div>
                <div class="compatibility-analysis">
                    <h4>配对分析</h4>
                    <div class="analysis-section">
                        <h5>关系建议</h5>
                        <ul>
                            ${data.compatibility.advice.map(item => `<li>${item}</li>`).join('')}
                        </ul>
                    </div>
                    <div class="analysis-section">
                        <h5>五行相生相克分析</h5>
                        <p>${data.compatibility.element_analysis}</p>
                    </div>
                </div>
            </div>
        </div>
    `;
    
    compatibilityResult.classList.remove('hidden');
}

// 一些工具函数
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.getFullYear() + '年' + (date.getMonth() + 1) + '月' + date.getDate() + '日';
}

// 设置星座选择功能
function setupZodiacSelection() {
    const zodiacButtons = document.querySelectorAll('#zodiac-grid .zodiac-button');
    const zodiacInput = document.getElementById('zodiac-select');
    const birthDateInput = document.getElementById('birth-date');
    
    zodiacButtons.forEach(button => {
        button.addEventListener('click', function() {
            // 移除之前的选择状态
            zodiacButtons.forEach(btn => btn.classList.remove('selected'));
            
            // 添加当前选择状态
            this.classList.add('selected');
            
            // 更新隐藏输入框的值
            zodiacInput.value = this.getAttribute('data-value');
            
            // 清除出生日期输入框（如果有的话），因为用户选择了星座
            if (birthDateInput) {
                birthDateInput.value = '';
            }
        });
    });
}

// 设置星座配对选择功能
function setupCompatibilitySelection() {
    const zodiacButtons1 = document.querySelectorAll('#zodiac-grid1 .zodiac-button');
    const zodiacInput1 = document.getElementById('zodiac1');
    
    const zodiacButtons2 = document.querySelectorAll('#zodiac-grid2 .zodiac-button');
    const zodiacInput2 = document.getElementById('zodiac2');
    
    // 为第一个星座网格设置选择功能
    zodiacButtons1.forEach(button => {
        button.addEventListener('click', function() {
            // 移除之前的选择状态
            zodiacButtons1.forEach(btn => btn.classList.remove('selected'));
            
            // 添加当前选择状态
            this.classList.add('selected');
            
            // 更新隐藏输入框的值
            zodiacInput1.value = this.getAttribute('data-value');
        });
    });
    
    // 为第二个星座网格设置选择功能
    zodiacButtons2.forEach(button => {
        button.addEventListener('click', function() {
            // 移除之前的选择状态
            zodiacButtons2.forEach(btn => btn.classList.remove('selected'));
            
            // 添加当前选择状态
            this.classList.add('selected');
            
            // 更新隐藏输入框的值
            zodiacInput2.value = this.getAttribute('data-value');
        });
    });
}

// 更新获取运势函数，从隐藏输入框获取星座值
function getDailyFortune() {
    const birthDate = document.getElementById('birth-date').value;
    const zodiacInput = document.getElementById('zodiac-select');
    const zodiacSelect = zodiacInput ? zodiacInput.value : '';
    const timeframe = document.getElementById('timeframe').value;
    
    if (!birthDate && !zodiacSelect) {
        alert('请提供出生日期或选择星座');
        return;
    }
    
    try {
        const data = birthDate ? { date: birthDate } : { zodiac: zodiacSelect };
        
        fetch(`/api/fortune/${timeframe}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        })
        .then(response => response.json())
        .then(result => {
            if (result.error) {
                alert(`获取运势失败: ${result.error}`);
            } else {
                displayFortune(result);
            }
        })
        .catch(error => {
            alert(`获取运势时发生错误: ${error.message}`);
        });
    } catch (error) {
        alert(`获取运势时发生错误: ${error.message}`);
    }
}