/* Uses isolated, synthetic accounts in the dedicated project. Never prints credentials. */
const fs=require('node:fs');const assert=require('node:assert/strict');const crypto=require('node:crypto');
const {createHandler}=require('./server.cjs');
const {env,accounts}=JSON.parse(fs.readFileSync(__dirname+'/.qa-credentials.json','utf8').replace(/^\uFEFF/,''));
const handler=createHandler({env});const results=[];
async function call(path,method='GET',body,cookie){const res={headers:{},setHeader(k,v){this.headers[k.toLowerCase()]=v},end(v){this.data=JSON.parse(v)}};await handler({url:path,method,body,headers:{host:'unithink-education-stitch.vercel.app',...(cookie?{cookie}:{})}},res);return res;}
function check(label,condition){assert.ok(condition,label);results.push({check:label,status:'PASS'});console.log('PASS '+label)}
(async()=>{
 const sessions=[];for(const account of accounts){const r=await call('/api/auth/login','POST',{email:account.email,password:account.password});check('Real identity-provider login for isolated account '+(sessions.length+1),r.statusCode===200);sessions.push(r.headers['set-cookie'].map(c=>c.split(';')[0]).join('; '));}
 const [a,b]=sessions;const own=await call('/api/auth/session','GET',null,a);check('Session is verified against identity provider',own.data.user.id===accounts[0].id);
 const lead=await call('/api/lead','POST',{name:'Synthetic QA enquiry',phone:'9000000000',consent:true,source:'backend-qa'});check('Public consented form is persisted',lead.statusCode===201&&!!lead.data.id);
 const old=await call('/api/assessments?kind=career-assessment','GET',null,a);const save=await call('/api/assessments?kind=career-assessment','PUT',{revision:old.data.revision,state:{answers:{q0:'2'},qa:true}},a);check('Assessment saves with a real database revision',save.statusCode===200&&save.data.revision>old.data.revision);
 const resume=await call('/api/assessments?kind=career-assessment','GET',null,a);check('Assessment resumes exact saved answer',resume.data.progress.answers.q0==='2');
 const stale=await call('/api/assessments?kind=career-assessment','PUT',{revision:old.data.revision,state:{answers:{q0:'0'}}},a);check('Stale save cannot overwrite newer answers',stale.statusCode===409);
 const other=await call('/api/assessments?kind=career-assessment','GET',null,b);check('Second account cannot see first account answers',!other.data.found);
 const unlinked=await call('/api/me?student='+accounts[0].id,'GET',null,b);check('Unlinked parent/account is denied student data',unlinked.statusCode===403);
 const partner=await call('/api/partner','GET',null,a);check('Student cannot access partner data',partner.statusCode===403);
 const file=Buffer.from('%PDF-1.4\n% Synthetic QA document\n%%EOF\n');const ticket=await call('/api/upload-document','POST',{name:'qa.pdf',type:'application/pdf',size:file.length},a);check('Private upload ticket requires authenticated owner',ticket.statusCode===200&&!!ticket.data.url);
 const uploaded=await fetch(ticket.data.url,{method:'PUT',headers:{'Content-Type':'application/pdf'},body:file});check('File uploaded through actual private storage',uploaded.ok);
 const finish=await call('/api/upload-document','POST',{action:'finish',id:ticket.data.id},a);check('Uploaded file is confirmed by storage metadata',finish.statusCode===200);
 const ownDoc=await call('/api/document-url?id='+ticket.data.id,'GET',null,a);check('Owner receives expiring private download URL',ownDoc.statusCode===200&&ownDoc.data.url.includes('token='));
 const foreign=await call('/api/document-url?id='+ticket.data.id,'GET',null,b);check('Another account cannot get private document URL',foreign.statusCode===404);
 const tokenB=(await call('/api/auth/token','GET',null,b)).data.token;
 const headers={apikey:env.SUPABASE_PUBLISHABLE_KEY,Authorization:'Bearer '+tokenB,'Content-Type':'application/json'};
 const hidden=await fetch(env.SUPABASE_URL+'/rest/v1/assessments?user_id=eq.'+accounts[0].id,{headers});check('Database RLS hides another account even through direct REST',hidden.ok&&(await hidden.json()).length===0);
 const forbidden=await fetch(env.SUPABASE_URL+'/rest/v1/assessments',{method:'POST',headers,body:JSON.stringify({user_id:accounts[0].id,kind:'happy-path',state:{},revision:1})});check('Database RLS blocks forged assessment ownership',[401,403].includes(forbidden.status));
 const roles=await fetch(env.SUPABASE_URL+'/rest/v1/account_roles',{method:'POST',headers,body:JSON.stringify({user_id:accounts[1].id,role:'admin'})});check('Client cannot grant itself administrator access',[401,403].includes(roles.status));
 const anonymous=await fetch(env.SUPABASE_URL+'/rest/v1/enquiries?select=id',{headers:{apikey:env.SUPABASE_PUBLISHABLE_KEY}});check('Anonymous direct REST cannot read enquiries',[401,403].includes(anonymous.status));
 const pay=await call('/api/create-order','POST',{package:'career-clarity',amount:1},a);check('No payment success without configured Razorpay credentials',pay.statusCode===503);
 const logout=await call('/api/auth/logout','POST',{},a);check('Logout expires browser cookies',logout.statusCode===200&&logout.headers['set-cookie'].every(c=>c.includes('Max-Age=0')));
 const replay=await call('/api/me','GET',null,a);console.log('Logout replay response:',replay.statusCode);check('Logged-out session cannot be replayed',[401,403].includes(replay.statusCode));
 fs.writeFileSync(__dirname+'/../qa/backend-live-results.json',JSON.stringify({project:'unithink-education',syntheticAccounts:true,results,fixtureEnquiryId:lead.data.id,fixtureDocumentId:ticket.data.id},null,2)+'\n');
})().catch(error=>{console.error('Live verification failed:',error.message);process.exitCode=1});
