#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def _read_body(self):
        length = int(self.headers.get('Content-Length', 0))
        return self.rfile.read(length).decode('utf-8', errors='replace') if length else ''

    def _respond(self):
        body = self._read_body()
        payload = (
            f"Method:  {self.command}\n"
            f"Path:    {self.path}\n"
            f"Body:    {body!r}\n"
        )
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.send_header('Content-Length', str(len(payload.encode('utf-8'))))
        self.end_headers()
        self.wfile.write(payload.encode('utf-8'))
        print('---- incoming request ----')
        print(payload, flush=True)

    def do_GET(self):
        self._respond()

    def do_POST(self):
        self._respond()

    def do_QUERY(self):
       self._respond()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Allow', 'GET, POST, QUERY, OPTIONS, HEAD')
        self.send_header('Content-Length', '0')
        self.end_headers()

    def do_HEAD(self):
        self.send_response(200)
        self.send_header('Allow', 'GET, POST, QUERY, OPTIONS, HEAD')
        self.send_header('Accept-Query', 'application/x-www-form-urlencoded')
        self.send_header('Content-Length', '0')
        self.end_headers()

    def log_message(self, fmt, *args):
        pass

if __name__ == '__main__':
    print("running on http://127.0.0.1:8080  (Ctrl+C to stop)")
    HTTPServer(('127.0.0.1', 8080), Handler).serve_forever()
