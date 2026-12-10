"""Additive responsive build layer. Source content, scripts and auth data are unchanged."""
from pathlib import Path
from urllib.parse import urlsplit
import re,json,shutil,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"stitch-layouts"))
from layouts import apply as stitch_layout, manifest as stitch_manifest
ROOT=Path(__file__).resolve().parent.parent
ROUTES=json.loads((ROOT/'responsive/routes.json').read_text())
OUT=ROOT/'dist'
def transform(route,record):
 text=(ROOT/record['source']).read_text(encoding='utf-8')
 def body(m):
  tag=m[0]
  if re.search(r'\bclass=',tag):tag=re.sub(r'(class=["\x27])([^"\x27]*)',lambda x:x[1]+x[2]+' phase8',tag,count=1)
  else:tag=tag[:-1]+' class="phase8">'
  return tag[:-1]+' data-responsive-page="'+record['group']+'">'
 text=re.sub(r'<body\b[^>]*>',body,text,count=1)
 # Make the existing skip-link target programmatically focusable, outside Tab order.
 text=re.sub(r'<main\b[^>]*>',lambda m:m[0] if re.search(r'\btabindex=',m[0]) else m[0][:-1]+' tabindex="-1">',text,count=1)
 chunks=re.split(r'(<script\b[^>]*>.*?</script>)',text,flags=re.S)
 image_index=0
 def markup(segment):
  def url(m,internal=False):
   attr,quote,value=m.groups();parsed=urlsplit(value)
   if value.startswith('//'):return m[0]
   if parsed.netloc and parsed.netloc not in ['unithink.in','www.unithink.in']:return m[0]
   # These are new build assets, not files hosted on the original live site.
   if not parsed.netloc and value.startswith(('/design-system/','/service-pages/','/tool-pages/','/content-pages/','/portal-pages/','/responsive/','/stitch-layouts/')):return m[0]
   if internal and attr=='href' and (parsed.path.rstrip('/') or '/') in ROUTES:
    return attr+'='+quote+parsed.path+('?' + parsed.query if parsed.query else '')+('#'+parsed.fragment if parsed.fragment else '')+quote
   if not parsed.netloc and value.startswith('/'):
    if attr=='src' and value.startswith('/_astro/') and value.endswith('.js'):return m[0]
    return attr+'='+quote+'https://unithink.in'+value+quote
   return m[0]
  segment=re.sub(r'<[^>]+>',lambda tag:re.sub(r'\b(href|src|action)=(["\x27])([^"\x27]*)\2',lambda match:url(match,tag[0].startswith('<a ') and 'data-production-link=' not in tag[0]),tag[0]),segment)
  def image(m):
   nonlocal image_index
   image_index+=1;tag=m[0];attrs=''
   if not re.search(r'\bdecoding=',tag):attrs+=' decoding="async"'
   # Preserve original eager/high-priority assets; only defer later images.
   if image_index>3 and not re.search(r'\b(?:loading|fetchpriority)=',tag):attrs+=' loading="lazy"'
   return tag[:-1]+attrs+'>'
  return re.sub(r'<img\b[^>]*>',image,segment)
 for index,chunk in enumerate(chunks):
  if chunk.startswith('<script'):
   end=chunk.index('>');chunks[index]=markup(chunk[:end+1])+chunk[end+1:]
  else:chunks[index]=markup(chunk)
 text=''.join(chunks)
 extra=''
 if record['group']=='additional':extra='<link rel="stylesheet" href="/design-system/components.css"><link rel="stylesheet" href="/service-pages/services.css"><script src="/service-pages/services.js" defer></script>'
 text=text.replace('</head>',extra+'<link rel="stylesheet" href="/responsive/responsive.css"><script src="/responsive/responsive.js" defer></script></head>')
 text=stitch_layout(text,route)
 target=OUT/route.lstrip('/')/'index.html';target.parent.mkdir(parents=True,exist_ok=True);target.write_text(text,encoding='utf-8')
for route,record in ROUTES.items():transform(route,record)
stitch_manifest(ROUTES)
(OUT/'stitch-layouts').mkdir(exist_ok=True)
shutil.copy2(ROOT/'stitch-layouts/layouts.css',OUT/'stitch-layouts/layouts.css')
(OUT/'responsive').mkdir(exist_ok=True)
for name in ['responsive.css','responsive.js']:shutil.copy2(ROOT/'responsive'/name,OUT/'responsive'/name)
for module in (ROOT/'references/responsive/modules').glob('*.js'):
 target=OUT/'_astro'/module.name
 if target.exists() and target.read_bytes()!=module.read_bytes():raise RuntimeError('Conflicting original module filename: '+module.name)
 shutil.copy2(module,target)
for asset in (ROOT/'references/seo').iterdir():
 if asset.suffix in ['.xml','.txt']:shutil.copy2(asset,OUT/asset.name)
print('Responsive layer packaged:',len(ROUTES),'original routes',flush=True)
