"""Apply additive presentation hooks to captured public service pages. Scripts/data are untouched."""
from pathlib import Path
import re,json
ROOT=Path(__file__).resolve().parent.parent
import sys
sys.path.insert(0,str(ROOT))
from build_io import write_generated
PAGES=json.loads((ROOT/'content-pages/pages.json').read_text())
def transform(key,route):
 text=(ROOT/'references/content'/f'{key}.html').read_text(encoding='utf-8')
 def body(m):
  tag=m.group()
  if re.search(r'\bclass=',tag):tag=re.sub(r'(class=[\"\x27])([^\"\x27]*)',lambda x:x[1]+x[2]+' phase4 service-page phase6 content-page',tag,count=1)
  else:tag=tag[:-1]+' class="phase4 service-page phase6 content-page">'
  return tag[:-1]+f' data-service-page="{key}" data-content-page="{key}" data-content-kind="'+('article' if '--' in key else 'index')+'">'
 text=re.sub(r'<body\b[^>]*>',body,text,count=1)
 # Only rewrite actual tags; never rewrite JS templates, data JSON, formulas or text.
 chunks=re.split(r'(<script\b[^>]*>.*?</script>)',text,flags=re.S)
 def attrs(segment):
  def replace(m):
   name,quote,value=m.groups()
   if name=='href' and value.split('#')[0].split('?')[0].rstrip('/') in set(PAGES.values())|{''}: return name+'='+quote+value+quote
   # Assets and native POST actions retain their original production destinations.
   return name+'='+quote+(value if name=='src' and value.startswith('/_astro/') and value.endswith('.js') else 'https://unithink.in'+value)+quote
  return re.sub(r'\b(href|src|action)=([\"\x27])(/[^\"\x27]*)\2',replace,segment)
 for i,chunk in enumerate(chunks):
  if chunk.startswith('<script'):
   end=chunk.index('>');chunks[i]=attrs(chunk[:end+1])+chunk[end+1:]
  else:chunks[i]=attrs(chunk)
 text=''.join(chunks)
 text=text.replace('</head>','<link rel="stylesheet" href="/design-system/components.css"><link rel="stylesheet" href="/service-pages/services.css"><script src="/service-pages/services.js" defer></script><link rel="stylesheet" href="/content-pages/content.css"><script src="/content-pages/filter.js" defer></script><script src="/content-pages/content.js" defer></script></head>')
 text=text.replace('<footer class="site-footer">','<footer class="site-footer ui-footer">').replace('class="wrap foot"','class="wrap foot ui-footer-grid"')
 # Keep local same-page fragments while production page links retain their destination.
 text=text.replace('https://unithink.in'+route+'#','#')
 write_generated(ROOT/'content-pages'/f'{key}.html',text)
for key,route in PAGES.items():transform(key,route)
print('Prepared content pages and linked articles without changing published content')
