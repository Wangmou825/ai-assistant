#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from melo.api import TTS

def main():
    # 输入文本
    text = "你好, 这是一个离线测试."
    
    # 输出文件
    output_path = "output.wav"
    
    # 设备，可以是 "cpu" 或 "cuda:0"
    device = "cuda" if os.environ.get("USE_CUDA", "1") == "1" else "cpu"
    
    # 语速
    speed = 1.0

    # 加载中文 TTS 模型
    model = TTS(language='ZH', device=device)
    
    # 获取 speaker_id，默认中文 speaker
    speaker_ids = model.hps.data.spk2id
    zh_speaker = speaker_ids['ZH']

    # 生成音频文件
    model.tts_to_file(text, zh_speaker, output_path, speed=speed)

    print(f"TTS 完成，音频已保存为 {output_path}")

if __name__ == "__main__":
    main()
