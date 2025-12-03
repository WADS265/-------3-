import requests

def test_music_url(url):
    """测试音乐URL是否可访问"""
    try:
        response = requests.head(url, timeout=5)
        print(f"URL: {url}")
        print(f"状态码: {response.status_code}")
        print(f"Content-Type: {response.headers.get('Content-Type')}")
        print(f"Content-Length: {response.headers.get('Content-Length')}")
        print("可访问: Yes")
        return True
    except Exception as e:
        print(f"URL: {url}")
        print(f"错误: {e}")
        print("可访问: No")
        return False

# 测试几个公开的音乐URL
music_urls = [
    "https://file-examples.com/storage/fe0d03675a652b8b69a3e56/2017/11/file_example_MP3_700KB.mp3",
    "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",
    "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3"
]

print("测试音乐URL可访问性：")
print("=" * 50)

for url in music_urls:
    test_music_url(url)
    print("-" * 50)