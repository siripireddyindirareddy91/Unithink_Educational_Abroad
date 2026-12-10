"""Recheck corrected built-resource origins and HEAD-restricted images; preserve first run."""
from pathlib import Path
import json,urllib.request,urllib.error,concurrent.futures,collections
ROOT=Path(__file__).resolve().parent.parent
inventory=json.loads((ROOT/'qa/artifact-inventory.json').read_text())
original=json.loads((ROOT/'qa/network-before-fix.json').read_text())
def check(row):
 row=dict(row);url=row['url'];method='HEAD'
 if 'resources' in row['kind'] and url in inventory['localResourceURLs']:
  url='http://127.0.0.1:4180'+inventory['localResourceURLs'][url];row['checkedAgainst']='local-build'
 elif row['status']==403 and 'images' in row['kind']:
  method='GET';row['checkedAgainst']='public-range-get'
 else:return row
 try:
  request=urllib.request.Request(url,method=method,headers={'Range':'bytes=0-0'} if method=='GET' else {})
  with urllib.request.urlopen(request,timeout=20) as response:row['status']=response.status
 except urllib.error.HTTPError as e:row['status']=e.code
 except Exception as e:row['status']='unavailable';row['errorType']=type(e).__name__
 row['method']=method;return row
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:results=list(pool.map(check,original))
(ROOT/'qa/network-results.json').write_text(json.dumps(results,indent=2))
print('Final network check statuses:',dict(collections.Counter(str(x['status']) for x in results)))
print('Bundled asset statuses:',dict(collections.Counter(str(x['status']) for x in results if x.get('checkedAgainst')=='local-build')))
