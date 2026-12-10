"""One preservation contract per route; compares metadata, scripts, content and data."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin
import json,re,unittest,collections
ROOT=Path(__file__).resolve().parent.parent
ROUTES=json.loads((ROOT/'responsive/routes.json').read_text())
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__(convert_charrefs=True)
  self.text=[];self.links=[];self.images=[];self.fields=[];self.forms=[];self.ids=[];self.headings=[];self.metadata=[];self.config=[];self.ignored=0;self.feed(text)
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag in ['style','script']:self.ignored+=1
  if tag=='a' and 'href' in d:self.links.append(d['href'])
  if tag=='img':self.images.append(d)
  if tag in ['input','select','textarea']:self.fields.append((tag,d))
  if tag=='form':self.forms.append(d)
  if d.get('id'):self.ids.append(d['id'])
  if tag in ['h1','h2','h3','h4','h5','h6']:self.headings.append((tag,d))
  if tag=='meta' or (tag=='link' and d.get('rel') in ['canonical','alternate']):self.metadata.append((tag,d))
  if 'data-cfg' in d:self.config.append(d)
 def handle_endtag(self,tag):
  if tag in ['style','script']:self.ignored-=1
 def handle_data(self,data):
  if not self.ignored and data.strip():self.text.append(data.strip())
def scripts(text):return re.findall(r'<script\b([^>]*)>(.*?)</script>',text,re.S)
def normalized(value,route):return urljoin('https://unithink.in'+route,value)
class Contracts(unittest.TestCase):pass
def check(route,record):
 def test(self):
  before=(ROOT/record['source']).read_text(encoding='utf-8');after=(ROOT/'dist'/route.lstrip('/')/'index.html').read_text(encoding='utf-8');a,b=Page(before),Page(after)
  self.assertEqual(a.text,b.text,'Visible business content changed')
  self.assertEqual(a.metadata,b.metadata,'SEO metadata/canonical changed')
  self.assertEqual(re.findall(r'<title\b[^>]*>.*?</title>',before,re.S),re.findall(r'<title\b[^>]*>.*?</title>',after,re.S))
  self.assertEqual(a.config,b.config,'Auth configuration changed')
  self.assertEqual(a.ids,b.ids);self.assertEqual(a.headings,b.headings)
  self.assertEqual(a.fields,b.fields)
  self.assertEqual([{k:normalized(v,route) if k=='action' else v for k,v in d.items()} for d in a.forms],[{k:normalized(v,route) if k=='action' else v for k,v in d.items()} for d in b.forms])
  self.assertEqual([normalized(x,route) for x in a.links],[normalized(x,route) for x in b.links])
  image=lambda d:{k:normalized(v,route) if k=='src' else v for k,v in d.items() if k not in ['loading','decoding']}
  self.assertEqual([image(x) for x in a.images],[image(x) for x in b.images])
  for old,new in zip(a.images,b.images):
   if 'loading' in old:self.assertEqual(old['loading'],new.get('loading'))
   if 'decoding' in old:self.assertEqual(old['decoding'],new.get('decoding'))
  inline=lambda text:[(attrs,body) for attrs,body in scripts(text) if not re.search(r'\bsrc=',attrs)]
  self.assertEqual(inline(before),inline(after),'Original scripts or structured data changed')
  src=lambda text:[normalized(m,route) for m in re.findall(r'<script[^>]*src=["\x27]([^"\x27]+)',text)]
  oldsrc=src(before);newsrc=src(after)
  added=['https://unithink.in/responsive/responsive.js']
  if record['group']=='additional':added+=['https://unithink.in/service-pages/services.js']
  self.assertEqual(oldsrc,[x for x in newsrc if x not in added])
  # Normalized destinations alone cannot detect an accidental origin change.
  asset_prefixes=('/design-system/','/service-pages/','/tool-pages/','/content-pages/','/portal-pages/','/responsive/','/stitch-layouts/')
  for tag in re.findall(r'<(?:script|link)\b[^>]*>',after):
   for value in re.findall(r'(?:src|href)=["\x27]([^"\x27]+)',tag):
    for prefix in asset_prefixes:self.assertFalse(value.startswith('https://unithink.in'+prefix),'New shared asset must load from the build origin: '+prefix)
 return test
for index,(route,record) in enumerate(ROUTES.items()):setattr(Contracts,'test_route_'+str(index),check(route,record))
class SharedAssets(unittest.TestCase):pass
def test_live_form_escape(self):
 text=(ROOT/'dist/index.html').read_text(encoding='utf-8')
 links=re.findall(r'<a\b([^>]*data-production-link[^>]*)>',text)
 self.assertTrue(links,'Missing live-form escape link')
 for attrs in links:self.assertRegex(attrs,r'href=["\x27]https://unithink\.in/#book["\x27]')
SharedAssets.test_live_form_escape_remains_on_production=test_live_form_escape
def asset_test(source,target):
 def test(self):self.assertEqual(source.read_bytes(),target.read_bytes())
 return test
for index,source in enumerate((ROOT/'references/seo').iterdir()):
 if source.suffix in ['.xml','.txt']:setattr(SharedAssets,'test_seo_asset_'+str(index),asset_test(source,ROOT/'dist'/source.name))
for index,source in enumerate((ROOT/'references/responsive/modules').glob('*.js')):setattr(SharedAssets,'test_original_module_'+str(index),asset_test(source,ROOT/'dist/_astro'/source.name))
def luminance(hex):
 values=[int(hex[x:x+2],16)/255 for x in [1,3,5]]
 values=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in values]
 return sum(a*b for a,b in zip(values,[.2126,.7152,.0722]))
def contrast_test(foreground,background):
 def test(self):
  colors=dict(re.findall(r'--(ui-[\w-]+):\s*(#[0-9a-fA-F]{6})', (ROOT/'design-system/tokens.css').read_text()))
  a,b=sorted([luminance(colors[foreground]),luminance(colors[background])]);self.assertGreaterEqual((b+.05)/(a+.05),4.5)
 return test
for index,(fg,bg) in enumerate([('ui-ink','ui-canvas'),('ui-muted','ui-canvas'),('ui-brand','ui-canvas'),('ui-secondary','ui-canvas'),('ui-brand','ui-surface'),('ui-ink','ui-surface'),('ui-success','ui-success-soft'),('ui-error','ui-error-soft')]):setattr(SharedAssets,'test_text_contrast_'+str(index),contrast_test(fg,bg))
if __name__=='__main__':unittest.main(verbosity=1)
