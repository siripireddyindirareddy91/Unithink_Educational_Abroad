"""Best-effort availability checks of existing external HTTP links; no messages/submissions."""
from pathlib import Path
from urllib.parse import urlsplit
import urllib.request,urllib.error,concurrent.futures,json,collections
ROOT=Path(__file__).resolve().parent.parent
data=json.loads((ROOT/'qa/artifact-inventory.json').read_text())
urls=[u for u in data['links'] if urlsplit(u).scheme in ['http','https'] and urlsplit(u).netloc not in ['unithink.in','www.unithink.in']]
def check(url):
 parsed=urlsplit(url)
 if parsed.username or parsed.password:return {'url':'[credential-bearing URL omitted]','status':'not-checked'}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,method='HEAD'),timeout=12) as response:return {'url':url,'status':response.status,'redirected':response.url!=url}
 except urllib.error.HTTPError as error:return {'url':url,'status':error.code}
 except Exception as error:return {'url':url,'status':'unavailable','errorType':type(error).__name__}
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 for row in pool.map(check,urls):
  results.append(row)
  if len(results)%250==0:print('External links checked:',len(results),'of',len(urls),flush=True)
(ROOT/'qa/external-link-results.json').write_text(json.dumps(results,indent=2))
print('External HEAD results:',len(results),dict(collections.Counter(str(x['status']) for x in results)),flush=True)
