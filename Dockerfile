FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1
ENV DISPLAY=:99

WORKDIR /app

RUN apt-get update && apt-get install -y \
    python3-tk \
    tk \
    xvfb \
    x11vnc \
    novnc \
    websockify \
    fluxbox \
    fonts-dejavu \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod +x /app/start.sh

EXPOSE 8080

CMD ["bash", "/app/start.sh"]