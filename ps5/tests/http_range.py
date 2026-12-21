#!/usr/bin/env python3
"""A tiny HTTP server with Range requests (as real web servers have), for the http:// tests.

  http_range.py <dir> <port> [user:password]

With user:password every request needs that Basic authentication (401 otherwise); each request's outcome is printed
("auth ok" / "auth missing" / "auth wrong", flushed at once) for the tests to read.
"""
import base64, http.server, os, sys

root, port = sys.argv[1], int(sys.argv[2])
need = ('Basic ' + base64.b64encode(sys.argv[3].encode()).decode()) if len(sys.argv) > 3 else None


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=root, **k)

    def send_head(self):
        if need is not None:
            got = self.headers.get('Authorization')
            print('auth ok' if got == need else 'auth missing' if got is None else 'auth wrong', flush=True)
            if got != need:
                self.send_response(401)
                self.send_header('WWW-Authenticate', 'Basic realm="mpc"')
                self.send_header('Content-Length', '0')
                self.end_headers()
                return None
        path = self.translate_path(self.path)
        if not os.path.isfile(path):
            return super().send_head()
        size = os.path.getsize(path)
        rng = self.headers.get('Range')
        f = open(path, 'rb')
        if rng and rng.startswith('bytes='):
            a, _, b = rng[6:].partition('-')
            start = int(a) if a else 0
            end = int(b) if b else size - 1
            end = min(end, size - 1)
            if start >= size:
                self.send_response(416)
                self.send_header('Content-Range', 'bytes */%d' % size)
                self.end_headers()
                f.close()
                return None
            f.seek(start)
            self.send_response(206)
            self.send_header('Content-Range', 'bytes %d-%d/%d' % (start, end, size))
            self.send_header('Content-Length', str(end - start + 1))
        else:
            self.send_response(200)
            self.send_header('Content-Length', str(size))
        self.send_header('Content-Type', 'application/octet-stream')
        self.send_header('Accept-Ranges', 'bytes')
        self.end_headers()
        return f

    def copyfile(self, src, dst):
        rng = self.headers.get('Range')
        if rng:
            a, _, b = rng[6:].partition('-')
            size = os.fstat(src.fileno()).st_size
            end = min(int(b) if b else size - 1, size - 1)
            left = end - src.tell() + 1
            while left > 0:
                d = src.read(min(65536, left))
                if not d:
                    break
                dst.write(d)
                left -= len(d)
        else:
            super().copyfile(src, dst)

    def log_message(self, *a):
        pass


http.server.ThreadingHTTPServer(('127.0.0.1', port), Handler).serve_forever()
