# 先导入eventlet并执行monkey_patch，确保在所有其他模块之前
from flask import Flask, render_template, request, Response, jsonify, session
from flask_socketio import SocketIO, send, emit, join_room, leave_room
from flask_cors import CORS
import datetime
import requests
import json
import time

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key'
CORS(app, resources={"*": {"origins": "*"}})
socketio = SocketIO(app, async_mode='threading', cors_allowed_origins="*", transports=['polling', 'websocket'])

# AI配置参数
API_KEY = "sk-pxxfnytzhpgrwzfqgqpuprnmggwcpltdsynxoowitwxcrdxy"
MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"
API_URL = "https://api.siliconflow.cn/v1/chat/completions"

# 存储在线用户信息
online_users = {}
# 存储房间信息
rooms = {'general': {'users': {}, 'messages': []}}

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    server = request.form.get('server')
    
    # 验证密码（固定密码：123456）
    if password != '123456':
        return {'status': 'error', 'message': '密码错误'}
    
    if not username:
        return {'status': 'error', 'message': '请输入昵称'}
    
    if not server:
        return {'status': 'error', 'message': '请选择服务器'}
    
    return {'status': 'success', 'username': username}

# 与SiliconFlow API交互的函数
def get_ai_response(prompt):
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json'
    }
    
    data = {
        'model': MODEL_NAME,
        'messages': [
            {'role': 'system', 'content': '你是成小理，一个乐于助人的AI助手。'}, 
            {'role': 'user', 'content': prompt}
        ],
        'stream': True,  # 启用流式响应
        'max_tokens': 1000,
        'temperature': 0.7
    }
    
    try:
        response = requests.post(API_URL, headers=headers, json=data, stream=True)
        response.raise_for_status()
        return response
    except requests.exceptions.RequestException as e:
        print(f"API请求错误: {e}")
        return None

# AI对话接口（SSE响应）
@app.route('/api/chat', methods=['GET', 'POST'])
def ai_chat():
    # 同时支持GET和POST请求
    if request.method == 'GET':
        user_message = request.args.get('message')
        username = request.args.get('username')
    else:
        user_message = request.form.get('message')
        username = request.form.get('username')
    
    if not user_message or not username:
        return Response('参数错误', status=400)
    
    # 过滤掉@成小理前缀
    if user_message.startswith('@成小理'):
        prompt = user_message[4:].strip()
    else:
        prompt = user_message
    
    def generate():
        ai_response = get_ai_response(prompt)
        
        if ai_response:
            try:
                # 处理流式响应
                for line in ai_response.iter_lines():
                    if line:
                        line = line.decode('utf-8')
                        if line.startswith('data: '):
                            data = line[6:]
                            if data == '[DONE]':
                                break
                            try:
                                    json_data = json.loads(data)
                                    content = json_data.get('choices', [{}])[0].get('delta', {}).get('content', '')
                                    if content:
                                        # 通过SSE发送AI回复片段
                                        yield f"data: {json.dumps({'type': 'chunk', 'content': content})}\n\n"
                            except json.JSONDecodeError:
                                continue
            except Exception as e:
                print(f"处理流式响应错误: {e}")
                yield f"data: {json.dumps({'type': 'chunk', 'content': '抱歉，处理响应时发生错误，请稍后重试。'})}\n\n"
        else:
            # API请求失败时的友好提示
            yield f"data: {json.dumps({'type': 'chunk', 'content': '抱歉，AI服务暂时不可用，请稍后重试。'})}\n\n"
        
        # 发送完成信号
        yield f"data: {json.dumps({'type': 'complete'})}\n\n"
    
    return Response(generate(), content_type='text/event-stream')

@app.route('/api/music')
def get_music():
    """获取随机音乐"""
    
    # 使用可访问的测试MP3文件作为音乐源
    # 测试后确认这些URL可以正常访问和播放
    mock_music_list = [
        {
            'name': 'SoundHelix 歌曲 1',
            'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3',
            'singer': 'SoundHelix',
            'image': 'https://p1.music.126.net/3W3D0cB87wCj6h-08cF7VA==/109951167009282995.jpg'
        },
        {
            'name': 'SoundHelix 歌曲 2',
            'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3',
            'singer': 'SoundHelix',
            'image': 'https://p1.music.126.net/3W3D0cB87wCj6h-08cF7VA==/109951167009282995.jpg'
        },
        {
            'name': 'SoundHelix 歌曲 3',
            'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3',
            'singer': 'SoundHelix',
            'image': 'https://p2.music.126.net/3D3Z0yL3c0fR4j4bQK2s_g==/109951163181291456.jpg'
        },
        {
            'name': 'SoundHelix 歌曲 4',
            'url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3',
            'singer': 'SoundHelix',
            'image': 'https://p1.music.126.net/3D3Z0yL3c0fR4j4bQK2s_g==/109951163181291456.jpg'
        }
    ]
    
    import random
    music_info = random.choice(mock_music_list)
    
    return jsonify(music_info)

@app.route('/api/weather')
def get_weather():
    """获取指定城市的天气信息"""
    city = request.args.get('city', '北京')
    
    # 使用模拟数据代替真实API，因为真实API需要绑定手机号
    # 模拟数据结构与真实API返回格式一致
    mock_weather_data = {
        "code": 200,
        "msg": "数据请求成功",
        "data": {
            "city": city,
            "data": [
                {
                    "date": "10/21",
                    "day": "星期二",
                    "high_temp": 24,
                    "low_temp": 19,
                    "real_time_weather": [
                        {
                            "cloud_cover": "98.4%",
                            "description": "持续性的小雨天气。",
                            "humidity": "85.9%",
                            "precipitation": "0.8mm",
                            "pressure": "1011.2hPa",
                            "temperature": "23.8",
                            "time": "14:00",
                            "weather": "小雨",
                            "wind_dir": "东北风",
                            "wind_speed": "13.8m/s"
                        }
                    ],
                    "weather_from": "小雨",
                    "weather_to": "小雨",
                    "wind_from": "北风",
                    "wind_level_from": "5~6级",
                    "wind_level_to": "5~6级",
                    "wind_to": "北风"
                },
                {
                    "date": "10/22",
                    "day": "星期三",
                    "high_temp": 22,
                    "low_temp": 19,
                    "real_time_weather": [
                        {
                            "cloud_cover": "94.9%",
                            "description": "持续性的小雨天气。",
                            "humidity": "87.9%",
                            "precipitation": "0.1mm",
                            "pressure": "1014.9hPa",
                            "temperature": "20",
                            "time": "08:00",
                            "weather": "小雨",
                            "wind_dir": "东北风",
                            "wind_speed": "13.3m/s"
                        }
                    ],
                    "weather_from": "小雨",
                    "weather_to": "多云",
                    "wind_from": "北风",
                    "wind_level_from": "4~5级",
                    "wind_level_to": "4~5级",
                    "wind_to": "北风"
                },
                {
                    "date": "10/23",
                    "day": "星期四",
                    "high_temp": 25,
                    "low_temp": 20,
                    "real_time_weather": [
                        {
                            "cloud_cover": "30%",
                            "description": "晴朗的天气。",
                            "humidity": "50%",
                            "precipitation": "0mm",
                            "pressure": "1018hPa",
                            "temperature": "22",
                            "time": "08:00",
                            "weather": "晴",
                            "wind_dir": "南风",
                            "wind_speed": "5.2m/s"
                        }
                    ],
                    "weather_from": "多云",
                    "weather_to": "晴",
                    "wind_from": "南风",
                    "wind_level_from": "3~4级",
                    "wind_level_to": "3~4级",
                    "wind_to": "南风"
                }
            ]
        }
    }
    
    return jsonify(mock_weather_data)

@socketio.on('connect')
def handle_connect():
    username = request.args.get('username')
    if username and username not in online_users:
        online_users[username] = request.sid
        join_room('general')
        
        # 更新房间用户列表
        rooms['general']['users'][username] = request.sid
        
        # 发送系统消息
        system_message = f'{username} 加入了聊天室'
        rooms['general']['messages'].append({
            'type': 'system',
            'message': system_message,
            'time': datetime.datetime.now().strftime('%H:%M')
        })
        emit('system_message', {'message': system_message}, room='general')
        
        # 发送在线用户数量更新
        emit('user_count', {'count': len(online_users)}, room='general')
    
    print(f'用户 {username} 已连接')

@socketio.on('disconnect')
def handle_disconnect():
    username = None
    for user, sid in online_users.items():
        if sid == request.sid:
            username = user
            break
    
    if username:
        # 移除用户
        del online_users[username]
        if username in rooms['general']['users']:
            del rooms['general']['users'][username]
        leave_room('general')
        
        # 发送系统消息
        system_message = f'{username} 离开了聊天室'
        rooms['general']['messages'].append({
            'type': 'system',
            'message': system_message,
            'time': datetime.datetime.now().strftime('%H:%M')
        })
        emit('system_message', {'message': system_message}, room='general')
        
        # 发送在线用户数量更新
        emit('user_count', {'count': len(online_users)}, room='general')
    
    print(f'用户 {username} 已断开连接')

@socketio.on('message')
def handle_message(data):
    username = data.get('username')
    content = data.get('content')
    timestamp = data.get('timestamp')
    
    if username and content:
        # 存储消息
        msg_data = {
            'username': username,
            'content': content,
            'timestamp': timestamp,
            'time': datetime.datetime.now().strftime('%H:%M'),
            'type': 'user'
        }
        rooms['general']['messages'].append(msg_data)
        
        # 发送消息给所有用户
        socketio.emit('message', msg_data, room='general')
    
    print(f'用户 {username} 发送消息: {content}')

if __name__ == '__main__':
    socketio.run(app, host='127.0.0.1', port=5000, debug=True)