import requests

# 测试替代的音乐API
alternative_api_url = 'https://api.apiopen.top/searchMusic'
test_music = '周杰伦'

params = {
    'name': test_music
}

try:
    response = requests.get(alternative_api_url, params=params)
    response.raise_for_status()
    data = response.json()
    
    print("替代API响应:")
    print(f"状态码: {data.get('code')}")
    print(f"消息: {data.get('message')}")
    
    if data.get('code') == 200 and data.get('result'):
        music_list = data['result']
        print(f"\n找到 {len(music_list)} 首歌曲")
        
        # 打印第一首歌曲的详细信息
        if music_list:
            first_music = music_list[0]
            print("\n第一首歌曲信息:")
            print(f"名称: {first_music.get('name')}")
            print(f"歌手: {first_music.get('author')}")
            print(f"专辑: {first_music.get('album')}")
            print(f"URL: {first_music.get('url')}")
            
            # 测试音乐URL是否可访问
            music_url = first_music.get('url')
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