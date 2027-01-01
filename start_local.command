#!/bin/bash
# Nhấp đúp để bật giọng đọc AI trên Mac, rồi mở web học. Lần đầu sẽ tự cài edge-tts.
cd "$(dirname "$0")" || exit 1
PY="./.venv/bin/python3"
if [ ! -x "$PY" ] || ! "$PY" -c "import edge_tts" 2>/dev/null; then
  python3 -m venv .venv && "$PY" -m pip install -q edge-tts || { echo "Chưa cài được edge-tts."; exit 1; }
fi
(sleep 1 && open "https://68.trxavc.com/#/settings") &
exec "$PY" ./server.py
