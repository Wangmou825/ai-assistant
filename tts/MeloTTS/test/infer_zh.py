from melo.api import TTS

# 语速和设备
speed = 1.0
device = 'cpu'  # 可改成 'cuda:0'

text = "我最近在学习machine learning，希望能够在未来的artificial intelligence领域有所建树。"

# 初始化中文 TTS
model = TTS(language='ZH', device=device)

# 获取中文说话人 ID
speaker_ids = model.hps.data.spk2id

# 输出 WAV
output_path = 'zh.wav'
model.tts_to_file(text, speaker_ids['ZH'], output_path, speed=speed)

print(f"生成完成: {output_path}")

