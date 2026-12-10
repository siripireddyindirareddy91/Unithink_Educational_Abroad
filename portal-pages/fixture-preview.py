"""Local-only visual QA fixture. NEVER packaged in dist or deployed.

Uses original published demo branch; never mocks authenticated success.
"""
from pathlib import Path
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
import json,re,mimetypes
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parent.parent
ROUTES=json.loads((ROOT/'portal-pages/pages.json').read_text())
LOOKUP={route:key for key,route in ROUTES.items()}
class Fixture(BaseHTTPRequestHandler):
 def do_GET(self):
  route=urlsplit(self.path).path.rstrip('/')
  if route in LOOKUP:
   source=(ROOT/'dist'/route.lstrip('/')/'index.html').read_text(encoding='utf-8')
   # This substitution exists ONLY in this fixture response, never application files.
   source=re.sub(r'data-pk="[^"]*"','data-pk=""',source)
   source=source.replace('<main ', '<main ',1)
   banner='<aside style="padding:16px;background:#1E3A5F;color:white;font:600 16px/1.6 system-ui">TEST FIXTURE — original published sample data. No signed-in account, real students, payments or uploads. Do not share sample referral links.</aside>'
   source=re.sub(r'(<main\b[^>]*>)',lambda m:m[0]+banner,source,count=1)
   content=source.encode('utf-8');kind='text/html; charset=utf-8'
  else:
   target=(ROOT/'dist'/route.lstrip('/')).resolve()
   if not target.is_relative_to((ROOT/'dist').resolve()) or not target.is_file():self.send_error(404);return
   content=target.read_bytes();kind=mimetypes.guess_type(target)[0] or 'application/octet-stream'
  self.send_response(200);self.send_header('Content-Type',kind);self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(content)
 def do_POST(self):self.send_error(405,'Test fixture cannot send data')
import argparse
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--port',type=int,default=4174)
port=parser.parse_args().port
print(f'TEST FIXTURE ONLY: http://127.0.0.1:{port}/login/',flush=True)
ThreadingHTTPServer(('127.0.0.1',port),Fixture).serve_forever()
