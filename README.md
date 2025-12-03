# 聊天应用项目

## 项目简介
这是一个基于Flask和SocketIO开发的实时聊天应用，支持普通聊天、AI对话、电影播放和音乐播放等功能。

## 功能特性

### 1. 基本聊天功能
- 实时消息发送和接收
- 支持@提及功能
- 消息时间戳显示
- 在线用户管理

### 2. AI对话功能 (@成小理)
- 用户可以通过发送"@成小理"开头的消息与AI进行对话
- 使用Server-Sent Events (SSE)实现流式响应
- AI回复实时显示

### 3. 电影播放功能 (@电影)
- 用户可以通过发送"@电影 [URL]"来播放电影
- 自动解析电影URL并生成iframe播放器
- 支持全屏播放

### 4. 音乐播放功能 (@音乐一下)
- 用户可以通过发送"@音乐一下"获取随机音乐
- 显示专辑封面、歌曲名称和歌手信息
- 内置音频播放器

## 技术栈

### 后端
- **Flask**: Web框架
- **Flask-SocketIO**: 实时通信
- **Flask-CORS**: 跨域资源共享
- **Requests**: API调用

### 前端
- **HTML5**: 页面结构
- **CSS3**: 样式设计
- **JavaScript**: 交互逻辑
- **Socket.IO Client**: 实时通信

## 安装和启动

### 1. 环境要求
- Python 3.7+
- pip

### 2. 安装依赖
```bash
# 进入项目目录
cd 项目目录

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows
env\Scripts\activate
# Linux/Mac
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 3. 启动应用
```bash
# 运行Flask应用
python app.py
```

应用将在 http://127.0.0.1:5000 启动

## 配置方法

### 1. 应用配置
在`app.py`文件中可以修改以下配置：

```python
# 应用密钥
app.config['SECRET_KEY'] = 'secret_key'

# 服务器端口和主机
if __name__ == '__main__':
    socketio.run(app, host='127.0.0.1', port=5000, debug=True)
```

### 2. API配置

#### 音乐API配置
在`app.py`文件中的`get_music`函数中可以修改音乐API配置：

```python
@app.route('/api/music')
def get_music():
    api_url = 'https://v2.xxapi.cn/api/randomkuwo'
    headers = {
        'User-Agent': 'xiaoxiaoapi/1.0.0'
    }
    # ...
```

## 功能使用说明

### 1. 发送普通消息
直接在输入框中输入消息内容，点击发送按钮即可。

### 2. 与AI对话
在输入框中输入以"@成小理"开头的消息，例如：
```
@成小理 你好，今天天气怎么样？
```

### 3. 播放电影
在输入框中输入以"@电影"开头的消息，并附带电影URL，例如：
```
@电影 https://www.example.com/movie-url
```

### 4. 播放音乐
在输入框中输入"@音乐一下"，系统将自动获取并播放随机音乐。

## 项目结构

```
项目目录/
├── app.py                 # 主应用文件
├── templates/
│   ├── login.html         # 主要聊天页面
│   └── login_simple.html  # 简化登录页面
├── venv/                  # 虚拟环境目录
├── __pycache__/           # Python编译文件
├── README.md              # 项目说明文档
└── requirements.txt       # 依赖列表
```

## 开发指南

### 1. 添加新功能的步骤

#### 后端开发
1. 在`app.py`中添加新的路由或SocketIO事件处理函数
2. 实现相应的业务逻辑
3. 测试API是否正常工作

#### 前端开发
1. 在`login.html`中添加新的功能按钮或输入处理逻辑
2. 实现相应的JavaScript函数
3. 设计UI界面
4. 测试功能是否正常工作

### 2. 代码示例

#### 添加新的@功能

**后端**：
```python
@app.route('/api/new-feature')
def new_feature():
    # 实现业务逻辑
    return jsonify(result)
```

**前端**：
```javascript
// 在sendMessage函数中添加新功能判断
else if (message.startsWith('@新功能')) {
    // 处理新功能
    processNewFeature(message);
}

// 实现新功能处理函数
function processNewFeature(message) {
    // 发送请求到后端
    fetch('/api/new-feature')
        .then(response => response.json())
        .then(data => {
            // 处理响应数据
        });
}
```

## 注意事项

1. 确保在开发前激活虚拟环境
2. 开发过程中注意代码规范
3. 添加新功能时要进行充分测试
4. 定期备份项目文件
5. 音乐API可能存在限制，请合理使用

## 后续开发方向

1. 添加用户认证和权限管理
2. 支持文件上传和下载
3. 实现私聊功能
4. 添加消息历史记录
5. 优化UI设计，支持响应式布局
6. 添加表情和贴纸功能
7. 支持多语言

## 联系方式

如有问题或建议，请联系项目维护人员。

---

**版本**：1.0.0
**最后更新**：2023年12月3日