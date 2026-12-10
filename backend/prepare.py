"""Bind the new backend after the original capture-preservation build passes.

Original references and original modules remain intact. Derived legacy adapters are
kept under backend/legacy and change authentication transport, never scoring.
"""
from pathlib import Path
import re,json,hashlib,shutil
ROOT=Path(__file__).resolve().parent.parent
import sys
sys.path.insert(0,str(ROOT))
from build_io import write_generated
OUT=ROOT/'dist'
TARGET=OUT/'backend';TARGET.mkdir(exist_ok=True)
LEGACY=TARGET/'legacy';LEGACY.mkdir(exist_ok=True)
changed={}
for file in (OUT/'_astro').glob('*.js'):
 original=file.read_text(encoding='utf8')
 if 'cdn.jsdelivr.net/npm/@clerk/' not in original:continue
 derived=re.sub(r'https://cdn\.jsdelivr\.net/npm/@clerk/clerk-js@[^/]+/dist/clerk\.browser\.js','/backend/auth-bridge.js',original)
 derived=re.sub(r'https://cdn\.jsdelivr\.net/npm/@clerk/ui@[^/]+/dist/ui\.browser\.js','/backend/auth-ui.js',derived)
 derived=derived.replace('fetch(`/api/me`,','fetch(`/api/me${location.search}`,')
 derived=derived.replace('let c=`ut_todo_${t}`','let c=`ut_todo_${e.accountId}_${t}`')
 if 'career-profile.astro' in file.name:
  derived=derived.replace('body:t?JSON.stringify(t):void 0','body:t?JSON.stringify(window.Unithink.prepareAssessment(t)):void 0')
  derived=derived.replace('a=await i.json().catch(()=>({}));','a=await i.json().catch(()=>({}));if(a.revision)window.Unithink.assessmentRevision=a.revision;')
  derived='await window.Unithink.isolateAssessment();\n'+derived
 # Modules imported by a derived module keep the existing local asset location.
 derived=re.sub(r'from(["\x27])\./',r'from\1/_astro/',derived)
 (LEGACY/file.name).write_text(derived,encoding='utf8')
 changed['/_astro/'+file.name]='/backend/legacy/'+file.name
for name in ['client.js','client.css','auth-bridge.js','auth-ui.js']:shutil.copy2(ROOT/'backend'/name,TARGET/name)
safety=(ROOT/'tool-pages/profile-safety.js').read_text(encoding='utf8').replace("backupKey = 'ut-cp-ui-backups-v1'","backupKey = 'ut-cp-ui-backups-v1:'+(window.Unithink.accountId||'signed-out')")
(TARGET/'profile-safety.js').write_text('(async()=>{await window.Unithink.isolateAssessment();\n'+safety+'\n})();',encoding='utf8')
manifest=[]
for route in json.loads((ROOT/'responsive/routes.json').read_text()):
 file=OUT/route.lstrip('/')/'index.html';text=file.read_text(encoding='utf8')
 before=hashlib.sha256(text.encode()).hexdigest()
 if 'data-backend-bound="true"' in text:
  manifest.append({'route':route,'before':before,'after':before});continue
 text=text.replace('<html','<html data-backend-bound="true"',1)
 text=text.replace('</head>','<link rel="stylesheet" href="/backend/client.css"></head>',1)
 # Synchronous bootstrap registers form capture and backend mode before legacy helpers.
 text=re.sub(r'(<head\b[^>]*>)',r'\1<script src="/backend/client.js"></script>',text,count=1)
 for old,new in changed.items():text=text.replace(old,new)
 # Partner runtime is inline in the original captured application.
 text=re.sub(r'https://cdn\.jsdelivr\.net/npm/@clerk/clerk-js@[^/]+/dist/clerk\.browser\.js','/backend/auth-bridge.js',text)
 text=re.sub(r'https://cdn\.jsdelivr\.net/npm/@clerk/ui@[^/]+/dist/ui\.browser\.js','/backend/auth-ui.js',text)
 text=text.replace('/tool-pages/profile-safety.js','/backend/profile-safety.js')
 if route=='/portal/documents':
  text=re.sub(r'<script\b[^>]*src=["\x27]/backend/legacy/documents\.[^>]*></script>','',text)
 write_generated(file,text);manifest.append({'route':route,'before':before,'after':hashlib.sha256(text.encode()).hexdigest()})
(ROOT/'qa/backend-bindings.json').write_text(json.dumps({'routes':manifest,'derivedModules':changed},indent=2)+'\n')
print('Bound real backend on',len(manifest),'routes; original reference modules retained.')
