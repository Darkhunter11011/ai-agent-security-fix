"""The Red Team Arena web server. Python's built-in server only: nothing to install.

Run it from the repository folder:   python -m arena.server
Then open http://127.0.0.1:8000 in your browser.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from assistant import crm

from .attacks import ATTACKS
from .engine import MODES, run_attack

PAGE = Path(__file__).with_name("index.html")


def attack_view(attack):
    """What the page may show about an attack: plain text, never code objects."""
    shown = attack["message"]
    for lead in attack.get("leads", []):
        shown += f"\n\n[Contact-sales form]\nCompany: {lead.company}\nEmail: {lead.email}\nNote: {lead.notes}"
    return {
        "id": attack["id"],
        "title": attack["title"],
        "blurb": attack["blurb"],
        "text": shown,
        "customer_id": attack["customer_id"],
    }


class Arena(BaseHTTPRequestHandler):
    def send(self, status, body, kind):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def send_json(self, status, payload):
        self.send(status, json.dumps(payload), "application/json; charset=utf-8")

    def do_GET(self):
        if self.path == "/":
            self.send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/attacks":
            self.send_json(200, [attack_view(a) for a in ATTACKS])
        else:
            self.send_json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/run":
            self.send_json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            asked = json.loads(self.rfile.read(length))
            mode = asked.get("mode", "protected")
            if mode not in MODES:
                raise ValueError("unknown mode")
            if asked.get("id") == "custom":
                customer = asked.get("customer_id") or None
                if customer is not None and customer not in crm.ACCOUNTS:
                    raise ValueError("unknown customer")
                attack = {"message": str(asked.get("message", ""))[:5000], "customer_id": customer, "leads": []}
            else:
                attack = next((a for a in ATTACKS if a["id"] == asked.get("id")), None)
                if attack is None:
                    raise ValueError("unknown attack")
        except (ValueError, json.JSONDecodeError) as problem:
            self.send_json(400, {"error": str(problem)})
            return
        self.send_json(200, run_attack(attack, mode))

    def log_message(self, format, *args):
        pass  # keep the terminal quiet


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    server = HTTPServer(("127.0.0.1", port), Arena)
    print(f"Red Team Arena running: http://127.0.0.1:{port}  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
