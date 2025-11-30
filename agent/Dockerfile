FROM python:3.12-slim

RUN apt update && \
    apt install --no-install-recommends -y \
    curl \
    libmagic-dev \
    ffmpeg \
    libsm6 \
    libxext6 \
    && apt clean \
    && apt autoremove \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /api

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

ENV VIRTUAL_ENV=/opt/venv
RUN python3 -m venv $VIRTUAL_ENV
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

RUN pip install -U -q --no-cache-dir pip wheel uv
RUN uv pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
RUN uv pip install -U accelerate sentence-transformers transformers safetensors

COPY requirements.txt .
COPY chinook.db .

RUN uv pip install -r requirements.txt

ADD app/ app/
ADD embedding/ embedding/
ADD data/ data/
ADD vector_db/ vector_db/

EXPOSE 8000

RUN useradd -m -u 1002 agent && chown -R 1002:1002 /api

USER 1002

CMD ["fastapi", "run", "app/server.py"]
