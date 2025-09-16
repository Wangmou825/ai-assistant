import requests

url = "http://localhost:8001/transcribe"
files = {"file": open("/home/bao/my-project/ai-assistant/test/1.mp3", "rb")}
response = requests.post(url, files=files)

print("Status:", response.status_code)
print("Response:", response.text)
