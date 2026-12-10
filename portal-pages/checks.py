"""Preserve all business content, embedded data, scripts and form contracts on five service pages."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin
import unittest,re,json
ROOT=Path(__file__).resolve().parent.parent
PAGES=json.loads((ROOT/'portal-pages/pages.json').read_text())
class DOM(HTMLParser):
 def __init__(self,text):
  super().__init__(convert_charrefs=True);self.configs=[];self.ids=[];self.links=[];self.images=[];self.fields=[];self.forms=[];self.sections=[];self.text=[];self.ignore=0;self.feed(text)
 def handle_starttag(self,t,attrs):
  d=dict(attrs)
  if 'data-cfg' in d:self.configs.append(d)
  if d.get('id'):self.ids.append(d['id'])
  if t in ('script','style'):self.ignore+=1
  if t=='a' and 'href' in d:self.links.append(d['href'])
  if t=='img':self.images.append((d.get('src'),d.get('alt')))
  if t in ('input','select','textarea'):self.fields.append((t,tuple(sorted(d.items()))))
  if t=='form':self.forms.append(d)
  if t=='section':self.sections.append(d)
 def handle_endtag(self,t):
  if t in ('script','style'):self.ignore-=1
 def handle_data(self,d):
  if not self.ignore and d.strip():self.text.append(d.strip())
def normalized(u,route):return urljoin('https://unithink.in'+route,u)
def scripts(s):return [(attrs,body) for attrs,body in re.findall(r'<script\b([^>]*)>(.*?)</script>',s,re.S) if not re.search(r'\bsrc=',attrs)]
class Pages(unittest.TestCase):pass
def make(key,route,kind):
 def test(self):
  a=(ROOT/'references/portals'/f'{key}.html').read_text(encoding='utf-8');b=(ROOT/'portal-pages'/f'{key}.html').read_text(encoding='utf-8');old,new=DOM(a),DOM(b)
  if kind=='auth_config':self.assertTrue(old.configs==new.configs,'Authentication configuration differs from public capture')
  elif kind=='content':self.assertEqual(old.text,new.text)
  elif kind=='scripts_and_datasets':self.assertEqual(scripts(a),scripts(b))
  elif kind=='fields':self.assertEqual(old.fields,new.fields)
  elif kind=='forms':
   self.assertEqual(len(old.forms),len(new.forms))
   for x,y in zip(old.forms,new.forms):
    for k in x:self.assertEqual(normalized(x[k],route) if k=='action' else x[k],normalized(y[k],route) if k=='action' else y[k])
  elif kind=='links':self.assertEqual([normalized(x,route) for x in old.links],[normalized(x,route) for x in new.links])
  elif kind=='photos':self.assertEqual([(normalized(u,route) if u else None,alt) for u,alt in old.images],[(normalized(u,route) if u else None,alt) for u,alt in new.images])
  elif kind=='sections':self.assertEqual(old.sections,new.sections)
  elif kind=='ids':
   self.assertEqual(old.ids,new.ids);self.assertEqual(len(new.ids),len(set(new.ids)))
  elif kind=='modules':
   src=lambda s:[normalized(x,route) for x in re.findall(r'<script[^>]*src=[\"\x27]([^\"\x27]+)',s)]
   self.assertEqual(src(a),[x for x in src(b) if x not in ['https://unithink.in/service-pages/services.js','https://unithink.in/portal-pages/ui-state.js','https://unithink.in/portal-pages/portals.js']])
 return test
for key,route in PAGES.items():
 for kind in ['auth_config','content','scripts_and_datasets','fields','forms','links','photos','sections','ids','modules']:setattr(Pages,'test_'+key.replace('-','_')+'_'+kind,make(key,route,kind))
if __name__=='__main__':unittest.main(verbosity=1)
