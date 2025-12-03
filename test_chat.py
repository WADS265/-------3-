import socketio
import time

# 创建Socket.IO客户端
sio = socketio.Client()

connected = False
message_received = False

# 连接事件
sio.on('connect')
def on_connect():
    global connected
    connected = True
    print('Connected to server')

# 消息接收事件
sio.on('message')
def on_message(data):
    global message_received
    message_received = True
    print(f'Received message: {data}')

# 系统消息事件
sio.on('system_message')
def on_system_message(data):
    print(f'System message: {data}')

try:
    # 连接到服务器
    print('Connecting to server...')
    sio.connect('http://127.0.0.1:5000', namespaces=['/'])
    
    # 等待连接成功
    time.sleep(2)
    
    if not connected:
        print('Failed to connect to server')
    else:
        # 发送测试消息
        print('Sending test message...')
        sio.emit('message', {
            'username': 'test_user',
            'content': 'Hello, this is a test message!',
            'timestamp': time.time()
        })
        
        # 等待消息响应
        time.sleep(3)
        
        if message_received:
            print('Chat message test passed!')
        else:
            print('Chat message test failed: No message received')
            
finally:
    # 断开连接
    sio.disconnect()
    print('Disconnected from server')
