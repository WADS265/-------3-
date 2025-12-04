import random


def get_music():
    """获取随机音乐信息"""
    
    # 使用可访问的测试MP3文件作为音乐源
    # 替换为已知可访问的音乐链接
    mock_music_list = [
        {
            'name': '备用音乐 1',
            'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3',
            'singer': 'SoundHelix',
            'image': 'https://p1.music.126.net/3W3D0cB87wCj6h-08cF7VA==/109951167009282995.jpg'
        },
        {
            'name': '备用音乐 2',
            'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3',
            'singer': 'SoundHelix',
            'image': 'https://p1.music.126.net/3W3D0cB87wCj6h-08cF7VA==/109951167009282995.jpg'
        },
        {
            'name': '示例音乐 1',
            'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3',
            'singer': 'SoundHelix',
            'image': 'https://p2.music.126.net/3D3Z0yL3c0fR4j4bQK2s_g==/109951163181291456.jpg'
        },
        {
            'name': '示例音乐 2',
            'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3',
            'singer': 'SoundHelix',
            'image': 'https://p1.music.126.net/3D3Z0yL3c0fR4j4bQK2s_g==/109951163181291456.jpg'
        }
    ]
    
    music_info = random.choice(mock_music_list)
    
    return music_info


def process_music_message(message):
    """处理音乐请求消息并返回音乐信息"""
    # 这里可以根据消息内容进行更复杂的处理
    # 目前只返回随机音乐
    return get_music()
