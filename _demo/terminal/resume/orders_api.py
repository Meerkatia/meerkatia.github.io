"""80 pages of 1,000 orders each, about 60 ms a page. Standard library only."""
import json, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PAGES, SIZE = 80, 1000


class Orders(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        page = int(parse_qs(urlparse(self.path).query).get("page", ["1"])[0])
        first = (page - 1) * SIZE
        rows = [{"order_id": first + i + 1, "amount": round(5 + (first + i) % 97 * 1.25, 2)}
                for i in range(SIZE)] if page <= PAGES else []
        time.sleep(0.06)
        body = json.dumps(rows).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


ThreadingHTTPServer(("127.0.0.1", 8765), Orders).serve_forever()
