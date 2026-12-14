from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'visual-updates'))
from compositions import Nodes
manifest=json.loads((ROOT/'qa/college-ai-build.json').read_text(encoding='utf8'))
assert len(manifest['routes'])==11
assert manifest['sourceCounts']=={'india-map':1458,'abroad-map':645,'spreadsheet':1845}
catalog=json.loads((ROOT/'dist/college-ai/catalog.json').read_text(encoding='utf8'))['records']
assert len(set(r['id'] for r in catalog))==3948
assert all(set(r)=={'id','name','countryCode','country','region','city','source','sourceLabel','href'} for r in catalog)
assert any(r['countryCode']=='india' for r in catalog) and any(r['countryCode']!='india' for r in catalog)
for route in manifest['routes']:
 text=(ROOT/'dist'/route.lstrip('/')/'index.html').read_text(encoding='utf8');nodes=Nodes(text)
 assert len([n for n in nodes.nodes if n['tag']=='h1'])==1,route
 ids=[n['attrs']['id'] for n in nodes.nodes if 'id' in n['attrs']];assert len(ids)==len(set(ids)),route
 assert 'College AI workspace.' in text and 'automated application submissions are not connected.' in text
 for target in manifest['routes']:assert f'href="{target}"' in text,(route,target)
 assert len([n for n in nodes.nodes if n['attrs'].get('aria-current')=='page'])==1,route
 for n in nodes.nodes:
  if n['tag']=='a':
   href=n['attrs'].get('href','')
   if href.startswith('/') and not href.startswith('//'):
    path=href.split('#')[0].split('?')[0];assert (ROOT/'dist'/path.lstrip('/')/'index.html').exists() or (ROOT/'dist'/path.lstrip('/')).is_file(),(route,href)
 if route.endswith('/resume'):
  for marker in ['rm-file','rm-text','rm-form','rm-find','rm-results','student-profile','sp-file','sp-form','sp-status']:assert marker in ids
print('College AI checks passed: 11 routes, unique IDs, active navigation, real link targets and 3,948 provenance-labelled source records.')
