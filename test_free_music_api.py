import requests

# 测试另一个免费的音乐API
api_url = 'https://api.cc98.org/API/Music/Music.ashx'
params = {
    'keyword': '周杰伦',
    'page': 1,
    'count': 10
}

try:
    response = requests.get(api_url, params=params)
    response.raise_for_status()
    data = response.json()
    
    print("API响应:")
    print(f"状态码: {data.get('code')}")
    print(f"消息: {data.get('msg')}")
    
    if data.get('code') == 1 and data.get('data'):
        music_list = data['data']
        print(f"\n找到 {len(music_list)} 首歌曲")
        
        # 打印第一首歌曲的详细信息
        if music_list:
            first_music = music_list[0]
            print("\n第一首歌曲信息:")
            print(f"名称: {first_music.get('Title')}")
            print(f"歌手: {first_music.get('Singer')}")
            print(f"URL: {first_music.get('Url')}")
            
            # 测试音乐URL是否可访问
            music_url = first_music.get('Url')
            if music_url:
                print("\n测试音乐URL...")
                try:
                    music_response = requests.get(music_url, stream=True)
                    print(f"音乐URL状态码: {music_response.status_code}")
                    print(f"Content-Type: {music_response.headers.get('Content-Type')}")
                except Exception as e:
                    print(f"音乐URL测试失败: {e}")
        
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