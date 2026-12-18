"""Local HTTP server, 127.0.0.1 only."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo
from .web import PAGE
PORT=16460
class Handler(BaseHTTPRequestHandler):
    def _send(self,code,body,ctype):
        self.send_response(code); self.send_header("Content-Type",ctype)
        self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def _json(self,code,obj): self._send(code,json.dumps(obj).encode(),"application/json")
    def do_GET(self):
        if self.path=="/api/health": self._json(200,{"ok":True,"agente":"ara1646","porta":PORT})
        elif self.path=="/api/demo": self._json(200,demo())
        elif self.path in ("/","/index.html"): self._send(200,PAGE.encode(),"text/html; charset=utf-8")
        else: self._json(404,{"error":"not found"})
    def do_POST(self):
        if self.path!="/api/analyze": self._json(404,{"error":"not found"}); return
        try:
            length=int(self.headers.get("Content-Length",0))
            if length>1_000_000: raise ValueError("body too large")
            data=json.loads(self.rfile.read(length) or b"{}")
            self._json(200,analyze(data["points"]))
        except Exception as e: self._json(400,{"error":str(e)})
    def log_message(self,*a): pass
def make_server(port=PORT): return HTTPServer(("127.0.0.1",port),Handler)
def serve():
    print(f"ARA 1646 Graphing Lab Notebook at http://127.0.0.1:{PORT}")
    make_server().serve_forever()
