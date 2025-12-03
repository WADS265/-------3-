import requests

def test_music_api():
    """测试新的免费音乐API"""
    
    # 尝试不同的免费音乐API
    apis_to_test = [
        {
            "name": "Free Music Archive API",
            "url": "https://api.freesound.org/v0/search/sounds/?query=music&filter=license:cc-by&fields=id,name,previews&token=YOUR_TOKEN_HERE",
            "description": "需要注册获取API密钥"
        },
        {
            "name": "Musixmatch API",
            "url": "https://api.musixmatch.com/ws/1.1/track.search?q_artist=adele&q_track=hello&apikey=YOUR_API_KEY_HERE",
            "description": "需要注册获取API密钥"
        },
        {
            "name": "本地测试 - 使用公开可用的MP3链接",
            "url": "https://file-examples.com/storage/fe0d03675a652b8b69a3e56/2017/11/file_example_MP3_700KB.mp3",
            "description": "公开可用的测试MP3文件"
        }
    ]
    
    for api in apis_to_test:
        print(f"\n测试 {api['name']}:")
        print(f"URL: {api['url']}")
        print(f"描述: {api['description']}")
        
        try:
            if "file-examples.com" in api['url']:
                # 直接测试MP3链接
                response = requests.head(api['url'], allow_redirects=True)
                if response.status_code == 200:
                    print("✓ MP3链接可用")
                    print(f"内容类型: {response.headers.get('Content-Type')}")
                    print(f"文件大小: {response.headers.get('Content-Length')} 字节")
                else:
                    print(f"✗ 链接不可用，状态码: {response.status_code}")
            else:
                # 测试API端点
                response = requests.get(api['url'], timeout=10)
                response.raise_for_status()
                print("✓ API请求成功")
                print(f"响应状态: {response.status_code}")
                print(f"响应长度: {len(response.text)} 字符")
                print(f"响应前500字符: {response.text[:500]}...")
        except Exception as e:
            print(f"✗ 测试失败: {e}")

if __name__ == "__main__":
    test_music_api()