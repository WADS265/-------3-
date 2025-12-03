import requests

api_url = 'https://v2.xxapi.cn/api/randomkuwo'
headers = {
    'User-Agent': 'xiaoxiaoapi/1.0.0'
}

try:
    response = requests.get(api_url, headers=headers)
    response.raise_for_status()
    data = response.json()
    
    print("API响应:")
    print(f"状态码: {data.get('code')}")
    print(f"消息: {data.get('msg')}")
    
    if data.get('code') == 200 and data.get('data'):
        music_data = data['data']
        print("\n音乐信息:")
        print(f"名称: {music_data.get('name')}")
        print(f"歌手: {music_data.get('singer')}")
        print(f"封面: {music_data.get('image')}")
        print(f"URL: {music_data.get('url')}")
        
        # 测试音乐URL是否可访问
        music_url = music_data.get('url')
        if music_url:
            print("\n测试音乐URL...")
            try:
                music_response = requests.get(music_url, headers=headers, stream=True)
                print(f"音乐URL状态码: {music_response.status_code}")
                print(f"Content-Type: {music_response.headers.get('Content-Type')}")
            except Exception as e:
                print(f"音乐URL测试失败: {e}")
        else:
            print("\n没有音乐URL返回")
    else:
        print("\n获取音乐数据失败")
        print(data)

except Exception as e:
    print(f"API请求失败: {e}")