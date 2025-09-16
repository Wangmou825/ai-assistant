from fastapi import FastAPI, Response
from vits import VitsModel
import torch
import torchaudio
import io

app = FastAPI()
model = VitsModel.from_pretrained("/models/vits-mandarin")

@app.post("/synthesize")
async def synthesize(text: str):
    audio = model(text, language="zh").numpy()
    buffer = io.BytesIO()
    torchaudio.save(buffer, torch.tensor(audio), sample_rate=22050, format="wav")
    buffer.seek(0)
    return Response(content=buffer.getvalue(), media_type="audio/wav")
