# 先导入eventlet并执行monkey_patch，确保在所有其他模块之前
from flask import Flask, render_template, request, Response, jsonify, session
from flask_socketio import SocketIO, send, emit, join_room, leave_room
from flask_cors import CORS
import datetime

# 导入插件模块
from plugins.ai_chat import process_ai_message
from plugins.music import process_music_message
from plugins.weather import process_weather_message

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key'
CORS(app, resources={"*": {"origins": "*"}})
socketio = SocketIO(app, async_mode='threading', cors_allowed_origins="*", transports=['polling', 'websocket'])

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

# AI对话接口（SSE响应）
@app.route('/api/chat', methods=['GET', 'POST'])
def ai_chat():
    try:
        # 同时支持GET和POST请求
        if request.method == 'GET':
            user_message = request.args.get('message')
            username = request.args.get('username')
        else:
            user_message = request.form.get('message')
            username = request.form.get('username')
        
        print(f"AI聊天接口接收到请求: {user_message}, 用户名: {username}")
        
        if not user_message or not username:
            return Response('参数错误', status=400)
        
        # 处理AI消息并返回流式响应
        generate = process_ai_message(user_message)
        response = Response(generate(), content_type='text/event-stream')
        response.headers['Cache-Control'] = 'no-cache'
        response.headers['Connection'] = 'keep-alive'
        return response
    except Exception as e:
        print(f"AI聊天接口错误: {e}")
        return Response(f'服务器内部错误: {str(e)}', status=500)

@app.route('/api/music')
def get_music():
    """获取随机音乐"""
    music_info = process_music_message('@音乐一下')
    return jsonify(music_info)

@app.route('/api/weather')
def get_weather():
    """获取指定城市的天气信息"""
    city = request.args.get('city', '北京')
    weather_data = process_weather_message(f'@天气 {city}')
    return jsonify(weather_data)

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
        # 处理@命令
        if content.startswith('@成小理'):
            # 处理AI聊天命令
            pass
        elif content.startswith('@音乐一下'):
            # 处理音乐命令
            music_info = process_music_message(content)
            msg_data = {
                'username': '系统',
                'content': f'🎵 为你推荐音乐：{music_info["name"]} - {music_info["singer"]}',
                'timestamp': timestamp,
                'time': datetime.datetime.now().strftime('%H:%M'),
                'type': 'system'
            }
            rooms['general']['messages'].append(msg_data)
            socketio.emit('message', msg_data, room='general')
            # 同时发送音乐信息给客户端
            socketio.emit('music_info', music_info, room='general')
        elif content.startswith('@天气'):
            # 处理天气命令
            weather_data = process_weather_message(content)
            if weather_data['code'] == 200:
                city = weather_data['data']['city']
                current_weather = weather_data['data']['data'][0]['real_time_weather'][0]
                msg_data = {
                    'username': '系统',
                    'content': f'🌤️  {city} 天气：{current_weather["weather"]}，温度 {current_weather["temperature"]}°C，湿度 {current_weather["humidity"]}，风力 {current_weather["wind_speed"]}m/s',
                    'timestamp': timestamp,
                    'time': datetime.datetime.now().strftime('%H:%M'),
                    'type': 'system'
                }
            else:
                msg_data = {
                    'username': '系统',
                    'content': '抱歉，查询天气失败，请稍后重试。',
                    'timestamp': timestamp,
                    'time': datetime.datetime.now().strftime('%H:%M'),
                    'type': 'system'
                }
            rooms['general']['messages'].append(msg_data)
            socketio.emit('message', msg_data, room='general')
        else:
            # 处理普通消息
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