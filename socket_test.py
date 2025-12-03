import socket

# 创建一个简单的TCP服务器
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind(('0.0.0.0', 5004))
sock.listen(1)
print('服务器已启动，监听端口5004...')

while True:
    conn, addr = sock.accept()
    print(f'客户端连接: {addr}')
    conn.send(b'Hello, client!')
    conn.close()