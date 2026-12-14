"""Validate and package homepage and service-page review artifacts; no dependencies."""
from pathlib import Path
import subprocess, shutil
root=Path(__file__).resolve().parent
subprocess.run(['python',str(root/'homepage/checks.py')],check=True)
subprocess.run(['node','--check',str(root/'homepage/homepage.js')],check=True)
out=root/'dist';out.mkdir(exist_ok=True)
html=(root/'homepage/index.html').read_text(encoding='utf-8').replace('../design-system/components.css','design-system/components.css')
(out/'index.html').write_text(html,encoding='utf-8')
for name in ['homepage.css','homepage.js']:shutil.copy2(root/'homepage'/name,out/name)
(out/'design-system').mkdir(exist_ok=True)
for name in ['tokens.css','components.css']:shutil.copy2(root/'design-system'/name,out/'design-system'/name)
print('BUILD PASSED: dist/index.html (review artifact; original backend and remote assets required)')

import json
subprocess.run(['python',str(root/'service-pages/prepare.py')],check=True)
subprocess.run(['python',str(root/'service-pages/checks.py')],check=True)
subprocess.run(['node','--check',str(root/'service-pages/services.js')],check=True)
(out/'service-pages').mkdir(exist_ok=True)
for name in ['services.css','services.js']:shutil.copy2(root/'service-pages'/name,out/'service-pages'/name)
for key,route in json.loads((root/'service-pages/pages.json').read_text()).items():
 folder=out/route.lstrip('/');folder.mkdir(parents=True,exist_ok=True)
 (folder/'index.html').write_text((root/'service-pages'/f'{key}.html').read_text(encoding='utf-8'),encoding='utf-8')
print('BUILD PASSED: service routes and detailed abroad planner packaged under existing paths')

(out/'_astro').mkdir(exist_ok=True)
for module in (root/'references/services/modules').glob('*.js'):shutil.copy2(module,out/'_astro'/module.name)
print('Original public JavaScript modules bundled locally without edits')

subprocess.run(['python',str(root/'tool-pages/prepare.py')],check=True)
subprocess.run(['python',str(root/'tool-pages/checks.py')],check=True)
for name in ['tools.js','profile-safety.js']:subprocess.run(['node','--check',str(root/'tool-pages'/name)],check=True)
(out/'tool-pages').mkdir(exist_ok=True)
for name in ['tools.css','tools.js','profile-safety.js']:shutil.copy2(root/'tool-pages'/name,out/'tool-pages'/name)
for key,route in json.loads((root/'tool-pages/pages.json').read_text()).items():
 folder=out/route.lstrip('/');folder.mkdir(parents=True,exist_ok=True)
 (folder/'index.html').write_text((root/'tool-pages'/f'{key}.html').read_text(encoding='utf-8'),encoding='utf-8')
for module in (root/'references/tools/modules').glob('*.js'):
 target=out/'_astro'/module.name
 if target.exists() and target.read_bytes()!=module.read_bytes():raise RuntimeError('Conflicting public module filename: '+module.name)
 shutil.copy2(module,target)
print('BUILD PASSED: seven tools, Happy Path and Dream to Degree under existing route paths')

subprocess.run(['node','--test',str(root/'tool-pages/profile-safety.test.cjs')],check=True)
subprocess.run(['node','--test',str(root/'design-system/components.test.cjs')],check=True)

subprocess.run(['python',str(root/'content-pages/prepare.py')],check=True)
subprocess.run(['python',str(root/'content-pages/checks.py')],check=True)
subprocess.run(['node','--check',str(root/'content-pages/content.js')],check=True)
subprocess.run(['node','--test',str(root/'content-pages/filter.test.cjs')],check=True)
(out/'content-pages').mkdir(exist_ok=True)
for name in ['content.css','content.js','filter.js']:shutil.copy2(root/'content-pages'/name,out/'content-pages'/name)
content_routes=json.loads((root/'content-pages/pages.json').read_text())
for key,route in content_routes.items():
 folder=out/route.lstrip('/');folder.mkdir(parents=True,exist_ok=True)
 (folder/'index.html').write_text((root/'content-pages'/f'{key}.html').read_text(encoding='utf-8'),encoding='utf-8')
for module in (root/'references/content/modules').glob('*.js'):
 target=out/'_astro'/module.name
 if target.exists() and target.read_bytes()!=module.read_bytes():raise RuntimeError('Conflicting public module filename: '+module.name)
 shutil.copy2(module,target)
print('BUILD PASSED:',len(content_routes),'content routes including all captured Guides and Journal articles')

subprocess.run(['python',str(root/'portal-pages/prepare.py')],check=True)
subprocess.run(['python',str(root/'portal-pages/checks.py')],check=True)
for name in ['portals.js','ui-state.js']:subprocess.run(['node','--check',str(root/'portal-pages'/name)],check=True)
subprocess.run(['node','--test',str(root/'portal-pages/auth-contract.test.cjs'),str(root/'portal-pages/ui-state.test.cjs')],check=True)
(out/'portal-pages').mkdir(exist_ok=True)
for name in ['portals.css','portals.js','ui-state.js']:shutil.copy2(root/'portal-pages'/name,out/'portal-pages'/name)
for key,route in json.loads((root/'portal-pages/pages.json').read_text()).items():
 folder=out/route.lstrip('/');folder.mkdir(parents=True,exist_ok=True)
 (folder/'index.html').write_text((root/'portal-pages'/f'{key}.html').read_text(encoding='utf-8'),encoding='utf-8')
for module in (root/'references/portals/modules').glob('*.js'):
 target=out/'_astro'/module.name
 if target.exists() and target.read_bytes()!=module.read_bytes():raise RuntimeError('Conflicting public module filename: '+module.name)
 shutil.copy2(module,target)
print('BUILD PASSED: original login, portal, documents, partner and partnership routes; authentication configuration unchanged')

subprocess.run(['python',str(root/'responsive/prepare.py')],check=True)
subprocess.run(['node','--check',str(root/'responsive/responsive.js')],check=True)
subprocess.run(['python',str(root/'responsive/checks.py')],check=True)
subprocess.run(['python',str(root/'stitch-layouts/checks.py')],check=True)
subprocess.run(['python',str(root/'responsive/audit.py')],check=True)
print('BUILD PASSED: Phase 8 responsive layer and preservation audit across 717 original routes')

# Bind the explicitly authorized new backend only after capture-preservation checks pass.
subprocess.run(['python',str(root/'backend/prepare.py')],check=True)
subprocess.run(['node','--test',str(root/'backend/college-assistant.test.cjs'),str(root/'backend/application-tracking-engine.test.cjs'),str(root/'backend/application-tracking.test.cjs'),str(root/'backend/application-review.test.cjs'),str(root/'backend/application-submission.test.cjs'),str(root/'backend/application-engine.test.cjs'),str(root/'backend/applications.test.cjs'),str(root/'backend/college-details.test.cjs'),str(root/'backend/server.test.cjs'),str(root/'backend/college-profile.test.cjs'),str(root/'backend/india-colleges.test.cjs'),str(root/'backend/recommendation-engine.test.cjs'),str(root/'backend/recommendations.test.cjs')],check=True)
subprocess.run(['node','--test',str(root/'backend/password-auth.test.cjs'),str(root/'backend/password-gateway.test.cjs'),str(root/'backend/password-recovery.test.cjs')],check=True)
subprocess.run(['python',str(root/'visual-updates/compositions_test.py')],check=True)
subprocess.run(['python',str(root/'visual-updates/folios_test.py')],check=True)
subprocess.run(['python',str(root/'visual-updates/write_folios.py')],check=True)
subprocess.run(['python',str(root/'visual-updates/prepare.py')],check=True)
subprocess.run(['node','--test',str(root/'resume-colleges/feature.test.mjs')],check=True)
subprocess.run(['node','--check',str(root/'resume-colleges/client.mjs')],check=True)
subprocess.run(['python',str(root/'resume-colleges/prepare.py')],check=True)
subprocess.run(['node','--test',str(root/'college-ai/tracking/model.test.mjs'),str(root/'college-ai/details/model.test.mjs'),str(root/'college-ai/model.test.mjs'),str(root/'college-ai/profile/parser.test.mjs')],check=True)
subprocess.run(['node','--check',str(root/'college-ai/client.mjs')],check=True)
subprocess.run(['node','--check',str(root/'college-ai/profile/client.mjs')],check=True)
subprocess.run(['node','--check',str(root/'college-ai/profile/matches.mjs')],check=True)
subprocess.run(['node','--test',str(root/'backend/resume-matches.test.cjs')],check=True)
subprocess.run(['python',str(root/'college-data/checks.py')],check=True)
subprocess.run(['node','--check',str(root/'college-ai/india/client.mjs')],check=True)
subprocess.run(['python',str(root/'college-data/recommendation_checks.py')],check=True)
subprocess.run(['node','--check',str(root/'college-ai/recommendations/client.mjs')],check=True)
subprocess.run(['python',str(root/'college-ai/prepare.py')],check=True)
subprocess.run(['python',str(root/'college-ai/checks.py')],check=True)
subprocess.run(['node','--check',str(root/'college-ai/applications/client.mjs')],check=True)
subprocess.run(['node','--check',str(root/'college-ai/applications/review.mjs')],check=True)
subprocess.run(['node','--check',str(root/'college-ai/tracking/client.mjs')],check=True)
subprocess.run(['node','--check',str(root/'college-ai/assistant/client.mjs')],check=True)
subprocess.run(['node','--check',str(root/'college-ai/details/client.mjs')],check=True)
subprocess.run(['python',str(root/'college-ai/details/checks.py')],check=True)
subprocess.run(['node','--check',str(root/'visual-updates/discovery.mjs')],check=True)
subprocess.run(['node','--test',str(root/'visual-updates/discovery.test.mjs')],check=True)
subprocess.run(['python',str(root/'visual-updates/discovery_prepare.py')],check=True)
subprocess.run(['node',str(root/'deployment/verify-output.cjs')],check=True)
print('BUILD PASSED: real backend bindings and backend unit tests')
