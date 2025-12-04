
def get_weather(city='北京'):
    """获取指定城市的天气信息"""
    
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
    
    return mock_weather_data


def process_weather_message(message):
    """处理天气请求消息并返回天气信息"""
    # 提取城市名称
    if message.startswith('@天气'):
        parts = message.split()
        if len(parts) > 1:
            city = parts[1]
        else:
            city = '北京'  # 默认城市
    else:
        city = '北京'  # 默认城市
    
    return get_weather(city)
