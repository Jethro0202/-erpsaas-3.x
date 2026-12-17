import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from .pipeline import process
from .security import authorized, rate_limited, HEADERS
class H(BaseHTTPRequestHandler):
    def _send(self,code,obj):
        body=json.dumps(obj).encode()
        self.send_response(code)
        for k,v in HEADERS.items(): self.send_header(k,v)
        self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(body)
    def do_POST(self):
        if self.path!="/process": return self._send(404,{"error":"not found"})
        if rate_limited(self.client_address[0]): return self._send(429,{"error":"rate limited"})
        if not authorized(self.headers.get("Authorization")): return self._send(401,{"error":"unauthorized"})
        n=int(self.headers.get("Content-Length") or 0)
        if n>1_000_000: return self._send(413,{"error":"too large"})
        try: self._send(200,process(json.loads(self.rfile.read(n) or b"{}")))
        except Exception as e: self._send(400,{"error":str(e)})
    def log_message(self,*a): pass
if __name__=="__main__":
    HTTPServer(("127.0.0.1",int(os.environ.get("PORT","8001"))),H).serve_forever()
