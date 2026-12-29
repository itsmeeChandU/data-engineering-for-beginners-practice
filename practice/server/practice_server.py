"""A small practice server on your own computer. Nobody out in the world gets a question from you.

    python practice_server.py        starts it; Ctrl+C ends it

It has five addresses, and each one answers with a number:
    /rates           200, today's exchange rates (invented)
    /busy            503, always
    /too-fast        429, always
    /ratse           404, there is no such page
    /rates-tonight   503 twice, then 200, then the same from the start
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8472
RATES = {"date": "2026-09-30", "EUR": 0.85, "GBP": 0.74, "JPY": 148.2}


class Practice(BaseHTTPRequestHandler):
    asked_tonight = 0

    def log_message(self, *_):
        pass

    def reply(self, number, body):
        print(self.path, "->", number, flush=True)
        self.send_response(number)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

    def do_GET(self):
        if self.path == "/rates":
            return self.reply(200, RATES)
        if self.path == "/busy":
            return self.reply(503, {"error": "try later"})
        if self.path == "/too-fast":
            return self.reply(429, {"error": "too many requests"})
        if self.path == "/rates-tonight":
            Practice.asked_tonight += 1
            if Practice.asked_tonight % 3:
                return self.reply(503, {"error": "try later"})
            return self.reply(200, RATES)
        self.reply(404, {"error": "no such page"})


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", PORT), Practice)
    print(f"The practice server listens at http://127.0.0.1:{PORT}. Ctrl+C ends it.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Closed.")
