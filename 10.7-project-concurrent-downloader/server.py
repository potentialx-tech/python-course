# Practice server: slow pages at http://localhost:8000
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class SlowPage(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        time.sleep(0.5)  # like a slow website
        body = f"<h1>Page {self.path}</h1>".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args) -> None:
        pass  # no messages in the terminal


print("Serving at http://localhost:8000 (Ctrl+C to quit)")
ThreadingHTTPServer(("localhost", 8000), SlowPage).serve_forever()
