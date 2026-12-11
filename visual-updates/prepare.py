"""Package approved public media and additive presentation after preservation checks."""
from pathlib import Path
import hashlib,json,re,shutil,sys
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT))
from build_io import write_generated
from compositions import apply as apply_composition
from folios import apply as apply_folio
from navigation import apply as apply_navigation
OUT=ROOT/'dist'
assets=json.loads((ROOT/'public-assets/manifest.json').read_text())
for item in assets:
 source=ROOT/'public-assets'/item['path'].lstrip('/')
 if hashlib.sha256(source.read_bytes()).hexdigest()!=item['sha256']:raise RuntimeError('Asset digest mismatch: '+item['path'])
 target=OUT/item['path'].lstrip('/');target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target)
css=(ROOT/'visual-updates/visuals.css').read_bytes()
version=hashlib.sha256(css).hexdigest()[:12]
(OUT/'visual-updates').mkdir(exist_ok=True)
shutil.copy2(ROOT/'visual-updates/visuals.css',OUT/'visual-updates/visuals.css')
premium=(ROOT/'visual-updates/premium.css').read_bytes()
premium_version=hashlib.sha256(premium).hexdigest()[:12]
shutil.copy2(ROOT/'visual-updates/premium.css',OUT/'visual-updates/premium.css')
composition_version=hashlib.sha256((ROOT/'visual-updates/compositions.css').read_bytes()).hexdigest()[:12]
shutil.copy2(ROOT/'visual-updates/compositions.css',OUT/'visual-updates/compositions.css')
folio_version=hashlib.sha256((ROOT/'visual-updates/folios.css').read_bytes()).hexdigest()[:12]
shutil.copy2(ROOT/'visual-updates/folios.css',OUT/'visual-updates/folios.css')
folio_layouts={row['route']:row['layout'] for row in json.loads((ROOT/'stitch-layouts/route-screen-map.json').read_text())}
folio_manifest=[]
previous_folios={row['route']:row for row in json.loads((ROOT/'qa/page-folios.json').read_text()).get('routes',[])} if (ROOT/'qa/page-folios.json').exists() else {}
routes=json.loads((ROOT/'responsive/routes.json').read_text())
asset_paths={item['path'] for item in assets}
localized=0
script_checks=0
for route in routes:
 target=OUT/route.lstrip('/')/'index.html';text=target.read_text(encoding='utf8');original=text
 localized+=sum(path in asset_paths for path in re.findall(r'src="(/(?:photos/[^"]+-sm\.webp|flags/[^"]+\.svg|brand/world-dots\.svg))"',text))
 original_scripts=re.findall(r'<script\b[^>]*>.*?</script>',text,re.S)
 # Do not touch inline JavaScript, calculations, embedded data or auth bindings.
 chunks=re.split(r'(<script\b[^>]*>.*?</script>)',text,flags=re.S)
 for n,chunk in enumerate(chunks):
  if chunk.startswith('<script'):continue
  paths=re.findall(r'src="https://unithink.in([^\"]+)"',chunk)
  localized+=sum(path in asset_paths for path in paths)
  chunk=re.sub(r'src="https://unithink.in([^\"]+)"',lambda m:'src="'+m[1]+'"' if m[1] in asset_paths else m[0],chunk)
  chunks[n]=chunk
 text=apply_composition(''.join(chunks),route)
 text,folio_report=apply_folio(text,route,folio_layouts[route]);folio_manifest.append(folio_report)
 if folio_report.get('idempotent') and route in previous_folios:folio_manifest[-1]=previous_folios[route]
 text=apply_navigation(text,route)
 text=re.sub(r'<link rel="stylesheet" href="/visual-updates/folios.css[^\"]*">','',text)
 text=text.replace('</head>','<link rel="stylesheet" href="/visual-updates/folios.css?v='+folio_version+'"></head>',1)
 if route in ['/','/study-abroad']:
  text=re.sub(r'<link rel="stylesheet" href="/visual-updates/compositions.css[^\"]*">','',text)
  text=text.replace('</head>','<link rel="stylesheet" href="/visual-updates/compositions.css?v='+composition_version+'"></head>',1)
 if route in ['/','/study-in-india','/study-abroad','/study-abroad/plan']:
  text=re.sub(r'<link rel="stylesheet" href="/visual-updates/visuals.css[^\"]*">','',text)
  text=text.replace('</head>','<link rel="stylesheet" href="/visual-updates/visuals.css?v='+version+'"></head>')
 text=re.sub(r'<link rel="stylesheet" href="/visual-updates/premium.css[^\"]*">','',text)
 text=text.replace('</head>','<link rel="stylesheet" href="/visual-updates/premium.css?v='+premium_version+'"></head>',1)
 if route=='/study-in-india':
  # Shortcuts use existing anchors. The map's original events/data remain untouched.
  nav='<nav class="india-path-nav" aria-label="Plan your India admission"><a href="#ex-india"><span>01</span><b>Explore colleges<small>Browse by state and city</small></b><i aria-hidden="true">&rarr;</i></a><a href="#streams"><span>02</span><b>Choose your stream<small>Discover your study options</small></b><i aria-hidden="true">&rarr;</i></a><a href="/#book"><span>03</span><b>Plan with a counsellor<small>A clear next step, together</small></b><i aria-hidden="true">&rarr;</i></a></nav>'
  if 'class="india-path-nav"' in text:
   text=re.sub(r'<nav class="india-path-nav"[^>]*>.*?</nav>',lambda _:nav,text,count=1,flags=re.S)
  else:
   text=re.sub(r'(<div\b[^>]*class="split-map"[^>]*>)',lambda m:nav+m[0],text,count=1)

 if original_scripts!=re.findall(r'<script\b[^>]*>.*?</script>',text,re.S):raise RuntimeError('Unexpected script mutation: '+route)
 script_checks+=1
 if text!=original:write_generated(target,text)
(ROOT/'qa/page-folios.json').write_text(json.dumps({'routes':folio_manifest,'stylesheetVersion':folio_version},indent=2)+'\n')
(ROOT/'qa/visual-assets.json').write_text(json.dumps({'packaged':len(assets),'localizedImageReferences':localized,'stylesheetVersion':version,'routesWithIdenticalScripts':script_checks,'premiumStylesheetVersion':premium_version,'routesThemed':len(routes),'compositionStylesheetVersion':composition_version,'folioStylesheetVersion':folio_version},indent=2)+'\n')
print('Packaged',len(assets),'verified destination assets; improved homepage, India and abroad presentation.')
