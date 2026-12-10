"""Read-only capture of additional sitemap pages; bounded concurrent requests."""
from pathlib import Path
import json,urllib.request,concurrent.futures,time,re
ROOT=Path(__file__).resolve().parent.parent
routes=json.loads((ROOT/'responsive/routes.json').read_text())
(ROOT/'references/responsive').mkdir(exist_ok=True)
def fetch(item):
 route,record=item;path=ROOT/record['source']
 if path.exists():return {'route':route,'cached':True}
 for attempt in range(3):
  try:
   response=urllib.request.urlopen('https://unithink.in'+route,timeout=35)
   path.write_bytes(response.read())
   return {'route':route,'status':response.status,'finalUrl':response.url}
  except Exception as error:
   if attempt==2:return {'route':route,'error':type(error).__name__}
   time.sleep(1)
items=[x for x in routes.items() if x[1]['group']=='additional']
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
 results=[]
 for result in pool.map(fetch,items):
  results.append(result)
  if len(results)%100==0:print('Captured',len(results),'of',len(items),flush=True)
(ROOT/'responsive/capture-results.json').write_text(json.dumps(results,indent=2))
print('Capture completed:',len(results),'Errors:',sum('error' in x for x in results),flush=True)
