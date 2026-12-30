# the same strict rules the hosted page has
import http.server,os
import sys;os.chdir(sys.argv[1] if len(sys.argv)>1 else '../app')
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(s):
        s.send_header('Content-Security-Policy',"default-src 'none';script-src 'self' 'unsafe-inline';style-src 'self' 'unsafe-inline' https://fonts.googleapis.com;font-src https://fonts.gstatic.com data:;img-src 'self' data: blob:;media-src 'self' data: blob:;connect-src 'self';worker-src 'none'");super().end_headers()
    def log_message(s,*a):pass
http.server.ThreadingHTTPServer(('',8125),H).serve_forever()
