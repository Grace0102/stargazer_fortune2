// 模拟前端按钮点击测试
// 这个脚本用于验证前端JavaScript代码是否能正常工作

// 模拟获取每日运势按钮点击
async function testGetDailyFortune() {
    console.log("Testing get daily fortune button...");
    
    // 模拟选择白羊座
    const zodiacSelect = { value: "白羊座" };
    const timeframe = { value: "daily" };
    
    // 模拟按钮点击逻辑
    if (zodiacSelect.value) {
        try {
            const data = { zodiac: zodiacSelect.value };
            
            const response = await fetch('http://127.0.0.1:5000/api/fortune/' + timeframe.value, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });
            
            const result = await response.json();
            
            if (response.ok) {
                console.log("Success: Fortune retrieved");
                console.log("Zodiac:", result.zodiac);
                console.log("Date:", result.date);
                console.log("Overall stars:", result.fortune.overall.stars);
                console.log("Overall description:", result.fortune.overall.description);
                return true;
            } else {
                console.log("Error:", result.error);
                return false;
            }
        } catch (error) {
            console.log("Error:", error.message);
            return false;
        }
    } else {
        console.log("Error: Please select a zodiac sign");
        return false;
    }
}

// 运行测试
testGetDailyFortune().then(success => {
    if (success) {
        console.log("✅ Button functionality test passed!");
    } else {
        console.log("❌ Button functionality test failed!");
    }
});