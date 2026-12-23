FROM nvidia/cuda:12.8.0-devel-ubuntu22.04

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl ca-certificates python3 python3-pip python3-venv \
    build-essential libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt
RUN git clone https://github.com/comfyanonymous/ComfyUI.git /opt/ComfyUI \
    && python3 -m pip install --break-system-packages -r /opt/ComfyUI/requirements.txt

COPY scripts/start.sh /usr/local/bin/start-comfyui
RUN chmod +x /usr/local/bin/start-comfyui

EXPOSE 8188
WORKDIR /opt/ComfyUI
ENTRYPOINT ["/usr/local/bin/start-comfyui"]
