"""Package approved public media and additive presentation after preservation checks."""
from pathlib import Path
import hashlib,json,re,shutil,sys
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT))
from build_io import write_generated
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
routes=json.loads((ROOT/'responsive/routes.json').read_text())
asset_paths={item['path'] for item in assets}
localized=0
script_checks=0
for route in routes:
 target=OUT/route.lstrip('/')/'index.html';text=target.read_text(encoding='utf8');original=text
 localized+=sum(path in asset_paths for path in re.findall(r'src="(/(?:photos/[^"]+-sm\.webp|flags/[^"]+\.svg|brand/world-dots\.svg))"',text))
 if route not in ['/','/study-in-india','/study-abroad','/study-abroad/plan'] and not re.search(r'src="https://unithink.in/(?:photos/[^"]+-sm\.webp|flags/[^"]+\.svg|brand/world-dots\.svg)"',text):
  script_checks+=1;continue
 original_scripts=re.findall(r'<script\b[^>]*>.*?</script>',text,re.S)
 # Do not touch inline JavaScript, calculations, embedded data or auth bindings.
 chunks=re.split(r'(<script\b[^>]*>.*?</script>)',text,flags=re.S)
 for n,chunk in enumerate(chunks):
  if chunk.startswith('<script'):continue
  for item in assets:
   path=item['path'];old='https://unithink.in'+path
   count=chunk.count('src="'+old+'"');localized+=count
   chunk=chunk.replace('src="'+old+'"','src="'+path+'"')
  chunks[n]=chunk
 text=''.join(chunks)
 if route in ['/','/study-in-india','/study-abroad','/study-abroad/plan']:
  text=re.sub(r'<link rel="stylesheet" href="/visual-updates/visuals.css[^\"]*">','',text)
  text=text.replace('</head>','<link rel="stylesheet" href="/visual-updates/visuals.css?v='+version+'"></head>')
 if route=='/study-in-india' and 'india-path-nav' not in text:
  # Shortcuts use existing anchors. The map's original events/data remain untouched.
  nav='<nav class="india-path-nav" aria-label="Plan your India admission"><a href="#ex-india"><span>01</span><b>Explore colleges</b></a><a href="#streams"><span>02</span><b>Choose your stream</b></a><a href="/#book"><span>03</span><b>Plan with a counsellor</b></a></nav>'
  text=re.sub(r'(<div\b[^>]*class="split-map"[^>]*>)',nav+r'\1',text,count=1)
 if original_scripts!=re.findall(r'<script\b[^>]*>.*?</script>',text,re.S):raise RuntimeError('Unexpected script mutation: '+route)
 script_checks+=1
 if text!=original:write_generated(target,text)
(ROOT/'qa/visual-assets.json').write_text(json.dumps({'packaged':len(assets),'localizedImageReferences':localized,'stylesheetVersion':version,'routesWithIdenticalScripts':script_checks},indent=2)+'\n')
print('Packaged',len(assets),'verified destination assets; improved homepage, India and abroad presentation.')
