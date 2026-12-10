"""Read-only final artifact inventory. Never reads environment values or user storage."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,unquote
import json,collections,re
ROOT=Path(__file__).resolve().parent.parent
ROUTES=json.loads((ROOT/'responsive/routes.json').read_text())
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.links=[];self.resources=[];self.images=[];self.ids=set();self.forms=[];self.feed(text)
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if d.get('id'):self.ids.add(d['id'])
  if tag=='a' and d.get('href'):self.links.append(d['href'])
  if tag=='form':self.forms.append(d)
  if tag=='img' and d.get('src'):self.images.append(d['src'])
  if tag=='source' and d.get('srcset'):
   self.images.extend(x.strip().split(' ')[0] for x in d['srcset'].split(','))
  if tag=='script' and d.get('src'):self.resources.append(d['src'])
  if tag=='link' and d.get('rel')=='stylesheet':self.resources.append(d['href'])
pages={route:Page((ROOT/'dist'/route.lstrip('/')/'index.html').read_text(encoding='utf-8')) for route in ROUTES}
links=collections.defaultdict(set);resources=collections.defaultdict(set);images=collections.defaultdict(set);fragments=[];missing=[];forms=[];local_resources={}
for route,page in pages.items():
 base='https://unithink.in'+route
 for href in page.links:
  url=urljoin(base,href);parsed=urlsplit(url);links[url].add(route)
  path=parsed.path.rstrip('/') or '/'
  if parsed.netloc in ['unithink.in','www.unithink.in'] and path in pages and parsed.fragment and unquote(parsed.fragment) not in pages[path].ids:fragments.append({'page':route,'destination':url})
 for src in page.resources:
  url=urljoin(base,src);resources[url].add(route)
  if not urlsplit(src).netloc and not urlsplit(src).scheme:
   target=ROOT/'dist'/urlsplit(url).path.lstrip('/')
   local_resources[url]=urlsplit(url).path
   if not target.is_file():missing.append({'page':route,'resource':src})
 for src in page.images:
  url=urljoin(base,src)
  if not url.startswith('data:'):images[url].add(route)
 for form in page.forms:forms.append({'page':route,'method':form.get('method','GET'),'action':urljoin(base,form.get('action','')),'class':form.get('class','')})
unbuilt=sorted({urlsplit(u).path for u in links if urlsplit(u).netloc in ['unithink.in','www.unithink.in'] and (urlsplit(u).path.rstrip('/') or '/') not in pages})
out={'routes':len(pages),'uniqueLinks':len(links),'resources':{u:sorted(v) for u,v in resources.items()},'localResourceURLs':local_resources,'images':{u:sorted(v) for u,v in images.items()},'links':{u:sorted(v) for u,v in links.items()},'missingLocalResources':missing,'staticFragmentCandidates':fragments,'uncapturedProductionPaths':unbuilt,'forms':forms}
(ROOT/'qa/artifact-inventory.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'routes':len(pages),'uniqueLinks':len(links),'uniqueImages':len(images),'uniqueResources':len(resources),'missingLocalResources':len(missing),'fragmentCandidates':len(fragments),'uncapturedProductionPaths':len(unbuilt),'forms':len(forms)}))
print('Fragment samples:',json.dumps(fragments[:8]));print('Uncaptured paths:',json.dumps(unbuilt[:18]))
