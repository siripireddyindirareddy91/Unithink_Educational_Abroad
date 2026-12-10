"""Check every generated footer without making external requests."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json,re
ROOT=Path(__file__).resolve().parent.parent
class Footer(HTMLParser):
 def __init__(self,text):
  super().__init__();self.inside=False;self.found=False;self.links=[];self.languages=set();self.feed(text)
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='footer':self.inside=True;self.found=True
  if self.inside and tag=='a' and 'href' in d:self.links.append(d['href'])
  if self.inside and 'ks-item' in d.get('class','').split():self.languages.add(d.get('lang'))
 def handle_endtag(self,tag):
  if tag=='footer':self.inside=False
routes=json.loads((ROOT/'responsive/routes.json').read_text())
cache={};destinations=set()
for route in routes:
 text=(ROOT/'dist'/route.lstrip('/')/'index.html').read_text(encoding='utf8');page=Footer(text)
 assert page.found,route
 assert page.languages=={'hi','kn','ta','te','ml','mr','bn','gu','pa'},route
 assert len(page.links)>=24,(route,len(page.links))
 for href in page.links:
  parsed=urlsplit(href)
  if parsed.netloc or not href.startswith(('/', '#')):continue
  target=parsed.path.rstrip('/') or (route if href.startswith('#') else '/')
  file=ROOT/'dist'/target.lstrip('/')/'index.html'
  assert file.is_file(),(route,href)
  if parsed.fragment:
   if target not in cache:cache[target]=file.read_text(encoding='utf8')
   assert re.search(r'\bid=["\x27]'+re.escape(parsed.fragment)+r'["\x27]',cache[target]),(route,href)
  destinations.add(target)
result={'routesChecked':len(routes),'footerLinksPresent':True,'allInternalFooterDestinationsExist':True,'languageCount':9,'uniqueInternalDestinations':sorted(destinations)}
(ROOT/'qa/footer-verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
