import os
from fastapi import FastAPI, UploadFile, File
from faster_whisper import WhisperModel

app = FastAPI()

# 模型路径（你挂载的目录）
MODEL_PATH = "/app/models/whisper-large-v3-ct2"

# 初始化模型
model = WhisperModel(MODEL_PATH, device="cuda")

# --- 检查并修复 n_mels ---
expected_n_mels = getattr(model.model, "n_mels", None)
current_n_mels = model.feature_extractor.mel_filters.shape[0]

if expected_n_mels and expected_n_mels != current_n_mels:
    print(f"[WARN] n_mels mismatch: model expects {expected_n_mels}, "
          f"but feature_extractor has {current_n_mels}. Fixing...")
    model.feature_extractor.mel_filters = model.feature_extractor.get_mel_filters(
        model.feature_extractor.sampling_rate,
        model.feature_extractor.n_fft,
        n_mels=expected_n_mels
    )
    print(f"[INFO] mel_filters updated to {expected_n_mels} dims")
else:
    print(f"[INFO] n_mels check passed: {current_n_mels}")

# API endpoint
@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    try:
        audio_path = f"/app/outputs/{file.filename}"
        with open(audio_path, "wb") as f:
            f.write(await file.read())

        segments, _ = model.transcribe(audio_path)

        text = "".join([segment.text for segment in segments])
        return {"text": text}

    except Exception as e:
        return {"error": str(e)}
