"""Read-only HTTP verification of every captured public page on the deployed UI."""
from concurrent.futures import ThreadPoolExecutor,as_completed
from urllib.request import urlopen
from pathlib import Path
import json,hashlib
ROOT=Path(__file__).resolve().parent.parent
BASE='https://unithink-education-stitch.vercel.app'
rows=json.loads((ROOT/'stitch-layouts/route-screen-map.json').read_text())
composition_version=hashlib.sha256((ROOT/'visual-updates/compositions.css').read_bytes()).hexdigest()[:12]
premium_version=hashlib.sha256((ROOT/'visual-updates/premium.css').read_bytes()).hexdigest()[:12]
folio_version=hashlib.sha256((ROOT/'visual-updates/folios.css').read_bytes()).hexdigest()[:12]
version=hashlib.sha256((ROOT/'stitch-layouts/layouts.css').read_bytes()).hexdigest()[:12]
def check(row):
 try:
  with urlopen(BASE+row['route'],timeout=30) as response:
   html=response.read().decode('utf8')
   if 'data-page-folio=' not in html or f'/visual-updates/folios.css?v={folio_version}' not in html:raise ValueError('Missing current page folio')
   if html.count('data-home-navigation')!=2:raise ValueError('Missing desktop/mobile Home navigation')
   return {'route':row['route'],'status':response.status,'layout':f'data-stitch-layout="{row["layout"]}"' in html,'currentStyles':f'/stitch-layouts/layouts.css?v={version}' in html,'premiumStyles':f'/visual-updates/premium.css?v={premium_version}' in html,'composition':row['route'] not in ['/','/study-abroad'] or f'/visual-updates/compositions.css?v={composition_version}' in html}
 except Exception as error:return {'route':row['route'],'status':getattr(error,'code',None),'error':type(error).__name__}
results=[]
with ThreadPoolExecutor(max_workers=8) as pool:
 for future in as_completed([pool.submit(check,row) for row in rows]):
  results.append(future.result())
  if len(results)%100==0:print('Checked',len(results),'routes',flush=True)
failures=[row for row in results if row.get('status')!=200 or not row.get('layout') or not row.get('currentStyles') or not row.get('premiumStyles') or not row.get('composition')]
report={'base':BASE,'checked':len(results),'passed':len(results)-len(failures),'failures':failures,'results':sorted(results,key=lambda row:row['route'])}
(ROOT/'qa/deployed-all-pages.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({key:report[key] for key in ['base','checked','passed','failures']}),flush=True)
raise SystemExit(bool(failures))
