FROM python:3.9-slim

# 避免交互安装卡住
ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Etc/UTC

WORKDIR /app

# 在构建阶段不使用任何代理，确保官方源可以访问
ENV http_proxy=""
ENV https_proxy=""

# 安装系统依赖
RUN apt-get update && apt-get install -y --fix-missing \
    build-essential \
    libsndfile1 \
    ffmpeg \
    wget \
    git \
    mecab \
    libmecab-dev \
    && rm -rf /var/lib/apt/lists/*

# 更新 pip
RUN pip install --upgrade pip

# 拷贝依赖文件并安装 Python 包
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install unidic

# 下载 Unidic 字典
RUN python -m unidic download

# 预下载 NLTK 数据，保证离线可用
RUN python -m nltk.downloader cmudict averaged_perceptron_tagger -d /usr/local/share/nltk_data

# 拷贝源码
COPY . /app/

# 暴露端口
EXPOSE 8002

# 启动 FastAPI 服务器
CMD ["uvicorn", "melo.api:app", "--host", "0.0.0.0", "--port", "8002"]
