import json
import socket
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from game_rules import rules_payload


HOST = "0.0.0.0"
PREFERRED_PORT = 8010
ROOT = Path(__file__).parent.resolve()


class GameHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        if self.path == "/api/paytable":
            self.send_json(rules_payload())
            return
        super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_json(self, payload):
        body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    port = find_open_port(PREFERRED_PORT)
    server = ThreadingHTTPServer((HOST, port), GameHandler)
    print(f"水果机游戏已启动: http://127.0.0.1:{port}/static/index.html")
    print(f"手机访问: 让手机和电脑连接同一 Wi-Fi，然后用电脑局域网 IP + :{port}/static/index.html 打开")
    server.serve_forever()


def find_open_port(start_port):
    for port in range(start_port, start_port + 50):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            try:
                sock.bind((HOST, port))
            except OSError:
                continue
            return port
    raise RuntimeError("没有找到可用端口，请关闭占用端口的程序后重试。")


if __name__ == "__main__":
    main()
