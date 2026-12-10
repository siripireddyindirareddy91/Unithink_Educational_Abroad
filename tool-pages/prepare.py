"""Apply additive presentation hooks to captured public service pages. Scripts/data are untouched."""
from pathlib import Path
import re,json
ROOT=Path(__file__).resolve().parent.parent
PAGES=json.loads((ROOT/'tool-pages/pages.json').read_text())
def transform(key,route):
 text=(ROOT/'references/tools'/f'{key}.html').read_text(encoding='utf-8')
 def body(m):
  tag=m.group()
  if re.search(r'\bclass=',tag):tag=re.sub(r'(class=[\"\x27])([^\"\x27]*)',lambda x:x[1]+x[2]+' phase4 service-page phase5 tool-page',tag,count=1)
  else:tag=tag[:-1]+' class="phase4 service-page phase5 tool-page">'
  return tag[:-1]+f' data-service-page="{key}" data-tool-page="{key}">'
 text=re.sub(r'<body\b[^>]*>',body,text,count=1)
 # Only rewrite actual tags; never rewrite JS templates, data JSON, formulas or text.
 chunks=re.split(r'(<script\b[^>]*>.*?</script>)',text,flags=re.S)
 def attrs(segment):
  def replace(m):
   name,quote,value=m.groups()
   # Assets and native POST actions retain their original production destinations.
   return name+'='+quote+(value if name=='src' and value.startswith('/_astro/') and value.endswith('.js') else 'https://unithink.in'+value)+quote
  return re.sub(r'\b(href|src|action)=([\"\x27])(/[^\"\x27]*)\2',replace,segment)
 for i,chunk in enumerate(chunks):
  if chunk.startswith('<script'):
   end=chunk.index('>');chunks[i]=attrs(chunk[:end+1])+chunk[end+1:]
  else:chunks[i]=attrs(chunk)
 text=''.join(chunks)
 text=text.replace('</head>','<link rel="stylesheet" href="/design-system/components.css"><link rel="stylesheet" href="/service-pages/services.css"><script src="/service-pages/services.js" defer></script><link rel="stylesheet" href="/tool-pages/tools.css"><script src="/tool-pages/tools.js" defer></script></head>')
 if key=='career-profile': text=text.replace('</head>','<script src="/tool-pages/profile-safety.js"></script></head>')
 text=text.replace('<footer class="site-footer">','<footer class="site-footer ui-footer">').replace('class="wrap foot"','class="wrap foot ui-footer-grid"')
 # Keep local same-page fragments while production page links retain their destination.
 text=text.replace('https://unithink.in'+route+'#','#')
 (ROOT/'tool-pages'/f'{key}.html').write_text(text,encoding='utf-8')
for key,route in PAGES.items():transform(key,route)
print('Prepared nine tools and assessment pages; original scoring, data and scripts retained')
