"""Static accessibility/SEO/performance inventory for all captured routes."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit
import json,collections
ROOT=Path(__file__).resolve().parent.parent
ROUTES=json.loads((ROOT/'responsive/routes.json').read_text())
class Audit(HTMLParser):
 def __init__(self,text):
  super().__init__();self.stack=[];self.images=[];self.fields=[];self.labels=set();self.headings=[];self.ids=[];self.title=False;self.description=False;self.canonical=False;self.feed(text)
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='label' and d.get('for'):self.labels.add(d['for'])
  if tag in ['h1','h2','h3','h4','h5','h6']:self.headings.append(int(tag[1]))
  if d.get('id'):self.ids.append(d['id'])
  if tag=='title':self.title=True
  if tag=='meta' and d.get('name')=='description':self.description=bool(d.get('content'))
  if tag=='link' and d.get('rel')=='canonical':self.canonical=d.get('href')
  if tag=='img':self.images.append(d)
  if tag in ['input','select','textarea'] and d.get('type') not in ['hidden','submit'] and d.get('name')!='bot-field':self.fields.append((d,'label' in self.stack))
  if tag not in ['area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr']:self.stack.append(tag)
 def handle_endtag(self,tag):
  if tag in self.stack:
   self.stack=self.stack[:len(self.stack)-1-self.stack[::-1].index(tag)]
results=[]
for route,record in ROUTES.items():
 text=(ROOT/'dist'/route.lstrip('/')/'index.html').read_text(encoding='utf-8');a=Audit(text)
 results.append({'route':route,'group':record['group'],'title':a.title,'description':a.description,'canonical':a.canonical,'h1':a.headings.count(1),'headingSkips':sum(y>x+1 for x,y in zip(a.headings,a.headings[1:])),'duplicateIds':len(a.ids)-len(set(a.ids)),'missingAlt':sum('alt' not in x for x in a.images),'images':len(a.images),'lazyImages':sum(x.get('loading')=='lazy' for x in a.images),'asyncDecoded':sum(x.get('decoding')=='async' for x in a.images),'dimensioned':sum('width'in x and 'height'in x for x in a.images),'unlabelledControls':sum(not(wrapped or d.get('aria-label') or d.get('aria-labelledby') or d.get('id') in a.labels) for d,wrapped in a.fields)})
(ROOT/'responsive/final-static-audit.json').write_text(json.dumps(results,indent=2))
summary={k:sum(x[k] for x in results) for k in ['images','lazyImages','asyncDecoded','dimensioned','missingAlt','unlabelledControls','headingSkips','duplicateIds']}
issues=[x for x in results if not x['title'] or not x['description'] or not x['canonical'] or x['h1']!=1 or x['missingAlt'] or x['unlabelledControls'] or x['headingSkips'] or x['duplicateIds']]
print('Static routes:',len(results),'Totals:',json.dumps(summary));print('Issue routes:',len(issues));print(json.dumps(issues[:12],indent=2))
