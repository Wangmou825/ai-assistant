from fastapi import FastAPI, Response
from melo.api import TTS
import os

app = FastAPI()
model = TTS(language='ZH', device='cuda')  # 或 'cpu' 如果 GPU 不可用

@app.post("/tts")
async def tts(data: dict):
    text = data.get("text")
    speaker_id = data.get("speaker_id", "ZH")
    output_path = f"/tmp/output_{speaker_id}.wav"
    speaker_ids = model.hps.data.spk2id
    model.tts_to_file(text, speaker_ids[speaker_id], output_path, speed=1.0)
    with open(output_path, "rb") as f:
        audio_data = f.read()
    os.remove(output_path)  # 清理临时文件
    return Response(content=audio_data, media_type="audio/wav")
