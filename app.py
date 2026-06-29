import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from inference import predict


ROOT_DIR = os.path.dirname(__file__)
STATIC_DIR = os.path.join(ROOT_DIR, "static")
TEMPLATES_DIR = os.path.join(ROOT_DIR, "templates")


class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path

        if path in ["/", "/index.html"]:
            self.serve_file(os.path.join(TEMPLATES_DIR, "index.html"), "text/html; charset=utf-8")
            return

        if path.startswith("/static/"):
            file_path = os.path.join(ROOT_DIR, path.lstrip("/"))
            if os.path.exists(file_path):
                mime_type = self.get_content_type(file_path)
                self.serve_file(file_path, mime_type)
                return

        self.send_error(404, "Not Found")

    def do_POST(self):
        parsed_path = urlparse(self.path)
        if parsed_path.path != "/api/analyze":
            self.send_error(404, "Not Found")
            return

        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        try:
            payload = json.loads(body or "{}")
        except json.JSONDecodeError:
            payload = {}

        text = payload.get("text", "")
        result = predict(text)

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(result).encode("utf-8"))

    def log_message(self, format, *args):
        return

    def serve_file(self, file_path, content_type):
        with open(file_path, "rb") as handle:
            content = handle.read()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(content)

    def get_content_type(self, file_path):
        extension = os.path.splitext(file_path)[1].lower()
        return {
            ".css": "text/css; charset=utf-8",
            ".js": "application/javascript; charset=utf-8",
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".svg": "image/svg+xml",
        }.get(extension, "application/octet-stream")


def main():
    host = "0.0.0.0"
    port = int(os.environ.get("PORT", 8000))
    server = ThreadingHTTPServer((host, port), AppHandler)
    print(f"UI ready at http://localhost:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
