"""Local-only proxy for trying YouVersion pages on this Mac: it adds the app key, so no page and no file ever holds it.

    YVP_APP_KEY="$(security find-generic-password -a open-scripture-systems -s youversion-platform-app-key -w)" \
      python3 scripts/yv_dev_proxy.py            # then a page sets YV.provider = () => ({ base: 'http://127.0.0.1:8792/v1' })

It listens on 127.0.0.1 only, forwards GET /v1/bibles/... to api.youversion.com with the X-YVP-App-Key header, and
passes the answer straight back with its Cache-Control, Vary, ETag and Last-Modified unchanged (no response cache,
no copy on disk, no log of bodies or of the key). It is a development tool: the public
site's way of reaching YouVersion is the yv-oss-key decision, not this script.
"""
import http.server
import os
import re
import sys
import urllib.request

API = 'https://api.youversion.com'
PORT = int(os.environ.get('YV_PROXY_PORT', '8792'))
ALLOW = re.compile(r'^/v1/bibles/\d+(/passages/[0-9A-Za-z.%-]+)?(\?[a-z_=&a-z0-9]*)?$')


class Proxy(http.server.BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):  # the path only: never the key or the body
        sys.stderr.write('yv proxy %s %s\n' % (self.command, self.path.split('?')[0]))

    def do_GET(self):
        if not ALLOW.match(self.path):
            self.send_error(404, 'only /v1/bibles/... is proxied')
            return
        req = urllib.request.Request(API + self.path, headers={'X-YVP-App-Key': KEY, 'Accept': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                body, status, hdrs = r.read(), r.status, r.headers
        except urllib.error.HTTPError as e:
            body, status, hdrs = b'{}', e.code, e.headers
        self.send_response(status)
        self.send_header('Content-Type', hdrs.get('Content-Type', 'application/json'))
        for h in ('Cache-Control', 'Vary', 'ETag', 'Last-Modified'):  # passed through unchanged; nothing is cached here
            if hdrs.get(h):
                self.send_header(h, hdrs.get(h))
        self.send_header('Access-Control-Allow-Origin', self.headers.get('Origin') if (self.headers.get('Origin') or '').startswith('http://127.0.0.1') else 'http://127.0.0.1')
        self.end_headers()
        self.wfile.write(body)


if __name__ == '__main__':
    KEY = os.environ.get('YVP_APP_KEY', '')
    if not KEY:
        sys.exit('set YVP_APP_KEY from the Keychain first (see the top of this file)')
    print('yv proxy on http://127.0.0.1:%d/v1 (local only)' % PORT)
    http.server.ThreadingHTTPServer(('127.0.0.1', PORT), Proxy).serve_forever()
