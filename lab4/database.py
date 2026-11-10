"""Serve the SQLite data to the app container."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from controllers import save, summary
from migrate import migrate
from storage import read_records
from utils import send_json


class DataHandler(BaseHTTPRequestHandler):
    """Handle data reads and writes."""

    def do_GET(self) -> None:
        kind = self.path.strip("/")
        if kind == "health":
            read_records("students")
            send_json(self, 200, {"status": "ok"})
        elif kind == "summary":
            send_json(self, 200, summary())
        elif kind in ("students", "inventory"):
            send_json(self, 200, read_records(kind))
        else:
            send_json(self, 404, {"error": "Page not found."})

    def do_POST(self) -> None:
        kind = self.path.strip("/")
        if kind not in ("students", "inventory"):
            send_json(self, 404, {"error": "Page not found."})
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 10000:
                raise ValueError("Send one small record.")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("Send one record.")
            save(kind, data)
            send_json(self, 200, {"saved": True})
        except (ValueError, TypeError) as error:
            send_json(self, 400, {"error": str(error)})


if __name__ == "__main__":
    migrate()
    port = int(os.environ.get("DB_PORT", "8000"))
    print(f"SQLite data service on port {port}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), DataHandler).serve_forever()
