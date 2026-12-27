import os, json, time
from http.server import BaseHTTPRequestHandler, HTTPServer
START=time.time()
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ('/health','/healthz'):
            body=json.dumps({"status":"ok","node":"hajimima","uptime_sec":int(time.time()-START)}).encode()
            self.send_response(200); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(body)
        elif self.path=='/':
            body=b"<!doctype html><title>hajimima node</title><h1>hajimima node</h1><p>status: ok</p>"
            self.send_response(200); self.send_header('Content-Type','text/html'); self.end_headers(); self.wfile.write(body)
        else:
            self.send_response(404); self.end_headers()
    def log_message(self,*a): pass
HTTPServer(('0.0.0.0',int(os.environ.get('PORT','10000'))),H).serve_forever()
