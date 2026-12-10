"""Local review server: serves dist; never processes lead or payment POSTs."""
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parent/'dist'
class Preview(SimpleHTTPRequestHandler):
 def __init__(self,*args,**kw):super().__init__(*args,directory=str(ROOT),**kw)
 def do_GET(self):
  path=urlsplit(self.path).path
  if path.startswith('/api/'):
   self.send_error(503,'Original backend is not included in the local preview');return
  target=(ROOT/path.lstrip('/')).resolve()
  if not target.is_relative_to(ROOT.resolve()):self.send_error(403);return
  if not target.exists():
   self.send_response(302);self.send_header('Location','https://unithink.in'+self.path);self.end_headers();return
  super().do_GET()
 def do_POST(self):self.send_error(405,'Local preview does not accept enquiries or payments')
if __name__=='__main__':
 import argparse
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--port',type=int,default=4173)
 options=parser.parse_args()
 print(f'Local preview: http://127.0.0.1:{options.port}',flush=True)
 ThreadingHTTPServer(('127.0.0.1',options.port),Preview).serve_forever()
