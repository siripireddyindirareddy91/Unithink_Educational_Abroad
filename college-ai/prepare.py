"""Additive College AI Engine UI. Original datasets and inline scripts stay intact."""
from pathlib import Path
import hashlib,html,json,re,shutil,sys
ROOT=Path(__file__).resolve().parent.parent; SRC=ROOT/'college-ai'; OUT=ROOT/'dist'
sys.path.insert(0,str(ROOT/'visual-updates'))
from compositions import Nodes,edits
BASE='/study-in-india/college-ai'
SECTIONS=[('', 'College AI Engine','Your college journey, in one workspace.','Review your profile, explore sourced colleges, prepare private drafts and track your next steps. Unsupported portals require manual completion.'),('resume','AI Resume Analyzer','Start with your experience.','Read your resume privately, review editable profile suggestions and save confirmed details to your signed-in account.'),('states','Top 5 Colleges by State','Explore India, state by state.','Discover up to five matching source-backed colleges across all states and union territories, with explicit NIRF category and year.'),('recommendations','AI Recommended Colleges','Build towards a considered shortlist.','Use your confirmed profile and preferences to evaluate sourced course matches. Scores explain fit; they are never admission probabilities.'),('explore','Explore All Colleges','A wider world of possibilities.','Search existing India and abroad directory sources. Records may overlap between sources; these are not a deduplicated global college database.'),('compare','Compare Colleges','See your options side by side.','Compare up to five database colleges or existing directory records using their available location and source information. Fees, courses and admission chances are not inferred.'),('shortlist','My Shortlisted Colleges','Keep your next possibilities close.','Uses the existing Unithink shortlist on this browser. This is device-local storage, not an account-synced shortlist.'),('applications/autofill','Auto-Fill Applications','Prepare before you apply.','Prepare editable, account-private drafts from your confirmed profile. No external forms are filled or submitted.'),('applications','My Applications','A clear view of your next steps.','Track ten active applications, continue saved drafts and review sourced deadlines. Manual updates remain separate from provider-confirmed receipts.'),('documents','Document Manager','Your documents, handled carefully.','Manage private application files and college-specific reuse consent. Existing portal documents remain separately available.'),('assistant','AI College Assistant','Guidance starts with the right question.','Ask grounded questions about your confirmed profile, sourced colleges and saved applications. No external AI service or saved chat history.')]
route=lambda key:BASE+('/'+key if key else '')
esc=lambda value:html.escape(str(value),quote=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
original_routes=json.loads((ROOT/'responsive/routes.json').read_text())
records=[]
planner_nodes=Nodes((ROOT/'service-pages/study-abroad.html').read_text(encoding='utf8'))
pnode=planner_nodes.find(id='planner-data');planner=json.loads(planner_nodes.text[pnode['open_end']:pnode['close']]);countries={p['slug']:p['name'] for p in planner}
for area in ['india','abroad']:
 text=(ROOT/f'service-pages/study-{ "in-india" if area=="india" else "abroad"}.html').read_text(encoding='utf8');nodes=Nodes(text);node=nodes.find(cls='ex-data');points=json.loads(text[node['open_end']:node['close']])['pts']
 for i,p in enumerate(points):
  code=p.get('k') or 'india';target=p.get('p','');country='India' if code=='india' else countries.get(code,code.replace('-',' ').title())
  records.append(dict(id=f'{area}-map-{i}',name=p['n'],countryCode=code,country=country,region=p.get('r',''),city=p.get('c',''),source=f'{area}-map',sourceLabel=f'Existing {area.title()} university map',href=target if target in original_routes else ''))
spreadsheet=json.loads((ROOT/'resume-colleges/colleges.json').read_text(encoding='utf8'))
for c in spreadsheet['colleges']:records.append(dict(id='sheet-'+c['id'],name=c['name'],countryCode='india',country='India',region=c['state'],city='',source='spreadsheet',sourceLabel='Supplied India spreadsheet',href=''))
assert len(records)==3948
public=OUT/'college-ai';public.mkdir(exist_ok=True)
(public/'catalog.json').write_text(json.dumps({'schemaVersion':1,'notice':'Existing source records; not independently verified or deduplicated. No ranking, fees or admissions data.','records':records},ensure_ascii=False,separators=(',',':')),encoding='utf8')
for name in ['styles.css','client.mjs','model.mjs']:shutil.copy2(SRC/name,public/name)
(public/'profile').mkdir(exist_ok=True)
for name in ['parser.mjs','client.mjs','styles.css']:shutil.copy2(SRC/'profile'/name,public/'profile'/name)
(public/'india').mkdir(exist_ok=True)
for name in ['client.mjs','styles.css']:shutil.copy2(SRC/'india'/name,public/'india'/name)
(public/'recommendations').mkdir(exist_ok=True)
for name in ['client.mjs','styles.css']:shutil.copy2(SRC/'recommendations'/name,public/'recommendations'/name)
(public/'details').mkdir(exist_ok=True)
for name in ['client.mjs','model.mjs','styles.css']:shutil.copy2(SRC/'details'/name,public/'details'/name)
(public/'applications').mkdir(exist_ok=True)
for name in ['client.mjs','styles.css','review.mjs','review.css']:shutil.copy2(SRC/'applications'/name,public/'applications'/name)
(public/'tracking').mkdir(exist_ok=True)
for name in ['client.mjs','model.mjs','styles.css']:shutil.copy2(SRC/'tracking'/name,public/'tracking'/name)
(public/'assistant').mkdir(exist_ok=True)
for name in ['client.mjs','styles.css']:shutil.copy2(SRC/'assistant'/name,public/'assistant'/name)
base=(OUT/'tools/index.html').read_text(encoding='utf8');parser=Nodes(base);head=next(n for n in parser.nodes if n['tag']=='head')
shared=''.join(parser.raw(n) for n in parser.nodes if head['start']<n['start']<head['end'] and (n['tag']=='style' or (n['tag']=='link' and n['attrs'].get('rel') in ['stylesheet','preconnect','icon','apple-touch-icon'])))
header=re.sub(r' aria-current="[^\"]*"','',parser.raw(parser.find(cls='site-header')));footer=parser.raw(parser.find(cls='site-footer'))
def link(key,text,cls='ca-button'):return f'<a class="{cls}" href="{route(key)}">{text}</a>'
def pending(title,text,action=''):
 return f'<section class="ca-empty"><span class="ca-badge pending">Integration not connected</span><h2>{title}</h2><p>{text}</p>{action}</section>'
def filters(states=False):
 if states:return '<div class="ca-panel"><label for="ca-region">State or source location</label><select id="ca-region"><option value="">Choose a location</option></select><p>Only locations present in existing datasets are listed. Up to five records are shown alphabetically, not by quality or admission likelihood.</p></div>'
 return '<form id="ca-filters" class="ca-panel"><h2>Find your next possibility</h2><div class="ca-filters"><div><label for="ca-query">College name or location</label><input id="ca-query" type="search" maxlength="150" placeholder="Search the existing directories"></div><div><label for="ca-country">Country</label><select id="ca-country"><option value="">India and abroad</option></select></div><div><label for="ca-region">State or region</label><select id="ca-region"><option value="">All regions</option></select></div><div><label for="ca-source">Directory source</label><select id="ca-source"><option value="">All existing sources</option><option value="india-map">India university map</option><option value="abroad-map">Abroad university map</option><option value="spreadsheet">Supplied India spreadsheet</option></select></div></div><button type="submit">Search directory</button></form>'
def body(key):
 if key=='colleges' or key.startswith('colleges/'):
  return (SRC/'details/page.html').read_text(encoding='utf8').replace('@@COLLEGE_ID@@',key.split('/')[-1] if '/' in key else '')
 if key=='':
  descriptions=['Editable resume profile with authenticated saving','Database-backed state discovery with sourced rankings','Explainable personalized course recommendations','Search India and abroad source records','Compare available directory information','Existing browser-local Unithink shortlist','Prepare separate editable college drafts','Review saved private preparation drafts','Open the existing secure document manager','Grounded answers from confirmed profile and sourced records']
  available={'resume','states','recommendations','explore','compare','shortlist','documents','applications/autofill','applications','assistant'}
  return '<div class="ca-grid">'+''.join(f'<article class="ca-card"><span class="ca-badge {"" if k in available else "pending"}">{"Existing capability" if k in available else "Awaiting integration"}</span><h2>{esc(name)}</h2><p>{descriptions[i]}</p>{link(k,"Open section →","ca-text-link")}</article>' for i,(k,name,_,__) in enumerate(SECTIONS[1:]))+'</div>'
 if key=='resume':
  text=(ROOT/'resume-colleges/page.html').read_text(encoding='utf8');n=Nodes(text);text=n.raw(n.find(id='resume-colleges'));text=text.replace('@@CATALOG@@','/resume-colleges/colleges.json?v='+sha(ROOT/'resume-colleges/colleges.json')[:12]);text=re.sub(r'<(/?)h1\b',r'<\1h2',text)
  return (SRC/'profile/page.html').read_text(encoding='utf-8-sig')+'<details class="ca-legacy"><summary>Existing India college-name matcher</summary><p class="ca-notice">Rule-based name-and-location matches, not admission predictions. '+link('explore','Explore abroad records','ca-text-link')+'</p>'+text+'</details>'
 if key=='states':return (SRC/'india/page.html').read_text(encoding='utf-8-sig')
 if key in ['explore']:
  return '<p>'+link('states','Explore verified India college records','ca-button ca-secondary')+'</p>'+filters(False)+'<p id="ca-status" class="ca-status" role="status" aria-live="polite">Loading existing college directories…</p><button id="ca-retry" type="button" hidden>Retry loading</button><div id="ca-results" class="ca-results"></div><button id="ca-more" type="button" hidden>Show more records</button><noscript><p>Enable JavaScript to search the directory, or use the existing <a href="/study-in-india">India explorer</a> and <a href="/study-abroad">abroad explorer</a>.</p></noscript>'
 if key in ['compare','shortlist']:
  legacy='<div class="ca-panel"><h2>'+('Choose records to compare' if key=='compare' else 'Your existing saved list')+'</h2><p>'+('Add records from Explore All Colleges to your shortlist, then select up to five here.' if key=='compare' else 'Colleges, countries and programmes saved elsewhere on this website remain available. Saved records may need current verification.')+'</p>'+link('explore','Explore colleges')+' <a href="/shortlist">Original shortlist</a></div><p id="ca-status" class="ca-status" role="status" aria-live="polite">Loading your browser shortlist…</p><button id="ca-retry" type="button" hidden>Retry loading</button><div id="ca-results" class="ca-results"></div><div id="ca-comparison" class="ca-table-wrap" tabindex="0" role="region" aria-label="College comparison"></div>'
  return ((SRC/'details/compare.html').read_text(encoding='utf8')+'<details class="ca-legacy"><summary>Existing directory shortlist comparison</summary>'+legacy+'</details>') if key=='compare' else legacy
 if key=='recommendations':return (SRC/'recommendations/page.html').read_text(encoding='utf-8-sig')
 if key=='applications':return (SRC/'tracking/page.html').read_text(encoding='utf-8-sig')+'<details class="ca-legacy"><summary>Existing preparation, review and document workspace</summary>'+(SRC/'applications/page.html').read_text(encoding='utf-8-sig')+(SRC/'applications/review.html').read_text(encoding='utf-8-sig')+'</details><p><a href="/portal">Existing student portal applications</a></p>'
 if key in ['applications/autofill','applications']:return (SRC/'applications/page.html').read_text(encoding='utf-8-sig')+(SRC/'applications/review.html').read_text(encoding='utf-8-sig')+'<p><a href="/portal">Existing student portal applications</a></p>'
 if key=='documents':return (SRC/'applications/review.html').read_text(encoding='utf-8-sig')+'<p><a href="/portal/documents">Existing secure portal document manager</a></p>'
 if key=='documents':
  return '<section class="ca-panel"><span class="ca-badge">Existing secure portal</span><h2>Manage documents after signing in</h2><p>The existing document manager supports PDF, JPEG and PNG files up to 10 MB and respects account access permissions. Resume parsing separately supports PDF, DOCX and TXT locally.</p><a class="ca-button" href="/portal/documents">Open document manager</a></section><div class="ca-grid">'+''.join('<article class="ca-card"><span class="ca-badge pending">Not checked</span><h3>'+t+'</h3><p>Example document category only. This does not indicate a file is uploaded or required by a college.</p></article>' for t in ['Academic records','Identity documents','Supporting documents','Resume'])+'</div>'
 if key=='assistant':return (SRC/'assistant/page.html').read_text(encoding='utf-8-sig')

routes=[];detail_routes=[]
colleges=json.loads((ROOT/'college-data/colleges.json').read_text(encoding='utf8'))
PAGES=SECTIONS+[('colleges','College profiles','Explore college profiles.','Choose a published college to review sourced facts and missing information.')]+[('colleges/'+c['id'],c['name'],c['name'],'Sourced college facts, evidence and comparison. Unknown information stays explicitly unverified.') for c in colleges]
for key,name,title,description in PAGES:
 navigation=''.join(f'<a href="{route(k)}"'+(' aria-current="page"' if k==(key if not key.startswith('colleges') else 'explore') else '')+f'><span aria-hidden="true">{i:02}</span>{esc(n)}</a>' for i,(k,n,_,__) in enumerate(SECTIONS))
 sidebar='<details class="ca-sidebar" open><summary>College AI workspace</summary><nav aria-label="College AI sections">'+navigation+'</nav></details>'
 main=f'<main id="main"><div id="college-ai" data-section="{key}" data-catalog="/college-ai/catalog.json?v={sha(public/"catalog.json")[:12]}"><div class="ca-shell">{sidebar}<div class="ca-content"><nav class="ca-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/study-in-india">Study in India</a><span>/</span><a href="{BASE}">College AI Engine</a></nav><span class="ca-kicker">UNITHINK · INDIA &amp; ABROAD</span><h1>{esc(title)}</h1><p class="ca-lead">{esc(description)}</p><p class="ca-notice"><strong>College AI workspace.</strong> Existing directory and resume tools are available. Optional resume AI requires configuration and consent; automated application submissions are not connected. Personalized suggestions use sourced rules, not admission probabilities. No sample colleges or application outcomes are shown.</p><nav class="ca-actions" aria-label="Student workflow"><a href="{BASE}/resume">1. Confirm profile</a><a href="{BASE}/recommendations">2. Choose course &amp; recommendations</a><a href="{BASE}/applications/autofill">3. Prepare &amp; review drafts</a><a href="{BASE}/applications">4. Track applications</a><a href="{BASE}/assistant">Ask the grounded assistant</a></nav>{body(key)}</div></div></div></main>'
 extra=('<link rel="stylesheet" href="/resume-colleges/styles.css?v='+sha(ROOT/'resume-colleges/styles.css')[:12]+'">') if key=='resume' else ''
 scripts='<script src="/responsive/responsive.js" defer></script><script src="/backend/client.js" defer></script><script type="module" src="/college-ai/client.mjs?v='+sha(SRC/'client.mjs')[:12]+'"></script>'
 if key=='resume':
  extra+='<link rel="stylesheet" href="/college-ai/profile/styles.css?v='+sha(SRC/'profile/styles.css')[:12]+'">'
  scripts+='<script type="module" src="/college-ai/profile/client.mjs?v='+sha(SRC/'profile/client.mjs')[:12]+'"></script>'
  scripts+='<script type="module" src="/resume-colleges/client.mjs?v='+sha(ROOT/'resume-colleges/client.mjs')[:12]+'"></script>'
 if key=='states':
  extra+='<link rel="stylesheet" href="/college-ai/india/styles.css?v='+sha(SRC/'india/styles.css')[:12]+'">'
  scripts+='<script type="module" src="/college-ai/india/client.mjs?v='+sha(SRC/'india/client.mjs')[:12]+'"></script>'
 if key=='recommendations':
  extra+='<link rel="stylesheet" href="/college-ai/recommendations/styles.css?v='+sha(SRC/'recommendations/styles.css')[:12]+'">'
  scripts+='<script type="module" src="/college-ai/recommendations/client.mjs?v='+sha(SRC/'recommendations/client.mjs')[:12]+'"></script>'
 if key=='compare' or key.startswith('colleges'):
  extra+='<link rel="stylesheet" href="/college-ai/details/styles.css?v='+sha(SRC/'details/styles.css')[:12]+'">'
  scripts+='<script type="module" src="/college-ai/details/client.mjs?v='+sha(SRC/'details/client.mjs')[:12]+'"></script>'
 if key in ['applications/autofill','applications','documents']:
  extra+='<link rel="stylesheet" href="/college-ai/applications/review.css?v='+sha(SRC/'applications/review.css')[:12]+'">'
  scripts+='<script type="module" src="/college-ai/applications/review.mjs?v='+sha(SRC/'applications/review.mjs')[:12]+'"></script>'
  extra+='<link rel="stylesheet" href="/college-ai/applications/styles.css?v='+sha(SRC/'applications/styles.css')[:12]+'">'
  scripts+='<script type="module" src="/college-ai/applications/client.mjs?v='+sha(SRC/'applications/client.mjs')[:12]+'"></script>'
 if key=='applications':
  extra+='<link rel="stylesheet" href="/college-ai/tracking/styles.css?v='+sha(SRC/'tracking/styles.css')[:12]+'">'
  scripts+='<script type="module" src="/college-ai/tracking/client.mjs?v='+sha(SRC/'tracking/client.mjs')[:12]+'"></script>'
 if key=='assistant':
  extra+='<link rel="stylesheet" href="/college-ai/assistant/styles.css?v='+sha(SRC/'assistant/styles.css')[:12]+'">'
  scripts+='<script type="module" src="/college-ai/assistant/client.mjs?v='+sha(SRC/'assistant/client.mjs')[:12]+'"></script>'
 text='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(name)+' | Unithink</title><meta name="description" content="'+esc(description)+'"><meta name="robots" content="noindex,nofollow"><link rel="canonical" href="https://unithink-education-stitch.vercel.app'+route(key)+'">'+shared+extra+'<link rel="stylesheet" href="/college-ai/styles.css?v='+sha(SRC/'styles.css')[:12]+'"></head><body class="phase8 college-ai-page" data-responsive-page="college-ai" data-stitch-layout="college-ai" data-backend-bound="true"><a class="skip-link" href="#main">Skip to content</a>'+header+main+footer+scripts+'</body></html>'
 dest=OUT/route(key).lstrip('/')/'index.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(text,encoding='utf8');(detail_routes if key.startswith('colleges') else routes).append(route(key))
entry='<aside class="college-ai-entry" data-college-ai-entry aria-label="College AI Engine"><div><strong>College AI Engine · India &amp; abroad</strong><p>Explore the existing directories, compare records and use the private resume finder.</p></div><a href="'+BASE+'">Open your college workspace →</a></aside>'
entry_routes=['/study-in-india','/study-abroad','/tools','/tools/resume-college-predictor']
for r in entry_routes:
 f=OUT/r.lstrip('/')/'index.html';text=f.read_text(encoding='utf8');before=re.findall(r'<script\b[^>]*>.*?</script>',text,re.S)
 if 'data-college-ai-entry' not in text:
  n=Nodes(text);m=next(n for n in n.nodes if n['tag']=='main');text=edits(text,[(m['open_end'],m['open_end'],entry)])
 text=re.sub(r'<link rel="stylesheet" href="/college-ai/styles.css[^\"]*">','',text);text=text.replace('</head>','<link rel="stylesheet" href="/college-ai/styles.css?v='+sha(SRC/'styles.css')[:12]+'"></head>',1)
 assert before==re.findall(r'<script\b[^>]*>.*?</script>',text,re.S),r
 f.write_text(text,encoding='utf8')
manifest={'routes':routes,'entryRoutes':entry_routes,'records':len(records),'sourceCounts':{s:sum(r['source']==s for r in records) for s in ['india-map','abroad-map','spreadsheet']},'files':{str(p.relative_to(OUT)).replace('\\','/'):sha(p) for p in public.rglob('*') if p.is_file()},'routeHashes':{r:sha(OUT/r.lstrip('/')/'index.html') for r in routes}}
(ROOT/'qa/college-ai-build.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf8')
print('College AI UI:',len(routes),'new routes;',len(records),'existing source records; original entry scripts unchanged.')

(ROOT/'qa/college-details-build.json').write_text(json.dumps({'routes':detail_routes,'routeHashes':{r:sha(OUT/r.lstrip('/')/'index.html') for r in detail_routes}},indent=2)+'\n',encoding='utf8')
