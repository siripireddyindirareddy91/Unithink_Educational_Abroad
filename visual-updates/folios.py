"""Purpose-specific compositions, using intact nodes and existing page headings."""
from compositions import Nodes,edits
import re,html,hashlib

TOOLS={'college','admit','cost','emi'}
PUBLIC={'career','research','pricing','parents','guides','journal','team','stories','gallery','reading','news','partner-info','destination','university','directory','india-detail','tools','assessment-entry','policy','service-detail'}
def classes(node):return node['attrs'].get('class','').split()
def visible(node):
 while node:
  a=node['attrs']
  if 'hidden' in a or a.get('aria-hidden')=='true':return False
  node=node['parent']
 return True
def words(raw):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]*>','',raw))).strip()
def kind(route,layout):
 if route=='/study-abroad/plan':return 'planning'
 if layout=='india-detail':
  return 'india-'+next((x for x in ['cities','states','exams','colleges','universities'] if '/'+x+'/' in route),'directory')
 if layout=='destination':return 'destination' if len(route.strip('/').split('/'))==2 else 'destination-guide'
 if layout=='directory':
  return {'/shortlist':'shortlist','/compare':'comparison','/credits':'credits','/universities':'university-directory','/team/dr-sheelan-misra':'biography'}.get(route,'programme')
 return layout

def wrap_class(text,cls,wrapper):
 p=Nodes(text)
 try:n=p.find(cls=cls)
 except StopIteration:return text
 return edits(text,[(n['start'],n['start'],'<div class="'+wrapper+'">'),(n['end'],n['end'],'</div>')])

def pair_cover(text,cls):
 p=Nodes(text)
 try:hero=p.find(cls='hero');other=p.find(cls=cls)
 except StopIteration:return text
 if other['start']<hero['end']:return text
 return edits(text,[(hero['start'],hero['start'],'<div class="folio-identity-cover">'),(other['end'],other['end'],'</div>')])

def outline(text,route):
 p=Nodes(text);main=p.find() if False else next(n for n in p.nodes if n['tag']=='main');items=[];changes=[]
 excluded={'grid','cards','plans','glist','jlist','people','results','m-out','vg-out','pt-grid','sharekit'}
 for n in p.nodes:
  if n['tag']!='h2' or not(main['start']<n['start']<main['end']) or not visible(n):continue
  parent=n['parent'];blocked=False
  while parent and parent is not main:
   if excluded.intersection(classes(parent)):blocked=True;break
   parent=parent['parent']
  label=words(p.raw(n))
  if blocked or len(label)<3 or len(items)>=14:continue
  target=n['attrs'].get('id')
  if not target:
   target='folio-'+hashlib.sha256(route.encode()).hexdigest()[:8]+'-'+str(len(items)+1)
   changes.append((n['open_end']-1,n['open_end']-1,' id="'+target+'"'))
  items.append((target,label))
 return edits(text,changes),items

def rail(items,label='On this page'):
 if not items:return ''
 links=''.join('<a href="#'+html.escape(id,quote=True)+'"><span aria-hidden="true">'+str(i+1).zfill(2)+'</span>'+html.escape(name)+'</a>' for i,(id,name) in enumerate(items))
 return '<aside class="folio-rail"><details open><summary>'+label+'</summary><nav aria-label="'+label+'">'+links+'</nav></details></aside>'

def public_shell(text,items,layout):
 p=Nodes(text);main=next(n for n in p.nodes if n['tag']=='main')
 children=[n for n in p.nodes if n['parent'] is main and n['tag'] not in ['script','style']]
 if not children:return text
 # The introductory source block remains full-width; the body becomes a content dossier.
 first=next((n for n in children if 'hero' in classes(n) or 'folio-identity-cover' in classes(n) or any(c.endswith('-hero') for c in classes(n)) or 'stitch-career-top' in classes(n)),children[0])
 start=first['end']
 if len(children)==1:
  # Single-section collections retain their original root and receive a structural frame.
  text=edits(text,[(first['start'],first['start'],'<div class="folio-single-stage">'),(first['end'],first['end'],'</div>')]);return text
 use=items if layout not in ['gallery','stories','team','pricing','journal','tools','assessment-entry','partner-info'] else []
 return edits(text,[(start,start,'<div class="folio-shell '+('has-outline' if use else 'without-outline')+'">'+rail(use,'In this '+('guide' if layout in ['reading','news','policy'] else 'section'))+'<div class="folio-content">'),(main['close'],main['close'],'</div></div>')])

def dashboard(text,layout):
 p=Nodes(text);dash=next((n for n in p.nodes if 'data-dash' in n['attrs']),None)
 if not dash:return text
 nodes=[n for n in p.nodes if n['parent'] is dash and n['tag'] not in ['script','style']];changes=[];items=[]
 hints=[('data-todos','Next steps'),('data-sessions','Sessions'),('data-cases','Applications'),('data-payments','Payments'),('data-stage-name','Counselling progress'),('data-rs','Student tracking'),('data-sharekit','Share kit')]
 for i,n in enumerate(nodes):
  raw=p.raw(n);title=''
  if 'advisor' in classes(n):title='Advisor'
  else:title=next((label for attr,label in hints if attr in raw),'')
  if not title:
   h=re.search(r'<h[23]\b[^>]*>.*?</h[23]>',raw,re.S);title=words(h[0]) if h else ('Referral overview' if 'pp-stats' in classes(n) else 'Refer a student' if n['attrs'].get('id')=='refer' else '')
  if not title:continue
  id=n['attrs'].get('id') or 'portal-section-'+str(i+1)
  if 'id' not in n['attrs']:changes.append((n['open_end']-1,n['open_end']-1,' id="'+id+'"'))
  items.append((id,title))
 changes.extend([(dash['open_end'],dash['open_end'],rail(items,'Your workspace')+'<div class="folio-portal-content">'),(dash['close'],dash['close'],'</div>')])
 tag=text[dash['start']:dash['open_end']]
 if 'class' in dash['attrs']:tag=re.sub(r'(class=["\x27])',r'\1folio-dashboard ',tag,count=1)
 else:tag=tag[:-1]+' class="folio-dashboard">'
 changes.append((dash['start'],dash['open_end'],tag))
 return edits(text,changes)

def apply(text,route,layout):
 name=kind(route,layout)
 if 'data-page-folio=' in text:return text,{'route':route,'family':layout,'composition':name,'idempotent':True}
 before=re.findall(r'<script\b[^>]*>.*?</script>',text,re.S);items=[];strategy=[]
 if route in ['/','/study-abroad','/study-in-india']:
  strategy=['existing dedicated '+name+' composition']
 elif layout in TOOLS:
  for cls,wrap in [('controls','folio-workbench-input'),('results' if layout in ['college','admit'] else 'result' if layout=='cost' else 'out','folio-workbench-output')]:text=wrap_class(text,cls,wrap)
  strategy=['input workspace','result workspace','preserved live calculations']
 elif layout=='assessment':
  text=wrap_class(text,'progress','folio-assessment-progress');text=wrap_class(text,'qs','folio-assessment-questions');strategy=['progress rail','question stage','original results gate']
 elif layout=='profile':
  p=Nodes(text);start=p.find(id='start');gate=p.find(id='gate');form=p.find(id='startForm')
  text=edits(text,[(start['open_end'],start['open_end'],'<div class="folio-profile-intro">'),(gate['start'],gate['start'],'</div><div class="folio-profile-access">'),(form['end'],form['end'],'</div>')]);strategy=['profile introduction','real account/access panel','unchanged question engine']
 elif layout=='evaluation':
  text=wrap_class(text,'stitch-evaluation-intro','folio-evaluation-cover');text=wrap_class(text,'pe-form','folio-evaluation-form');strategy=['application cover','submission folder']
 elif layout in ['happy','dream']:
  p=Nodes(text);main=next(n for n in p.nodes if n['tag']=='main');sections=[n for n in p.nodes if n['tag']=='section' and n['parent'] is main]
  if len(sections)>=2:text=edits(text,[(sections[0]['start'],sections[0]['start'],'<div class="folio-journey-stage">'),(sections[1]['end'],sections[1]['end'],'</div>')])
  strategy=['introduction/picker rail','interactive journey stage']
 elif layout in ['student','partner']:
  text=dashboard(text,layout);strategy=['navigation inside original authenticated gate','workspace card grid']
 elif layout=='documents':
  p=Nodes(text);docs=next((n for n in p.nodes if 'data-docs' in n['attrs']),None)
  if docs:text=edits(text,[(docs['start'],docs['start'],'<div class="folio-document-list">'),(docs['end'],docs['end'],'</div>')])
  strategy=['document centre','original private upload/download gates']
 elif layout=='login':
  text=wrap_class(text,'doors','folio-login-paths');strategy=['account path selection','native real-auth mount area']
 else:
  extra={'career':('cc-proof','folio-career-proof'),'research':('rmh-pillars','folio-research-board'),'team':('founder','folio-founder-profile'),'stories':('grid','folio-story-collection'),'gallery':('stage','folio-gallery-cover'),'guides':('glist','folio-guide-lead'),'journal':('jlist','folio-journal-edition'),'tools':('flow','folio-tool-directory'),'assessment-entry':('as-grid','folio-assessment-library'),'partner-info':('reward','folio-partner-model')}
  if layout in extra:
   target,wrapper=extra[layout];text=wrap_class(text,target,wrapper);strategy.append(wrapper)
  if layout=='destination' and name=='destination':text=pair_cover(text,'banner');strategy.append('destination photo cover')
  if layout=='university':text=pair_cover(text,'plain');strategy.append('university identity/cost cover')
  if layout=='india-detail':text=pair_cover(text,'tbars');strategy.append('location/entrance profile cover')
  text,items=outline(text,route)
  if layout=='pricing':
   # Preserve the original package navigation as a dedicated selection rail.
   p=Nodes(text)
   try:
    jump=p.find(cls='jump');main=next(n for n in p.nodes if n['tag']=='main')
    text=edits(text,[(jump['start'],jump['start'],'<div class="folio-pricing-stage">'),(jump['end'],jump['end'],'<div class="folio-pricing-packages">'),(main['close'],main['close'],'</div></div>')])
   except StopIteration:pass
   strategy.append('package selection rail and comparison cards')
  else:text=public_shell(text,items,layout)
  strategy.extend(['page-specific heading outline' if items else 'content stage',name+' composition'])
 text=re.sub(r'<body\b','<body data-page-folio="'+name+'"',text,count=1)
 assert before==re.findall(r'<script\b[^>]*>.*?</script>',text,re.S),'Folio changed script order/content: '+route
 return text,{'route':route,'family':layout,'composition':name,'outline':items,'strategy':strategy}
