import requests

def test_weather_api(city):
    """测试天气API是否可访问"""
    try:
        url = f"https://v2.xxapi.cn/api/weatherDetails?city={city}&key=1b185b80e0278f82"
        headers = {
            'User-Agent': 'xiaoxiaoapi/1.0.0'
        }
        response = requests.get(url, headers=headers, timeout=5)
        print(f"城市: {city}")
        print(f"状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        return response.json()
    except Exception as e:
        print(f"城市: {city}")
        print(f"错误: {e}")
        return None

# 测试天气API
print("测试天气API：")
print("=" * 50)

# 测试几个城市
cities = ["北京", "上海", "广州", "深圳", "成都"]
for city in cities:
    test_weather_api(city)
    print("-" * 50)