"""Локальный учебный стенд для ЛР 1–4 и 8."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SITE = Path(__file__).resolve().parent
PAGES = {"lab01", "lab02", "lab03", "lab04"}


class Handler(SimpleHTTPRequestHandler):
    def log_request(self, code="-", size="-"):
        if self.path != "/api/health":
            super().log_request(code, size)

    def do_GET(self):
        if self.path == "/api/health":
            payload = b'{"status":"ok"}'
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        route = self.path.partition("?")[0].strip("/")
        if route not in {"", "index.html", "style.css"}:
            folder, _, filename = route.partition("/")
            if folder not in PAGES or filename not in {"", "index.html", "app.js"}:
                self.send_error(404)
                return
        super().do_GET()


class LabServer(ThreadingHTTPServer):
    # Очередь должна вместить одновременные соединения в опыте с 50 VUs.
    request_queue_size = 128


def make_server(port=8000):
    return LabServer(("127.0.0.1", port), partial(Handler, directory=SITE))


if __name__ == "__main__":
    with make_server() as server:
        print("Откройте в Chrome: http://127.0.0.1:8000", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
