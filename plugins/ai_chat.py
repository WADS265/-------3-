import requests
import json

# AI配置参数
API_KEY = "sk-pxxfnytzhpgrwzfqgqpuprnmggwcpltdsynxoowitwxcrdxy"
MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"
API_URL = "https://api.siliconflow.cn/v1/chat/completions"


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


def process_ai_message(message):
    """处理AI聊天消息并生成流式响应"""
    # 过滤掉@成小理前缀
    if message.startswith('@成小理'):
        prompt = message[4:].strip()
    else:
        prompt = message
    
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
    
    return generate
