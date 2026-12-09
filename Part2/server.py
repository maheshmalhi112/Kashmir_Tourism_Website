#!/usr/bin/env python3
"""Local server for Discover Kashmir (Python standard library only, no installs).

Run from the `src/` folder:   python3 server.py            (then open http://localhost:8000/)
It serves the website files and provides a MOCK endpoint:  POST /api/mock/enquiries
The mock endpoint validates the JSON, replies with JSON and stores nothing (no personal data is written anywhere).
Replies: 201 accepted | 400 not JSON | 422 invalid fields.
"""
import gzip, json, os, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
REQUIRED = ('name', 'email', 'month', 'group', 'message')
counter = {'n': 0}
TEXT_TYPES = ('.html', '.css', '.js', '.json', '.svg', '.xml', '.txt')   # compressed like a real web host does (GitHub Pages also gzips these)
_gz = {}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=HERE, **k)

    def _json(self, status, body):
        data = json.dumps(body).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        # Send text files gzip-compressed when the browser accepts it (images are already compressed and go through unchanged).
        path = self.translate_path(self.path)
        if os.path.isdir(path):
            for name in ('index.html',):
                if os.path.isfile(os.path.join(path, name)):
                    path = os.path.join(path, name)
        if os.path.isfile(path) and path.endswith(TEXT_TYPES) and 'gzip' in self.headers.get('Accept-Encoding', ''):
            mtime = os.path.getmtime(path)
            hit = _gz.get(path)
            if not hit or hit[0] != mtime:
                with open(path, 'rb') as f:
                    hit = _gz[path] = (mtime, gzip.compress(f.read(), 6))
            self.send_response(200)
            self.send_header('Content-Type', self.guess_type(path))
            self.send_header('Content-Encoding', 'gzip')
            self.send_header('Vary', 'Accept-Encoding')
            self.send_header('Content-Length', str(len(hit[1])))
            self.end_headers()
            self.wfile.write(hit[1])
            return
        return super().do_GET()

    def do_POST(self):
        if self.path != '/api/mock/enquiries':
            return self._json(404, {'error': 'Not found'})
        try:
            length = int(self.headers.get('Content-Length', '0'))
            payload = json.loads(self.rfile.read(min(length, 20000)) or b'{}')
            if not isinstance(payload, dict):
                raise ValueError
        except ValueError:
            return self._json(400, {'error': 'Body must be a JSON object'})
        missing = [f for f in REQUIRED if payload.get(f) in (None, '')]
        if missing:
            return self._json(422, {'error': 'Missing fields', 'fields': missing})
        counter['n'] += 1
        # Nothing from the payload is stored or printed.
        return self._json(201, {'id': 'mock-%04d' % counter['n'], 'received': True})

    def log_message(self, fmt, *args):
        sys.stderr.write('%s - %s\n' % (self.address_string(), fmt % args))


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    print('Discover Kashmir on http://localhost:%d/  (Ctrl+C to stop)' % port)
    ThreadingHTTPServer(('127.0.0.1', port), Handler).serve_forever()
