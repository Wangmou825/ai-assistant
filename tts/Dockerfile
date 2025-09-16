# 使用 PyTorch 官方 CUDA 镜像
FROM pytorch/pytorch:2.1.0-cuda11.8-cudnn8-runtime

# 设置工作目录
WORKDIR /app

# 清除所有可能的代理配置
RUN rm -f /etc/apt/apt.conf.d/*proxy* && \
    pip config unset global.proxy || true && \
    unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY || true

# 设置 APT 和 pip 代理
ARG http_proxy
ARG https_proxy
RUN if [ -n "$http_proxy" ]; then \
        echo "Acquire::http::Proxy \"$http_proxy\";" > /etc/apt/apt.conf.d/01proxy; \
        echo "Acquire::https::Proxy \"$https_proxy\";" >> /etc/apt/apt.conf.d/01proxy; \
    fi
RUN if [ -n "$http_proxy" ]; then \
        pip config set global.proxy $http_proxy; \
    fi

# 验证代理配置
RUN cat /etc/apt/apt.conf.d/01proxy || true

# 安装系统依赖
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        ffmpeg espeak-ng && \
    rm -rf /var/lib/apt/lists/*

# 安装 Python 依赖
RUN pip install --no-cache-dir \
    TTS==0.22.0 \
    fastapi==0.115.0 \
    uvicorn==0.30.6

# 复制 TTS 脚本
COPY tts_server.py /app/
COPY requirements.txt /app/

# 安装额外依赖
RUN pip install --no-cache-dir -r requirements.txt

# 设置默认命令
CMD ["uvicorn", "tts_server.py:app", "--host", "0.0.0.0", "--port", "8002"]
