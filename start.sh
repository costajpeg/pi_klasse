#!/bin/bash
set -e

export DISPLAY=:99

: "${VNC_PASSWORD:?Configure VNC_PASSWORD}"

Xvfb :99 -screen 0 1440x900x24 &
sleep 2

fluxbox &

mkdir -p /root/.vnc
x11vnc -storepasswd "$VNC_PASSWORD" /root/.vnc/passwd

x11vnc -display :99 \
    -forever \
    -localhost \
    -rfbauth /root/.vnc/passwd \
    -rfbport 5900 &

python main.py &

exec websockify \
    --web=/usr/share/novnc \
    0.0.0.0:${PORT:-8080} \
    localhost:5900