"""Move intact source nodes into distinct page compositions; never serialize scripts."""
from html.parser import HTMLParser
import re

VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
class Nodes(HTMLParser):
 def __init__(self,text):
  super().__init__(convert_charrefs=False);self.text=text;self.lines=[0]+[m.end() for m in re.finditer('\n',text)];self.nodes=[];self.stack=[];self.feed(text)
 def pos(self):
  line,col=self.getpos();return self.lines[line-1]+col
 def handle_starttag(self,tag,attrs):
  start=self.pos();node={'tag':tag,'attrs':dict(attrs),'start':start,'open_end':start+len(self.get_starttag_text()),'close':None,'end':None,'parent':self.stack[-1] if self.stack else None};self.nodes.append(node)
  if tag in VOID:node['close']=node['end']=node['open_end']
  else:self.stack.append(node)
 def handle_startendtag(self,tag,attrs):
  self.handle_starttag(tag,attrs)
  if tag not in VOID:
   node=self.stack.pop();node['close']=node['end']=node['open_end']
 def handle_endtag(self,tag):
  for i in range(len(self.stack)-1,-1,-1):
   if self.stack[i]['tag']==tag:
    node=self.stack[i];node['close']=self.pos();node['end']=self.text.index('>',self.pos())+1;del self.stack[i:];break
 def find(self,cls=None,id=None):
  node=next(n for n in self.nodes if (cls is None or cls in n['attrs'].get('class','').split()) and (id is None or id==n['attrs'].get('id')))
  assert node['end'] is not None,(cls,id)
  return node
 def raw(self,node):return self.text[node['start']:node['end']]

def edits(text,items):
 for start,end,value in sorted(items,key=lambda x:x[0],reverse=True):text=text[:start]+value+text[end:]
 return text

def apply(text,route):
 if route not in ['/','/study-abroad']:return text
 name='home' if route=='/' else 'abroad'
 if 'data-premium-composition="'+name+'"' in text:return text
 before=re.findall(r'<script\b[^>]*>.*?</script>',text,re.S)
 if name=='home':
  nodes=Nodes(text);proof=nodes.find(cls='hc-proof');hero=nodes.find(cls='hero-cine')
  text=edits(text,[(proof['start'],proof['end'],''),(hero['close'],hero['close'],'<div class="home-stat-ribbon" aria-label="Unithink experience">'+nodes.raw(proof)+'</div>')])
  nodes=Nodes(text);founder=nodes.find(cls='f-strip');visual=nodes.find(cls='hc-visual')
  text=edits(text,[(founder['start'],founder['end'],''),(visual['close'],visual['close'],'<div class="home-founder-note">'+nodes.raw(founder)+'</div>')])
  nodes=Nodes(text);hero=nodes.find(cls='hero-cine')
  index='<nav class="home-section-index" aria-label="Explore Unithink"><a href="#paths"><span>01</span> Find your direction</a><a href="#free-tools"><span>02</span> Try the free tools</a><a href="#what-you-get"><span>03</span> See the process</a><a href="#book"><span>04</span> Talk to a counsellor</a></nav>'
  text=edits(text,[(hero['end'],hero['end'],index)])
 else:
  nodes=Nodes(text);mapnode=nodes.find(cls='split-map');hero=nodes.find(cls='split-hero')
  visual='<div class="abroad-photo-atlas" aria-label="Explore study destinations"><a class="atlas-main" href="/study-abroad/germany"><img src="/photos/germany-sm.webp" width="720" height="480" alt="Institute for Advanced Study at the Technical University of Munich, Germany" fetchpriority="high"><span>Germany <i aria-hidden="true">&#8599;</i></span></a><a href="/study-abroad/uk"><img src="/photos/uk-sm.webp" width="720" height="480" alt="Old College, University of Edinburgh"><span>United Kingdom <i aria-hidden="true">&#8599;</i></span></a><a href="/study-abroad/australia"><img src="/photos/australia-sm.webp" width="720" height="480" alt="Sydney Opera House and Harbour Bridge at dusk"><span>Australia <i aria-hidden="true">&#8599;</i></span></a></div>'
  explorer='<section class="abroad-universities section" id="university-explorer"><div class="wrap"><div class="atlas-section-heading"><div><span class="eyebrow">UNIVERSITY EXPLORER</span><h2>See where your next chapter could begin.</h2></div><p>Explore countries, regions and cities using the university map.</p></div>'+nodes.raw(mapnode)+'</div></section>'
  index='<nav class="abroad-section-index" aria-label="Plan your study abroad journey"><a href="#guide"><span>01</span> Explore your subject</a><a href="#find"><span>02</span> Find your country</a><a href="#university-explorer"><span>03</span> Discover universities</a><a href="#explore"><span>04</span> Destination guides</a></nav>'
  # The map and its JSON/module scripts stay before the guide, preserving script order.
  text=edits(text,[(mapnode['start'],mapnode['end'],visual),(hero['end'],hero['end'],index+explorer)])
  nodes=Nodes(text);explore=nodes.find(id='explore')
  heading='<div class="atlas-section-heading"><div><span class="eyebrow">DESTINATION GUIDES</span><h2>A closer look at where you could study.</h2></div><p>Explore the existing country guides, costs and intake information.</p></div>'
  text=edits(text,[(explore['open_end'],explore['open_end'],heading)])
 text=re.sub(r'<body\b','<body data-premium-composition="'+name+'"',text,count=1)
 assert before==re.findall(r'<script\b[^>]*>.*?</script>',text,re.S),'Composition changed script bytes/order'
 return text
