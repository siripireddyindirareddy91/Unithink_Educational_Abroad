/* Contract tests for captured public scripts, not proof of real server authorization. */
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const root=path.join(__dirname,'../references/portals');
const modules=path.join(root,'modules');
function source(kind){
 if(kind==='partner')return [...fs.readFileSync(path.join(root,'partner.html'),'utf8').matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/g)].map(x=>x[1]).find(x=>x.includes('data-cfg')&&x.includes('partner-refer'));
 return fs.readFileSync(path.join(modules,fs.readdirSync(modules).find(x=>x.startsWith(kind+'.astro_'))),'utf8');
}
async function run(kind,scenario){
 const nodes=new Map(),calls=[],mounts=[];
 const node=selector=>{if(!nodes.has(selector))nodes.set(selector,{hidden:true,textContent:'',innerHTML:'',dataset:{},addEventListener(){},querySelector(){return node(selector+' child');},querySelectorAll(){return [];},setAttribute(){}});return nodes.get(selector);};
 node('[data-cfg]').dataset={pk:scenario==='demo'?'':'test-client-configuration',actions:'{"ENQUIRY":[]}'};
 const Clerk={user:scenario==='signedout'?null:{id:'test-account'},session:{getToken:async()=> 'test-session-token'},load:async()=>{},mountSignIn:(el,options)=>mounts.push(options),mountUserButton:()=>{}};
 const context={document:{querySelector:node,createElement:()=>({setAttribute(){}}),head:{appendChild:el=>queueMicrotask(()=>el.onload?.())}},window:{Clerk},fetch:async(url,options)=>{
  calls.push({url,options});if(scenario==='network')throw Error('offline');
  return {ok:scenario!=='denied',json:async()=>scenario==='denied'?{error:'Access denied'}:{found:false}};
 },localStorage:{getItem(){throw Error('must not access cached account data');}},console,URL,Date,JSON,Number,String,Math,Promise,FormData:class{}};
 vm.runInNewContext(source(kind),context,{timeout:1000});
 for(let i=0;i<20;i++)await new Promise(resolve=>setImmediate(resolve));
 return {nodes,calls,mounts,node,context};
}
for(const [name,file,expected] of [
 ['no selection',null,'Choose a file first.'],
 ['unsupported extension',{name:'test.exe',type:'application/octet-stream',size:1},'Only PDF, JPG or PNG files.'],
 ['mismatched MIME',{name:'test.pdf',type:'image/png',size:1},'Only PDF, JPG or PNG files.'],
 ['above 10 MB',{name:'test.pdf',type:'application/pdf',size:10485761},'Files must be 10 MB or smaller.'],
 ['exactly 10 MB',{name:'test.pdf',type:'application/pdf',size:10485760},'Demo mode: nothing was uploaded.'],
 ['accepted PNG',{name:'test.png',type:'image/png',size:100},'Demo mode: nothing was uploaded.']
])test('original document validation: '+name,async()=>{
 const r=await run('documents','demo');
 const message={textContent:'',classList:{toggle(){}}},button={disabled:false};
 const form={querySelector:s=>s==='.doc-msg'?message:button,elements:{namedItem:s=>s==='f'?{files:file?[file]:[]}:{value:''}}};
 await r.context.p(form);assert.equal(message.textContent,expected);assert.equal(r.calls.length,0);assert.equal(button.disabled,false);
});
const routes={portal:'/portal',documents:'/portal/documents',partner:'/partner'};
const endpoints={portal:'/api/me',documents:'/api/my-documents',partner:'/api/partner'};
for(const kind of Object.keys(routes)){
 test(kind+': signed-out access mounts original sign-in, no data request or demo fallback',async()=>{
  const r=await run(kind,'signedout');assert.equal(r.calls.length,0);assert.equal(r.mounts.length,1);assert.equal(r.mounts[0].forceRedirectUrl,routes[kind]);assert.equal(r.node('[data-demo]').hidden,true);assert.equal(r.node('[data-dash]').hidden,true);assert.equal(r.node('[data-docs]').hidden,true);
 });
 for(const scenario of ['denied','notfound','network'])test(kind+': '+scenario+' leaves private content hidden',async()=>{
  const r=await run(kind,scenario);assert.equal(r.calls.length,1);assert.equal(r.calls[0].url,endpoints[kind]);assert.equal(r.calls[0].options.headers.Authorization,'Bearer test-session-token');assert.equal(r.node('[data-dash]').hidden,true);assert.equal(r.node('[data-docs]').hidden,true);assert.equal(r.node('[data-demo]').hidden,true);assert.equal(r.node('[data-msg]').hidden,false);assert.ok(r.node('[data-msg]').textContent.length>0);assert.equal(r.mounts.length,0);
 });
}
