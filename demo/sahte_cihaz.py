"""Fake v1 RFID attendance device for trying pts without hardware.

Mimics the HTTP endpoints of the v1 ESP32 firmware using only the standard
library. Daily files are generated from the sample records in kayıtlar/kayit.txt.

Usage: python demo/sahte_cihaz.py [port]   (default 127.0.0.1:5000)
"""
import json
import sys
from collections import defaultdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
KAYIT_PATH = ROOT / "kayıtlar" / "kayit.txt"
PERSONEL_PATH = ROOT / "kayıtlar" / "veri2.txt"


def load_daily_files():
    """Split 'card_id,YYYY-MM-DD HH:MM:SS' lines into one file per day."""
    days = defaultdict(list)
    if KAYIT_PATH.exists():
        for line in KAYIT_PATH.read_text(encoding="utf-8", errors="replace").splitlines():
            parts = line.strip().split(",")
            if len(parts) == 2 and len(parts[1]) >= 10:
                days[parts[1][:10] + ".txt"].append(line.strip())
    return {name: "\n".join(lines) + "\n" for name, lines in sorted(days.items())}


DAILY_FILES = load_daily_files()
personel_text = PERSONEL_PATH.read_text(encoding="utf-8") if PERSONEL_PATH.exists() else ""


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, content_type="text/plain; charset=utf-8"):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/dosya_listesi":
            self._send(200, json.dumps(list(DAILY_FILES)), "application/json")
        elif url.path == "/dosya_icerik":
            name = parse_qs(url.query).get("dosya", [None])[0]
            if name is None:
                self._send(400, "Dosya parametresi eksik!")
            elif name not in DAILY_FILES:
                self._send(404, "Dosya bulunamadı!")
            else:
                self._send(200, DAILY_FILES[name])
        elif url.path == "/personeller":
            self._send(200, personel_text)
        else:
            self._send(404, "Bulunamadı")

    def do_POST(self):
        global personel_text
        if urlparse(self.path).path != "/upload":
            self._send(404, "Bulunamadı")
            return
        length = int(self.headers.get("Content-Length", 0))
        # Kept in memory only; the fake device never writes to disk.
        personel_text = self.rfile.read(length).decode("utf-8", errors="replace")
        self._send(200, "Dosya başarıyla yüklendi.")

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, fmt, *args):
        print("[sahte cihaz]", fmt % args)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Sahte cihaz hazır: http://127.0.0.1:{port}  ({len(DAILY_FILES)} günlük dosya)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
