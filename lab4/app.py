"""Let users read and write data through the app service."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from utils import send_json

DATA_URL = os.environ.get("DATA_URL", "http://127.0.0.1:8000")


class AppHandler(BaseHTTPRequestHandler):
    """Pass data requests to the data service over the Docker network."""

    def forward(self, method: str) -> None:
        if self.path not in ("/", "/health", "/students", "/inventory", "/summary"):
            send_json(self, 404, {"error": "Page not found."})
            return
        path = "/summary" if self.path == "/" else self.path
        try:
            body = None
            if method == "POST":
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size <= 10000:
                    raise ValueError("Send one small record.")
                body = self.rfile.read(size)
            request = Request(DATA_URL + path, data=body, method=method,
                              headers={"Content-Type": "application/json"})
            with urlopen(request, timeout=5) as response:
                send_json(self, response.status, json.load(response))
        except HTTPError as error:
            send_json(self, error.code, json.loads(error.read()))
        except URLError:
            send_json(self, 503, {"error": "The data service is not ready."})
        except ValueError as error:
            send_json(self, 400, {"error": str(error)})

    def do_GET(self) -> None:
        """Read data."""
        self.forward("GET")

    def do_POST(self) -> None:
        """Save data."""
        self.forward("POST")


if __name__ == "__main__":
    port = int(os.environ.get("APP_PORT", "8080"))
    print(f"App service on port {port}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), AppHandler).serve_forever()
