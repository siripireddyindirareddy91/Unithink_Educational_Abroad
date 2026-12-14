from pathlib import Path
import json,hashlib,re
root=Path(__file__).resolve().parent.parent.parent
records=json.loads((root/'college-data/colleges.json').read_text(encoding='utf8'))
enrichment=json.loads((root/'college-data/detail-enrichment.json').read_text(encoding='utf8'))
ids={c['id'] for c in records}
def check(value):
 if isinstance(value,dict):
  if 'text' in value or 'year' in value or 'date' in value:
   assert 'source' in value,'Every detail requires provenance'
  if 'source' in value:
   source=value['source'];assert source['url'].startswith('https://');assert source['checked_on']=='2026-12-14'
  for k,v in value.items():
   if k!='source':check(v)
 elif isinstance(value,list):
  for v in value:check(v)
for r in enrichment:
 assert r['college_id'] in ids;check(r['details'])
manifest=json.loads((root/'qa/college-details-build.json').read_text(encoding='utf8'))
assert len(manifest['routes'])==len(records)+1
for route,digest in manifest['routeHashes'].items():
 p=root/'dist'/route.lstrip('/')/'index.html';text=p.read_text(encoding='utf8');assert hashlib.sha256(p.read_bytes()).hexdigest()==digest;assert text.count('<h1>')==1;assert 'id="college-details"' in text; ids=re.findall(r'\bid="([^"]+)"',text);assert len(ids)==len(set(ids));assert text.count('aria-current="page"')==1
print('PASS: sourced detail enrichment, 101 generated profiles, route digests and headings')

