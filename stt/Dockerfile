# --------------------------------------------
# Base: PyTorch 2.4.0 + CUDA 12.1 + cuDNN9 runtime
# --------------------------------------------
FROM pytorch/pytorch:2.4.0-cuda12.1-cudnn9-runtime

# 设置非交互模式，避免 tzdata 卡住
ENV DEBIAN_FRONTEND=noninteractive

# 设置工作目录
WORKDIR /app

# 安装系统依赖，不使用镜像源
RUN apt-get update --fix-missing && \
    apt-get install -y --no-install-recommends \
        ffmpeg \
        libsndfile1 \
        wget \
        curl \
        git \
        tzdata \
        python3-pip \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# 设置 cudnn 库路径
ENV LD_LIBRARY_PATH=/opt/conda/lib/python3.11/site-packages/torch/lib:/usr/local/nvidia/lib:/usr/local/nvidia/lib64:$LD_LIBRARY_PATH

# 安装 Python 依赖
RUN pip install --no-cache-dir \
    fastapi==0.115.0 \
    uvicorn==0.30.6 \
    python-multipart \
    pydub==0.25.1 \
    numpy \
    soundfile \
    "ctranslate2>=4.0,<5" \
    faster-whisper==1.0.3

# 创建输出目录并设置权限
RUN mkdir -p /app/outputs && chmod 777 /app/outputs

# 默认命令
CMD ["uvicorn", "stt_server:app", "--host", "0.0.0.0", "--port", "8001"]
