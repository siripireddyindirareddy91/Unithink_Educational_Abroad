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
