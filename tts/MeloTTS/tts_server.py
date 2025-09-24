# tts_server.py
import os
import torch
import logging
from datetime import datetime
from fastapi import FastAPI, HTTPException, Response
from melo.api import TTS

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# FastAPI 实例
app = FastAPI()

# 设置设备
device = "cuda" if torch.cuda.is_available() and os.getenv("USE_CUDA", "1") == "1" else "cpu"
logger.info(f"Using device: {device}")

# 输出目录
OUTPUT_DIR = "/app/outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 初始化 TTS 模型
try:
    model = TTS(language='ZH', device=device)
    speaker_ids = model.hps.data.spk2id
    zh_speaker_id = speaker_ids['ZH']
    logger.info(f"TTS model loaded successfully, using fixed speaker ID for 'ZH': {zh_speaker_id}")
except Exception as e:
    logger.error(f"Failed to load TTS model: {str(e)}")
    raise

@app.post("/tts")
async def tts_endpoint(data: dict):
    try:
        text = data.get("text")
        if not text:
            raise HTTPException(status_code=400, detail="Text is required")

        logger.info(f"Generating TTS for text: {text}")

        # 使用时间戳生成输出文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"output_{timestamp}.wav"
        output_path = os.path.join(OUTPUT_DIR, output_file)

        # 生成音频
        model.tts_to_file(text, zh_speaker_id, output_path, speed=1.0)

        if not os.path.exists(output_path):
            raise HTTPException(status_code=500, detail="Failed to generate audio file")

        logger.info(f"Audio generated: {output_path}")

        # 返回二进制音频数据
        with open(output_path, "rb") as f:
            audio_bytes = f.read()

        return Response(content=audio_bytes, media_type="audio/wav")

    except Exception as e:
        logger.error(f"Error in TTS endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
