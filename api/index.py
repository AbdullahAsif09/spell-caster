"""Runs the AI part of server.py on Vercel. vercel.json sends /ai/spell here as /api?kind=spell, and so on."""
import os, sys
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import server

server.ONLINE = True
server.KEY = (os.environ.get("GROQ_API_KEY") or os.environ.get("GEMINI_API_KEY") or "").strip()


class handler(server.Handler):
    def restore_path(self):
        kind = parse_qs(urlsplit(self.path).query).get("kind")
        if kind:
            self.path = "/ai/" + kind[0]

    def do_GET(self):
        self.restore_path()
        super().do_GET()

    def do_POST(self):
        self.restore_path()
        super().do_POST()
