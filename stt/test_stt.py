import requests

# 服务地址
url = "http://localhost:8001/transcribe"

# 上传音频文件
with open("1.mp3", "rb") as f:
    files = {"file": f}
    response = requests.post(url, files=files)

# 输出识别结果
print(response.json())
