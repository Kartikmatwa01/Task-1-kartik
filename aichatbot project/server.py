"""Local HTTP server that connects the chatbot web UI to chatbot.py."""
import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from chatbot import get_response

BASE_DIR = Path(__file__).resolve().parent
HOST = os.environ.get("CHATBOT_HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "8000"))
MAX_BODY_BYTES = 10_000


class ChatbotHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def do_GET(self):
        if urlparse(self.path).path == "/":
            self.path = "/decodelabs-chatbot.html"
        return super().do_GET()

    def do_POST(self):
        if urlparse(self.path).path != "/chat":
            self.send_error(404, "Endpoint not found")
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > MAX_BODY_BYTES:
                self.send_json(413, {"error": "Request body must be between 1 and 10000 bytes."})
                return
            payload = json.loads(self.rfile.read(length))
            message = payload.get("message") if isinstance(payload, dict) else None
            if not isinstance(message, str):
                self.send_json(400, {"error": "Send a JSON object with a string 'message' field."})
                return
            if len(message) > 2000:
                self.send_json(413, {"error": "Message must be 2000 characters or fewer."})
                return
            self.send_json(200, get_response(message))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Request body must contain valid JSON."})

    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), ChatbotHandler)
    print(f"DecodeLabs chatbot running at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down chatbot server...")
    finally:
        server.server_close()
