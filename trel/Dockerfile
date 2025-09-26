FROM python:3.12-slim

RUN apt-get update && \
    apt-get install -y git git-lfs && \
    build-essential \
    wget \
    cmake \
    libgl1-mesa-glx \
    libxml2-dev \
    zlib1g-dev \
    ninja-build \
    libglm-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /usr/src/app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 7860

CMD ["python", "app.py"]