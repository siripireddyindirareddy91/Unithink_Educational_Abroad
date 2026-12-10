"""Read-only public HEAD checks. Never submits forms, logs in or downloads media."""
from pathlib import Path
import json,urllib.request,urllib.error,concurrent.futures,time
ROOT=Path(__file__).resolve().parent.parent
inventory=json.loads((ROOT/'qa/artifact-inventory.json').read_text())
targets={}
for kind in ['images','resources']:
 for url in inventory[kind]:targets.setdefault(url,[]).append(kind)
for path in inventory['uncapturedProductionPaths']:targets.setdefault('https://unithink.in'+path,[]).append('production-route')
def check(item):
 url,kinds=item
 for attempt in range(2):
  try:
   request=urllib.request.Request(url,method='HEAD')
   with urllib.request.urlopen(request,timeout=15) as response:
    return {'url':url,'kind':kinds,'status':response.status,'redirected':response.url!=url}
  except urllib.error.HTTPError as error:
   return {'url':url,'kind':kinds,'status':error.code}
  except Exception as error:
   if attempt:return {'url':url,'kind':kinds,'status':'unavailable','errorType':type(error).__name__}
   time.sleep(.5)
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
 for record in pool.map(check,targets.items()):
  results.append(record)
  if len(results)%250==0:print('Public HEAD checks:',len(results),'of',len(targets),flush=True)
(ROOT/'qa/network-results.json').write_text(json.dumps(results,indent=2))
from collections import Counter
print('Public HEAD completed:',len(results),'Statuses:',dict(Counter(str(x['status']) for x in results)),flush=True)
