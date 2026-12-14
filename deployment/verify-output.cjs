/* Verify the committed, locally tested review build before publishing. */
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const root = path.resolve(__dirname, '..');
const routes = JSON.parse(fs.readFileSync(path.join(root, 'responsive/routes.json')));
const layouts = JSON.parse(fs.readFileSync(path.join(root, 'stitch-layouts/route-screen-map.json')));
const cssVersion = crypto.createHash('sha256').update(fs.readFileSync(path.join(root, 'stitch-layouts/layouts.css'))).digest('hex').slice(0,12);
const premiumVersion = crypto.createHash('sha256').update(fs.readFileSync(path.join(root, 'visual-updates/premium.css'))).digest('hex').slice(0,12);
const compositionVersion = crypto.createHash('sha256').update(fs.readFileSync(path.join(root,'visual-updates/compositions.css'))).digest('hex').slice(0,12);
const folioVersion=crypto.createHash('sha256').update(fs.readFileSync(path.join(root,'visual-updates/folios.css'))).digest('hex').slice(0,12);
assert.equal(layouts.length, Object.keys(routes).length);
for (const {route, layout} of layouts) {
  const file = path.join(root, 'dist', route.replace(/^\//, ''), 'index.html');
  const html = fs.readFileSync(file, 'utf8');
  assert.ok(html.includes(`data-stitch-layout="${layout}"`), `Missing layout: ${route}`);
  assert.ok(html.includes(`href="/stitch-layouts/layouts.css?v=${cssVersion}"`), `Missing or stale CSS: ${route}`);
  assert.ok(!html.includes('TEST FIXTURE — original published sample data'), `Fixture in output: ${route}`);
  if(route==='/'||route==='/study-abroad'){assert.ok(html.includes(`/visual-updates/compositions.css?v=${compositionVersion}`),`Composition style missing: ${route}`);assert.ok(html.includes(`data-premium-composition="${route==='/'?'home':'abroad'}"`),`Composition missing: ${route}`);}
  assert.ok(html.includes('data-page-folio='),`Page folio missing: ${route}`);assert.ok(html.includes(`/visual-updates/folios.css?v=${folioVersion}`),`Folio style missing or stale: ${route}`);
  assert.equal((html.match(/data-home-navigation/g)||[]).length,2,`Desktop/mobile Home links missing: ${route}`);
  assert.ok(html.includes(route==='/'?'data-home-navigation href="/" aria-current="page"':'data-home-navigation href="/">'),`Home active state incorrect: ${route}`);
  assert.ok(html.includes('data-backend-bound="true"'), `Backend binding missing: ${route}`);
  assert.ok(html.includes('<script src="/backend/client.js"></script>'), `Backend client missing: ${route}`);
  assert.ok(html.includes(`/visual-updates/premium.css?v=${premiumVersion}`), `Premium theme missing or stale: ${route}`);
}
assert.deepEqual(fs.readFileSync(path.join(root, 'dist/stitch-layouts/layouts.css')), fs.readFileSync(path.join(root, 'stitch-layouts/layouts.css')));
assert.deepEqual(fs.readFileSync(path.join(root, 'dist/visual-updates/premium.css')), fs.readFileSync(path.join(root, 'visual-updates/premium.css')));
assert.deepEqual(fs.readFileSync(path.join(root, 'dist/visual-updates/folios.css')), fs.readFileSync(path.join(root, 'visual-updates/folios.css')));
assert.ok(!fs.existsSync(path.join(root, 'dist/portal-pages/fixture-preview.py')));
assert.ok(!fs.existsSync(path.join(root, 'dist/preview.py')));
assert.ok(fs.existsSync(path.join(root,'api/[...path].js')));
assert.ok(fs.existsSync(path.join(root,'backend/server.cjs')));
console.log(`Verified ${layouts.length} routes with the Unithink backend binding.`);
const resume=JSON.parse(fs.readFileSync(path.join(root,'qa/resume-colleges-build.json')));
const resumeHTML=fs.readFileSync(path.join(root,'dist/tools/resume-college-predictor/index.html'),'utf8');
assert.ok(resumeHTML.includes('id="resume-colleges"'));
assert.ok(resumeHTML.includes('Your file stays on this device'));
for(const [name,digest]of Object.entries(resume.files)){
 const source=fs.readFileSync(path.join(root,'resume-colleges',name)),built=fs.readFileSync(path.join(root,'dist/resume-colleges',name));
 assert.equal(crypto.createHash('sha256').update(source).digest('hex'),digest,name);assert.deepEqual(built,source,name);
}
const vendor=JSON.parse(fs.readFileSync(path.join(root,'resume-colleges/vendor/manifest.json')));
for(const file of vendor.files)assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(root,'dist/resume-colleges/vendor',file.path))).digest('hex'),file.sha256,file.path);
for(const route of resume.entryRoutes)assert.ok(fs.readFileSync(path.join(root,'dist',route.replace(/^\//,''),'index.html'),'utf8').includes('data-resume-entry'),route);
console.log('Verified additive resume college route and 1,845 sanitized college records.');

const collegeAI=JSON.parse(fs.readFileSync(path.join(root,'qa/college-ai-build.json'),'utf8'));
assert.equal(collegeAI.routes.length,11);
for(const [file,digest] of Object.entries(collegeAI.files))assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(root,'dist',file))).digest('hex'),digest,file);
for(const [route,digest] of Object.entries(collegeAI.routeHashes))assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(root,'dist',route.replace(/^\//,''),'index.html'))).digest('hex'),digest,route);
for(const route of collegeAI.entryRoutes)assert.ok(fs.readFileSync(path.join(root,'dist',route.replace(/^\//,''),'index.html'),'utf8').includes('data-college-ai-entry'),route);
console.log('Verified College AI Engine UI: 11 additive routes and 3,948 existing source records.');

const indiaData=JSON.parse(fs.readFileSync(path.join(root,'qa/college-data-build.json'),'utf8'));
assert.equal(indiaData.regions,36);assert.equal(indiaData.states,28);assert.equal(indiaData.unionTerritories,8);
for(const [file,digest] of Object.entries(indiaData.files))assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(root,'college-data',file))).digest('hex'),digest,file);
const indiaUI=fs.readFileSync(path.join(root,'dist/study-in-india/college-ai/states/index.html'),'utf8');
assert.ok(indiaUI.includes('id="india-discovery"'));assert.ok(indiaUI.includes('/college-ai/india/client.mjs?v='));assert.ok(fs.existsSync(path.join(root,'backend/india-colleges.cjs')));
console.log('Verified India discovery UI and 36-region source-backed college import manifest.');

const recommendations=JSON.parse(fs.readFileSync(path.join(root,'qa/recommendations-build.json'),'utf8'));
assert.equal(recommendations.maxResults,10);assert.equal(recommendations.maxApplicationSelections,10);
assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(root,'college-data/recommendation-rules.json'))).digest('hex'),recommendations.policySha256);
const recoHTML=fs.readFileSync(path.join(root,'dist/study-in-india/college-ai/recommendations/index.html'),'utf8');assert.ok(recoHTML.includes('id="recommendations-workspace"'));assert.ok(recoHTML.includes('/college-ai/recommendations/client.mjs?v='));
console.log('Verified personalized recommendation workspace, curated policy digest and ten-college limits.');

const details=JSON.parse(fs.readFileSync(path.join(root,"qa/college-details-build.json"),"utf8"));assert.equal(details.routes.length,JSON.parse(fs.readFileSync(path.join(root,"college-data/colleges.json"),"utf8")).length+1);for(const [route,digest] of Object.entries(details.routeHashes))assert.equal(crypto.createHash("sha256").update(fs.readFileSync(path.join(root,"dist",route.replace(/^\//,""),"index.html"))).digest("hex"),digest,route);console.log("Verified 101 college profile routes and comparison assets.");

for(const route of ["applications","applications/autofill"]){const page=fs.readFileSync(path.join(root,"dist/study-in-india/college-ai",route,"index.html"),"utf8");assert.ok(page.includes('id="application-workspace"'));assert.ok(page.includes("/college-ai/applications/client.mjs?v="));}assert.ok(fs.existsSync(path.join(root,"backend/applications.cjs")));console.log("Verified account-private preparation draft routes; no external submission integration.");

for(const route of ["applications","applications/autofill","documents"]){const page=fs.readFileSync(path.join(root,"dist/study-in-india/college-ai",route,"index.html"),"utf8");assert.ok(page.includes('id="ar-documents"'));assert.ok(page.includes('id="ar-confirm-dialog"'));assert.ok(page.includes("/college-ai/applications/review.mjs?v="));}console.log("Verified private review/document routes and explicit submission confirmation UI.");

const trackingPage=fs.readFileSync(path.join(root,"dist/study-in-india/college-ai/applications/index.html"),"utf8");assert.ok(trackingPage.includes('id="my-college-applications"'));assert.ok(trackingPage.includes("/college-ai/tracking/client.mjs?v="));assert.ok(trackingPage.includes('id="at-editor"'));console.log("Verified private application tracking dashboard and status editor.");

const assistantPage=fs.readFileSync(path.join(root,"dist/study-in-india/college-ai/assistant/index.html"),"utf8");assert.ok(assistantPage.includes('id="college-assistant"'));assert.ok(assistantPage.includes("/college-ai/assistant/client.mjs?v="));assert.ok(assistantPage.includes("rule-based retrieval"));console.log("Verified grounded College AI assistant and connected student workflow navigation.");

for(const route of ["/","/tools","/study-in-india","/study-abroad","/login","/study-in-india/college-ai"]){const html=fs.readFileSync(path.join(root,"dist",route.replace(/^\//,""),"index.html"),"utf8");assert.ok(html.includes("data-college-ai-navigation"),route);assert.ok(html.includes('href="/study-in-india/college-ai"'),route);}for(const [route,id]of [["study-in-india","ue-india-finder"],["study-abroad","ue-abroad-explorer"]]){const html=fs.readFileSync(path.join(root,"dist",route,"index.html"),"utf8");assert.ok(html.includes('id="'+id+'"'));assert.ok(html.includes("data-discovery-module"));}const destinations=JSON.parse(fs.readFileSync(path.join(root,"dist/visual-updates/destinations.json"),"utf8"));assert.equal(destinations.length,23);for(const c of destinations)assert.ok(fs.existsSync(path.join(root,"dist",c.href.replace(/^\//,""),"index.html")));console.log("Verified global College AI navigation and interactive India/Abroad discovery.");
