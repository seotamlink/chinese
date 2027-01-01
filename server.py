#!/usr/bin/env python3
"""
Máy chủ cục bộ cho Tiếng Trung không khó (seotamlink/chinese)
tích hợp sẵn giọng đọc AI Neural tiếng Trung tự nhiên bằng mã nguồn mở edge-tts.

Chạy:
  ./.venv/bin/python3 server.py
  hoặc nhấp đúp start_local.command
"""
import asyncio
import hashlib
import json
import os
import re
import sys
import urllib.parse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import edge_tts

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.path.join(ROOT_DIR, ".tts_cache")
os.makedirs(CACHE_DIR, exist_ok=True)

NEURAL_VOICES = [
    {"id": "zh-CN-XiaoxiaoNeural", "label": "Hiểu Hiểu · Nữ Bắc Kinh (tự nhiên)", "gender": "f"},
    {"id": "zh-CN-XiaoyiNeural", "label": "Hiểu Nghệ · Nữ trẻ trung dịu dàng", "gender": "f"},
    {"id": "zh-CN-YunxiNeural", "label": "Vân Hi · Nam trẻ trung tự nhiên", "gender": "m"},
    {"id": "zh-CN-YunjianNeural", "label": "Vân Kiện · Nam trầm rõ ràng", "gender": "m"},
    {"id": "zh-CN-YunyangNeural", "label": "Vân Dương · Nam phát thanh chuẩn", "gender": "m"},
    {"id": "zh-CN-YunxiaNeural", "label": "Vân Hạ · Giọng bé trai", "gender": "m"},
]
# Chỉ các trang này được gọi giọng đọc trên máy bạn
ALLOWED_ORIGINS = {"https://68.trxavc.com", "http://127.0.0.1:8000", "http://localhost:8000"}
VALID_VOICE_IDS = {v["id"] for v in NEURAL_VOICES}


def clean_text(text: str) -> str:
    s = str(text or "")
    s = re.sub(r"……|\.\.\.", "，", s)
    s = re.sub(r"\s*/\s*", "，", s)
    s = re.sub(r"[—–]", "，", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s[:600]


async def synth_to_file(text: str, voice: str, out_path: str):
    comm = edge_tts.Communicate(text, voice)
    await comm.save(out_path)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT_DIR, **kwargs)

    def send_cors(self):
        origin = self.headers.get("Origin", "")
        if origin in ALLOWED_ORIGINS:
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Vary", "Origin")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-TTKK")

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_cors()
        self.end_headers()

    def end_headers(self):
        if not self.path.startswith("/api/tts?"):
            self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        # Trang lạ thì không phục vụ giọng đọc
        if parsed.path.startswith("/api/tts") and self.headers.get("Origin", "") not in ALLOWED_ORIGINS | {""}:
            self.send_error(403, "Origin not allowed")
            return

        if parsed.path == "/api/tts/status":
            body = json.dumps(
                {"ready": True, "engine": "edge-tts", "voices": NEURAL_VOICES},
                ensure_ascii=False,
            ).encode("utf-8")
            self.send_response(200)
            self.send_cors()
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if parsed.path == "/api/tts":
            qs = urllib.parse.parse_qs(parsed.query)
            text = clean_text((qs.get("text") or [""])[0])
            voice = (qs.get("voice") or ["zh-CN-XiaoxiaoNeural"])[0]
            if voice not in VALID_VOICE_IDS:
                voice = "zh-CN-XiaoxiaoNeural"
            if not text:
                self.send_error(400, "Missing text")
                return

            key = hashlib.md5(f"{voice}::{text}".encode("utf-8")).hexdigest()[:16]
            out_path = os.path.join(CACHE_DIR, f"{key}.mp3")

            if not (os.path.exists(out_path) and os.path.getsize(out_path) > 200):
                tmp_path = out_path + f".{os.getpid()}.tmp"
                try:
                    asyncio.run(synth_to_file(text, voice, tmp_path))
                    os.replace(tmp_path, out_path)
                except Exception as e:
                    if os.path.exists(tmp_path):
                        try:
                            os.remove(tmp_path)
                        except OSError:
                            pass
                    self.send_error(502, f"TTS error: {e}")
                    return

            with open(out_path, "rb") as f:
                data = f.read()
            self.send_response(200)
            self.send_cors()
            self.send_header("Content-Type", "audio/mpeg")
            self.send_header("Cache-Control", "public, max-age=31536000")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return

        return super().do_GET()

    def log_message(self, fmt, *args):
        if "/api/tts" in (args[0] if args else ""):
            sys.stdout.write("[TTS] " + (fmt % args) + "\n")
            sys.stdout.flush()


def main():
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print("========================================================")
    print("  Tieng Trung Khong Kho - Neural TTS Server (edge-tts)")
    print("  Hoc tai: https://68.trxavc.com (Cai dat > Noi voi may nay)")
    print("  Nhan Ctrl+C de dung.")
    print("========================================================", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDa dung server.")


if __name__ == "__main__":
    main()
