import socket

def test_port(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)
    try:
        result = sock.connect_ex((host, port))
        if result == 0:
            print(f"端口 {port} 已开放")
        else:
            print(f"端口 {port} 未开放，错误码: {result}")
    except Exception as e:
        print(f"测试错误: {e}")
    finally:
        sock.close()

if __name__ == "__main__":
    test_port("127.0.0.1", 5000)