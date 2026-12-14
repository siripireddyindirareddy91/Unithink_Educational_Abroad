"""Package the additive resume tool after the original-route preservation build."""
from pathlib import Path
import hashlib,json,re,shutil,sys
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'visual-updates'))
from compositions import Nodes,edits
SRC=ROOT/'resume-colleges';OUT=ROOT/'dist';ROUTE='/tools/resume-college-predictor'
data=json.loads((SRC/'colleges.json').read_text(encoding='utf8'))
assert len(data['colleges'])==data['source']['uniqueColleges']==1845
assert sum(len(c['sourceRows']) for c in data['colleges'])==1847
assert all(set(c)=={'id','name','state','sourceState','sourceRows'} for c in data['colleges'])
hash12=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()[:12]
target=OUT/'resume-colleges';target.mkdir(exist_ok=True)
for name in ['client.mjs','matching.mjs','read-resume.mjs','styles.css','colleges.json']:shutil.copy2(SRC/name,target/name)
vendor=json.loads((SRC/'vendor/manifest.json').read_text())
for f in vendor['files']:
    p=SRC/'vendor'/f['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256'],f['path']
    dest=target/'vendor'/f['path'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
shutil.copy2(SRC/'vendor/manifest.json',target/'vendor/manifest.json')
base=(OUT/'tools/index.html').read_text(encoding='utf8');parser=Nodes(base)
header=parser.find(cls='site-header');footer=parser.find(cls='site-footer');head=next(n for n in parser.nodes if n['tag']=='head')
shared=''.join(parser.raw(n) for n in parser.nodes if head['start']<n['start']<head['end'] and (n['tag']=='style' or (n['tag']=='link' and n['attrs'].get('rel') in ['stylesheet','preconnect','icon','apple-touch-icon'])))
header_html=re.sub(r' aria-current="[^"]*"','',parser.raw(header))
title='Resume College Finder: Explore India Colleges | Unithink'
description='Read your resume privately on your device and find explainable name-and-location matches in Unithink\'s supplied India college catalogue.'
head_html='<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><meta name="description" content="'+description+'"><meta name="robots" content="noindex,nofollow"><link rel="canonical" href="https://unithink-education-stitch.vercel.app'+ROUTE+'">'+shared+'<link rel="stylesheet" href="/resume-colleges/styles.css?v='+hash12(SRC/'styles.css')+'">'
structured={'@context':'https://schema.org','@type':'WebApplication','name':'Unithink Resume College Finder','applicationCategory':'EducationalApplication','isAccessibleForFree':True,'url':'https://unithink-education-stitch.vercel.app'+ROUTE,'description':description}
head_html+='<script type="application/ld+json">'+json.dumps(structured)+'</script>'
main=(SRC/'page.html').read_text(encoding='utf8').replace('@@CATALOG@@','/resume-colleges/colleges.json?v='+hash12(SRC/'colleges.json'))
html='<!doctype html><html lang="en"><head>'+head_html+'</head><body class="phase8" data-responsive-page="resume-colleges" data-stitch-layout="resume-colleges" data-page-folio="resume-colleges" data-backend-bound="true"><a class="skip-link" href="#main">Skip to content</a>'+header_html+main+parser.raw(footer)+'<script src="/responsive/responsive.js" defer></script><script src="/backend/client.js" defer></script><script type="module" src="/resume-colleges/client.mjs?v='+hash12(SRC/'client.mjs')+'"></script></body></html>'
dest=OUT/ROUTE.lstrip('/');dest.mkdir(parents=True,exist_ok=True);(dest/'index.html').write_text(html,encoding='utf8')
entry='<aside class="resume-feature-entry" data-resume-entry><div><strong>Find colleges from your resume</strong><p>Review your background and explore '+str(len(data['colleges']))+' college records from the supplied India list.</p></div><a href="'+ROUTE+'">Try the resume college finder <span aria-hidden="true">↗</span></a></aside>'
for route in ['/','/tools','/study-in-india','/tools/college-predictor']:
    file=OUT/route.lstrip('/')/'index.html';text=file.read_text(encoding='utf8');scripts=re.findall(r'<script\b[^>]*>.*?</script>',text,re.S)
    if 'data-resume-entry' not in text:
        p=Nodes(text)
        if route=='/':anchor=p.find(id='free-tools');at=anchor['open_end']
        else:
            m=next(n for n in p.nodes if n['tag']=='main');anchor=next(n for n in p.nodes if n['tag']=='section' and n['parent']==m);at=anchor['end']
        text=edits(text,[(at,at,entry)])
    text=re.sub(r'<link rel="stylesheet" href="/resume-colleges/styles.css[^\"]*">','',text)
    text=text.replace('</head>','<link rel="stylesheet" href="/resume-colleges/styles.css?v='+hash12(SRC/'styles.css')+'"></head>',1)
    assert scripts==re.findall(r'<script\b[^>]*>.*?</script>',text,re.S),route
    file.write_text(text,encoding='utf8')
manifest={'route':ROUTE,'files':{name:hashlib.sha256((SRC/name).read_bytes()).hexdigest() for name in ['client.mjs','matching.mjs','read-resume.mjs','styles.css','colleges.json']},'vendorVersion':vendor['version'],'collegeRecords':len(data['colleges']),'originalRoutesPreserved':717,'totalKnownRoutes':718,'entryRoutes':['/','/tools','/study-in-india','/tools/college-predictor']}
(ROOT/'qa/resume-colleges-build.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('Packaged resume college finder:',len(data['colleges']),'records; original scripts preserved on four entry routes.')
