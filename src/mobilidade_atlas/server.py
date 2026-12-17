"""Local HTTP server (stdlib http.server) + JSON API."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import atlas, demo_input
from .web import PAGE

PORT = 10620


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # keep the terminal quiet
        pass

    def _send(self, status, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _json(self, status, obj):
        self._send(status, json.dumps(obj, ensure_ascii=False))

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/":
            self._send(200, PAGE, "text/html; charset=utf-8")
        elif path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1062", "porta": PORT})
        elif path == "/api/demo":
            data = demo_input()
            self._json(200, {"input": data, "result": atlas(data)})
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        path = self.path.split("?")[0]
        if path != "/api/atlas":
            self._json(404, {"error": "not found"})
            return
        try:
            length = min(int(self.headers.get("Content-Length") or 0), 1_000_000)
            data = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, atlas(data))
        except Exception as e:  # validation / JSON errors -> 400
            self._json(400, {"error": str(e)})


def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve():
    server = make_server()
    print(f"ARA 1062 Urban Mobility Atlas at http://127.0.0.1:{PORT} (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
