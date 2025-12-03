import requests

# 测试网易云音乐非官方API
netease_api_url = 'https://api.injahow.cn/search'
params = {
    'keywords': '周杰伦'
}

try:
    response = requests.get(netease_api_url, params=params)
    response.raise_for_status()
    data = response.json()
    
    print("网易云API响应:")
    print(f"状态码: {data.get('code')}")
    print(f"消息: {data.get('msg')}")
    
    if data.get('code') == 200 and data.get('data'):
        # 根据API文档，不同API可能有不同的响应格式
        print("\n响应数据:")
        print(data)
    else:
        print("\n获取音乐数据失败")
        print(data)

except Exception as e:
    print(f"API请求失败: {e}")
    # 打印原始响应内容
    try:
        print(f"原始响应: {response.text}")
    except:
        pass