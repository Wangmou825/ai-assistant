这是一个简单的ai语言助手，目标是通过docker将三个模型串联起来，模型1采用whisper-large-v3进行语音识别，模型2采用MeloTTS进行语音输出，模型3采用llama进行思考
三个模型通过docker compose up -d同时启动
#lamma3.1测试指令
curl -x "" http://localhost:11500/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "model": "llama3.1:latest",
    "prompt": "你好，可以帮我写一首小诗吗？",
    "max_tokens": 200,
    "stream": false
  }'

