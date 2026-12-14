const crypto=require('node:crypto');
const PACKAGES=Object.freeze({'career-clarity':{name:'Career Clarity Session',amount:413000},'comprehensive-counselling':{name:'Comprehensive Counselling',amount:2950000},'india-admission-guidance':{name:'India Admission Guidance',amount:2950000},'application-admission-support':{name:'Application & Admission Support',amount:5723000}});
class HttpError extends Error{constructor(status,message){super(message);this.status=status;}}
const fail=(status,message)=>{throw new HttpError(status,message)};
const text=(value,max=200)=>typeof value==='string'?value.trim().slice(0,max):'';
const cookies=req=>Object.fromEntries((req.headers.cookie||'').split(';').map(v=>v.trim().split(/=(.*)/s)).filter(v=>v[0]).map(([k,v])=>[k,decodeURIComponent(v||'')]));
function cookieHeaders(session,secure=true){const attrs=`; Path=/; HttpOnly; SameSite=Lax${secure?'; Secure':''}`;return [`ut_access=${encodeURIComponent(session?.access_token||'')}; Max-Age=${session?3600:0}${attrs}`,`ut_refresh=${encodeURIComponent(session?.refresh_token||'')}; Max-Age=${session?2592000:0}${attrs}`];}
function validLead(body){
 const name=text(body.name||body.studentName,120),phone=text(body.phone||body.whatsapp,25),email=text(body.email,254);
 if(name.length<2||!/^\+?[\d ()-]{7,25}$/.test(phone)||phone.replace(/\D/g,'').length<7)fail(400,'Enter your name and a valid phone number.');
 if(email&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))fail(400,'Enter a valid email address.');
 if(![true,'yes','on','true'].includes(body.consent))fail(400,'Your contact consent is required.');
 if(body['bot-field']||body.website)fail(400,'Unable to accept this request.');
 return {name,phone,email:email||null};
}
function validUpload(body){const name=text(body.name||body.filename,160),mime=text(body.type||body.mime),size=Number(body.size);const ext=name.split('.').pop()?.toLowerCase();if(!Number.isInteger(size)||size<1||size>10485760||!({pdf:'application/pdf',jpg:'image/jpeg',jpeg:'image/jpeg',png:'image/png'}[ext]===mime))fail(400,'Use a PDF, JPG or PNG file of 10 MB or less.');return {name,mime,size,ext};}
function signatureValid(order,payment,signature,secret){if(!/^[a-f0-9]{64}$/i.test(signature||''))return false;const expected=crypto.createHmac('sha256',secret).update(`${order}|${payment}`).digest();return crypto.timingSafeEqual(expected,Buffer.from(signature,'hex'));}
function createHandler({env=process.env,fetcher=fetch,applicationAdapters={}}={}){
 const url=env.SUPABASE_URL,key=env.SUPABASE_PUBLISHABLE_KEY;
 const passwordAuth=require('./password-auth.cjs').createPasswordAuth({env,fetcher,fail});
 const buckets=new Map(); // Per-instance abuse protection; provider quotas/RLS remain authoritative.
 async function service(path,{token,method='GET',body,headers={},secret=false}={}){
  if(!url||!key)fail(503,'Account services are not configured yet.');
  const apiKey=secret?env.SUPABASE_SECRET_KEY:key;if(!apiKey)fail(503,'Payment verification storage is not configured yet.');
  const response=passwordAuth.enabled&&path.startsWith('/storage/v1/')?await passwordAuth.storageRaw(path,{token,method,body}):await fetcher(url+path,{method,headers:{apikey:apiKey,...(token?(passwordAuth.enabled&&!secret?{'x-unithink-session':token}:{Authorization:`Bearer ${token}`}):secret&&apiKey.split('.').length===3?{Authorization:`Bearer ${apiKey}`}:{ }),'Content-Type':'application/json',...headers},body:body===undefined?undefined:JSON.stringify(body),signal:AbortSignal.timeout(15000)});
  const data=await response.json().catch(()=>null);
  if(!response.ok){if(path.startsWith('/auth/v1/token')&&response.status===400)fail(401,'Email or password could not be verified.');if(response.status===401||response.status===403)fail(response.status,'Sign in with an account that has access to this resource.');fail(response.status===429?429:502,response.status===429?'Too many requests. Please try again later.':'The service could not complete this request. Please try again.');}
  return data;
 }
 async function bodyOf(req){if(req.body&&typeof req.body==='object'&&!Buffer.isBuffer(req.body)){if(Buffer.byteLength(JSON.stringify(req.body))>600000)fail(413,'Request too large.');return req.body;}let raw=typeof req.body==='string'?req.body:'';if(!raw)for await(const chunk of req){raw+=chunk;if(Buffer.byteLength(raw)>600000)fail(413,'Request too large.');}try{return raw?JSON.parse(raw):{};}catch{fail(400,'Invalid request body.');}}
 return async function handler(req,res){
  res.setHeader('Cache-Control','no-store');res.setHeader('X-Content-Type-Options','nosniff');
  const send=(status,data)=>{res.statusCode=status;res.setHeader('Content-Type','application/json; charset=utf-8');res.end(JSON.stringify(data));};
  try{
   const pathname=new URL(req.url,'https://local.invalid').pathname.replace(/\/$/,'');const method=req.method||'GET';
   const origin=req.headers.origin,host=req.headers.host;
   if(pathname!=='/api/payment-webhook'&&!['GET','HEAD'].includes(method)&&origin&&origin!==`https://${host}`&&origin!==env.APP_URL&&!(env.NODE_ENV==='test'&&origin===`http://${host}`))fail(403,'Request origin is not allowed.');
   if(!['GET','POST','PUT','DELETE'].includes(method))fail(405,'Method not allowed.');
   if(method!=='GET'){
    const ip=text(req.headers['x-real-ip']||req.headers['x-forwarded-for']||'unknown',120),bucket=crypto.createHash('sha256').update(ip+pathname).digest('hex'),now=Date.now();
    let limit=buckets.get(bucket);if(!limit||limit.until<now)limit={count:0,until:now+60000};if(++limit.count>30)fail(429,'Too many requests. Please try again in a minute.');buckets.set(bucket,limit);if(buckets.size>5000)for(const [k,v]of buckets)if(v.until<now)buckets.delete(k);
   }
   if(pathname==='/api/health')return send(200,{database:!!(url&&key),payments:!!(env.RAZORPAY_KEY_ID&&env.RAZORPAY_KEY_SECRET&&env.SUPABASE_SECRET_KEY),emailNotifications:!!(env.RESEND_API_KEY&&env.ENQUIRY_EMAIL),storage:!!(url&&key)});
   if(pathname==='/api/payment-webhook'&&method==='POST'){
    if(!env.RAZORPAY_WEBHOOK_SECRET||!env.SUPABASE_SECRET_KEY)fail(503,'Payment webhook is not configured.');
    let raw='';if(req[Symbol.asyncIterator]){for await(const chunk of req){raw+=chunk;if(Buffer.byteLength(raw)>1000000)fail(413,'Webhook payload too large.');}}else if(typeof req.body==='string')raw=req.body;else if(Buffer.isBuffer(req.body))raw=req.body.toString('utf8');else fail(400,'Raw webhook body is required.');
    const signature=req.headers['x-razorpay-signature'];if(!/^[a-f0-9]{64}$/i.test(signature||''))fail(400,'Invalid webhook signature.');const expected=crypto.createHmac('sha256',env.RAZORPAY_WEBHOOK_SECRET).update(raw).digest();if(!crypto.timingSafeEqual(expected,Buffer.from(signature,'hex')))fail(400,'Invalid webhook signature.');
    let event;try{event=JSON.parse(raw);}catch{fail(400,'Invalid webhook body.');}
    if(event.event!=='payment.captured')return send(200,{ok:true});const payment=event.payload?.payment?.entity;
    if(!/^order_[A-Za-z0-9]+$/.test(payment?.order_id||'')||!/^pay_[A-Za-z0-9]+$/.test(payment?.id||''))fail(400,'Invalid payment reference.');
    const rows=await service('/rest/v1/payment_orders?id=eq.'+payment.order_id,{secret:true});if(!rows.length)return send(200,{ok:true});const order=rows[0];
    if(payment.status!=='captured'||payment.amount!==order.amount||payment.currency!=='INR')fail(400,'Payment details do not match the order.');
    if(order.status!=='paid')await service('/rest/v1/payment_orders?id=eq.'+order.id+'&status=eq.created',{secret:true,method:'PATCH',headers:{Prefer:'return=minimal'},body:{status:'paid',payment_id:payment.id,paid_at:new Date().toISOString()}});
    if(order.package==='career-clarity')await service('/rest/v1/assessment_access?on_conflict=user_id',{secret:true,method:'POST',headers:{Prefer:'resolution=merge-duplicates,return=minimal'},body:{user_id:order.user_id,full_access:true}});
    return send(200,{ok:true});
   }
   let jar=cookies(req),token=jar.ut_access||req.headers.authorization?.replace(/^Bearer /,'');
   if(await passwordAuth.handle({pathname,method,req,res,token,bodyOf,send}))return;
   let ownUser=null;
   async function user(){
    passwordAuth.assertConfigured();
    if(passwordAuth.enabled)return ownUser||=(await passwordAuth.user(token));
    if(!token&&jar.ut_refresh){const session=await service('/auth/v1/token?grant_type=refresh_token',{method:'POST',body:{refresh_token:jar.ut_refresh}});token=session.access_token;res.setHeader('Set-Cookie',cookieHeaders(session,env.NODE_ENV!=='test'));}
    if(!token)fail(401,'Please sign in to continue.');
    try{const verified=await service('/auth/v1/user',{token});const active=await service('/rest/v1/rpc/session_is_active',{token,method:'POST',body:{}});if(!active)fail(401,'Your session has expired. Please sign in again.');return verified;}catch(error){if(error.status===401&&jar.ut_refresh){const session=await service('/auth/v1/token?grant_type=refresh_token',{method:'POST',body:{refresh_token:jar.ut_refresh}});token=session.access_token;res.setHeader('Set-Cookie',cookieHeaders(session,env.NODE_ENV!=='test'));const verified=await service('/auth/v1/user',{token});const active=await service('/rest/v1/rpc/session_is_active',{token,method:'POST',body:{}});if(!active)fail(401,'Your session has expired.');return verified;}throw error;}
   }
   const db=(table,query='',options={})=>service(`/rest/v1/${table}${query}`,{token,...options});
   const applicationContext={pathname,method,req,user,db,service,bodyOf,env,send,fail,adapters:env.NODE_ENV==='test'?applicationAdapters:{},storage:(path,options={})=>service(path,{token,...options}),readObject:path=>passwordAuth.enabled?passwordAuth.storageRaw('/storage/v1/object/authenticated/college-application-documents/'+path,{token}):fetcher(url+'/storage/v1/object/authenticated/college-application-documents/'+path,{headers:{apikey:key,Authorization:'Bearer '+token,Range:'bytes=0-15'},signal:AbortSignal.timeout(15000)})};
   if(await require('./application-documents.cjs').handleDocuments(applicationContext))return;
   if(await require('./application-review.cjs').handleReview(applicationContext))return;
   if(await require('./college-assistant.cjs').handleAssistant({pathname,method,req,user,bodyOf,db,service,send,fail}))return;
   if(await require('./application-tracking.cjs').handleTracking({pathname,method,req,user,bodyOf,db,service,send,fail}))return;
   if(await require('./applications.cjs').handleApplications({pathname,method,req,user,db,service,bodyOf,send,fail}))return;
   if(await require('./college-details.cjs').handleDetails({pathname,method,req,service,send,fail}))return;
   if(await require('./india-colleges.cjs').handleColleges({pathname,method,req,service,send,fail}))return;
   if(await require('./resume-matches.cjs').handleResumeMatches({pathname,method,req,bodyOf,service,send,fail}))return;
   if(await require('./recommendations.cjs').handleRecommendations({pathname,method,req,user,bodyOf,db,service,send,fail}))return;
   if(await require('./college-profile.cjs').handleProfile({pathname,method,user,bodyOf,req,db,send,env,fetcher,fail}))return;
   if(pathname==='/api/auth/options'&&method==='GET'){
    const settings=await service('/auth/v1/settings');
    return send(200,{method:'email-password',emailEnabled:settings.external?.email===true,emailConfirmationRequired:settings.mailer_autoconfirm!==true});
   }
   if(pathname==='/api/auth/signup'&&method==='POST'){
    const b=await bodyOf(req);if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(b.email||'')||typeof b.password!=='string'||b.password.length<12||b.password.length>128)fail(400,'Use a valid email and a password of 12–128 characters.');
    const data=await service('/auth/v1/signup',{method:'POST',body:{email:b.email.toLowerCase(),password:b.password,data:{name:text(b.name,120)}}});
    // A session is accepted only if the identity service actually issued it.
    if(data.access_token)res.setHeader('Set-Cookie',cookieHeaders(data,env.NODE_ENV!=='test'));
    return send(200,{ok:true,confirmationRequired:!data.access_token,message:data.access_token?'Account created.':'Check your email to confirm your account before signing in.'});
   }
   if(pathname==='/api/auth/confirm'&&method==='POST'){
    const b=await bodyOf(req);if(!['email','signup','recovery'].includes(b.type)||typeof b.token_hash!=='string'||b.token_hash.length>300)fail(400,'Invalid confirmation link.');
    const session=await service('/auth/v1/verify',{method:'POST',body:{token_hash:b.token_hash,type:b.type}});if(!session.access_token||!session.user?.id)fail(401,'The confirmation link could not be verified.');
    const headers=cookieHeaders(session,env.NODE_ENV!=='test');
    if(b.type==='recovery'){if(!env.AUTH_FLOW_SECRET)fail(503,'Password recovery is not configured yet.');const sid=JSON.parse(Buffer.from(session.access_token.split('.')[1],'base64url')).session_id;const payload=session.user.id+'.'+sid+'.'+(Date.now()+600000);const signature=crypto.createHmac('sha256',env.AUTH_FLOW_SECRET).update(payload).digest('hex');headers.push('ut_recovery='+payload+'.'+signature+'; Path=/; Max-Age=600; HttpOnly; SameSite=Lax'+(env.NODE_ENV==='test'?'':'; Secure'));}
    res.setHeader('Set-Cookie',headers);return send(200,{ok:true,recovery:b.type==='recovery'});
   }
   if(pathname==='/api/auth/exchange'&&method==='POST'){
    const b=await bodyOf(req);if(typeof b.refresh_token!=='string'||b.refresh_token.length>2000)fail(400,'Invalid sign-in link.');const session=await service('/auth/v1/token?grant_type=refresh_token',{method:'POST',body:{refresh_token:b.refresh_token}});if(!session.access_token)fail(401,'The sign-in link has expired.');res.setHeader('Set-Cookie',cookieHeaders(session,env.NODE_ENV!=='test'));return send(200,{ok:true});
   }
   if(pathname==='/api/auth/login'&&method==='POST'){
    const b=await bodyOf(req);if(typeof b.email!=='string'||typeof b.password!=='string'||b.password.length>128)fail(400,'Enter your email and password.');
    const data=await service('/auth/v1/token?grant_type=password',{method:'POST',body:{email:b.email,password:b.password}});if(!data.access_token||!data.user?.id)fail(401,'Sign-in could not be verified.');res.setHeader('Set-Cookie',cookieHeaders(data,env.NODE_ENV!=='test'));return send(200,{ok:true});
   }
   if(pathname==='/api/auth/logout'&&method==='POST'){if(token)await service('/auth/v1/logout',{token,method:'POST'}).catch(()=>{});res.setHeader('Set-Cookie',cookieHeaders(null,env.NODE_ENV!=='test'));return send(200,{ok:true});}
   if(pathname==='/api/auth/reset'&&method==='POST'){const b=await bodyOf(req);if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(b.email||''))fail(400,'Enter a valid email.');await service('/auth/v1/recover',{method:'POST',body:{email:b.email}});return send(200,{ok:true,message:'If this account exists, a recovery email will be sent.'});}
   if(pathname==='/api/auth/session'&&method==='GET'){try{const u=await user();return send(200,{user:{id:u.id,email:u.email,name:u.user_metadata?.name||''}});}catch(e){if(e.status===401||e.status===403)return send(200,{user:null});throw e;}}
   if(pathname==='/api/auth/token'&&method==='GET'){await user();return send(200,{token});}
   if(pathname==='/api/lead'&&method==='POST'){
    const b=await bodyOf(req),lead=validLead(b),id=crypto.randomUUID();
    const allowed=['interest','role','lang','goal','education','marks','scores','budget','intake','target','message','service','source','refby','referredBy','heard','city'];const details=Object.fromEntries(allowed.filter(k=>b[k]!=null).map(k=>[k,text(String(b[k]),1000)]));
    const owner=(token||jar.ut_refresh)?await user().catch(()=>null):null;
    await db('enquiries','',{method:'POST',headers:{Prefer:'return=minimal'},body:{id,user_id:owner?.id||null,...lead,source:text(b.source||'website',200),details,consent:true}});
    let notified=false;
    if(env.RESEND_API_KEY&&env.ENQUIRY_EMAIL){try{const reply=await fetcher('https://api.resend.com/emails',{method:'POST',headers:{Authorization:`Bearer ${env.RESEND_API_KEY}`,'Content-Type':'application/json'},body:JSON.stringify({from:env.MAIL_FROM,to:env.ENQUIRY_EMAIL,subject:'New Unithink enquiry',text:`Reference: ${id}\n${lead.name}\n${lead.phone}\n${lead.email||''}\n${JSON.stringify(details)}`}),signal:AbortSignal.timeout(10000)});notified=reply.ok;}catch{}}
    return send(201,{ok:true,id,notified,message:'Your enquiry has been saved. Reference: '+id});
   }
   const u=await user();const roleRows=await db('account_roles',`?user_id=eq.${u.id}&select=role`),role=roleRows?.[0]?.role||'student';
   if(pathname==='/api/me'&&method==='GET'){
    const q=new URL(req.url,'https://local.invalid').searchParams;const student=q.get('student')||u.id;if(!/^[a-f0-9-]{36}$/.test(student))fail(400,'Invalid student.');
    if(student!==u.id){const links=await db('guardian_links',`?guardian_id=eq.${u.id}&student_id=eq.${student}`);if(!links.length)fail(403,'This student is not linked to your account.');}
    const records=await db('portal_records',`?user_id=eq.${student}`),payments=await db('payment_orders',`?user_id=eq.${student}&select=package,amount,status,paid_at`),r=records[0]||{};
    return send(200,{found:true,accountId:u.id,role,firstName:student===u.id?text(u.user_metadata?.name||u.email?.split('@')[0],120):'Linked student',advisor:r.advisor||null,counselling:r.counselling||[],sessions:r.sessions||[],cases:r.applications||[],payments:payments.map(p=>({name:PACKAGES[p.package]?.name||p.package,amount:p.amount/100,status:p.status,paidAt:p.paid_at}))});
   }
   if(pathname==='/api/auth/password'&&method==='POST'){
    const b=await bodyOf(req),parts=(jar.ut_recovery||'').split('.');const sid=JSON.parse(Buffer.from(token.split('.')[1],'base64url')).session_id;
    if(parts.length!==4||parts[0]!==u.id||parts[1]!==sid||Number(parts[2])<Date.now()||!env.AUTH_FLOW_SECRET)fail(403,'Open a valid password-recovery email first.');
    const payload=parts.slice(0,3).join('.'),expected=crypto.createHmac('sha256',env.AUTH_FLOW_SECRET).update(payload).digest();if(!/^[a-f0-9]{64}$/.test(parts[3])||!crypto.timingSafeEqual(expected,Buffer.from(parts[3],'hex')))fail(403,'Invalid recovery session.');
    if(typeof b.password!=='string'||b.password.length<12||b.password.length>128)fail(400,'Use a password of 12–128 characters.');
    await service('/auth/v1/user',{token,method:'PUT',body:{password:b.password}});await service('/auth/v1/logout',{token,method:'POST'}).catch(()=>{});res.setHeader('Set-Cookie',[...cookieHeaders(null,env.NODE_ENV!=='test'),'ut_recovery=; Path=/; Max-Age=0; HttpOnly; SameSite=Lax'+(env.NODE_ENV==='test'?'':'; Secure')]);return send(200,{ok:true,message:'Password updated. Please sign in again.'});
   }
   if(pathname==='/api/my-referral')return send(200,{code:role==='partner'?u.id.replaceAll('-','').slice(0,12):null});
   if(pathname==='/api/guardian-students'&&method==='GET')return send(200,{students:await db('guardian_links',`?guardian_id=eq.${u.id}&select=student_id`)});
   if(pathname==='/api/enquiries'&&method==='GET'){if(role!=='admin')fail(403,'Administrator access required.');return send(200,{enquiries:await db('enquiries','?order=created_at.desc&limit=100')});}
   if(pathname==='/api/partner'&&method==='GET'){if(role!=='partner')fail(403,'Referral partner access requires approval.');const rows=await db('referrals',`?partner_id=eq.${u.id}&order=created_at.desc`);return send(200,{found:true,partner:{name:u.user_metadata?.name||'',code:u.id.replaceAll('-','').slice(0,12),active:true},totals:{leads:rows.length,inProgress:rows.length,enrolled:0},students:rows.map(r=>({name:r.name,course:null,stage:'Received',next:'Awaiting counsellor review',status:'progress',lastUpdate:r.created_at}))});}
   if(pathname==='/api/partner-refer'&&method==='POST'){if(role!=='partner')fail(403,'Referral partner access requires approval.');const b=await bodyOf(req),lead=validLead(b);const id=crypto.randomUUID();await db('referrals','',{method:'POST',headers:{Prefer:'return=minimal'},body:{id,partner_id:u.id,name:lead.name,phone:lead.phone,consent:true}});return send(201,{ok:true,id});}
   if(pathname==='/api/career-profile'||pathname==='/api/assessments'){
    const kind=pathname.endsWith('career-profile')?'career-profile':text(new URL(req.url,'https://local.invalid').searchParams.get('kind'));
    if(!['career-profile','career-assessment','happy-path'].includes(kind))fail(400,'Unknown assessment.');
    if(method==='GET'){const rows=await db('assessments',`?user_id=eq.${u.id}&kind=eq.${kind}`);const access=await db('assessment_access',`?user_id=eq.${u.id}`);return send(200,{found:!!rows[0],accessFull:access[0]?.full_access===true,progress:rows[0]?.state||null,revision:rows[0]?.revision||0});}
    if(method==='POST'||method==='PUT'){
     const b=await bodyOf(req);if(b.action==='redeem'){const granted=await service('/rest/v1/rpc/redeem_assessment_code',{token,method:'POST',body:{p_code:text(b.code,80)}});if(!granted)fail(403,'This access code is invalid, expired or already used.');return send(200,{ok:true,accessFull:true});}if(b.action==='resendParent')fail(503,'Guardian email delivery is not configured.');
     const state=b.progress||b.state;if(!state||Array.isArray(state)||typeof state!=='object')fail(400,'Assessment state is required.');
     if(state.minor&&(!state.parentName||!state.parentEmail||!(state.consent===true||b.consent===true||b.consent?.consent===true)))fail(400,'Guardian details and consent are required for an under-18 assessment.');
     if(!Number.isInteger(b.revision)||b.revision<0)fail(400,'A saved revision is required to protect existing answers.');
     const saved=await service('/rest/v1/rpc/save_assessment',{token,method:'POST',body:{p_kind:kind,p_state:state,p_revision:b.revision}});if(!saved?.length)fail(409,'A newer version is saved. Reload it before saving again.');if(b.action==='submit'){const error=new HttpError(503,'Your report is saved in your account. Email delivery is not configured yet.');error.savedRevision=saved[0].revision;throw error;}return send(200,{ok:true,revision:saved[0].revision,progress:saved[0].state});
    }
   }
   if(pathname==='/api/my-documents'&&method==='GET'){const target=new URL(req.url,'https://local.invalid').searchParams.get('student')||u.id;if(!/^[a-f0-9-]{36}$/.test(target))fail(400,'Invalid student.');if(target!==u.id){const links=await db('guardian_links',`?guardian_id=eq.${u.id}&student_id=eq.${target}`);if(!links.length)fail(403,'This student is not linked to your account.');}const docs=await db('documents',`?user_id=eq.${target}&status=eq.uploaded&order=created_at.desc`);return send(200,{found:true,documents:docs});}
   if(pathname==='/api/upload-document'&&method==='POST'){
    const b=await bodyOf(req);
    if(b.action==='finish'){
     if(!/^[a-f0-9-]{36}$/.test(b.id||''))fail(400,'Invalid document.');const rows=await db('documents',`?id=eq.${b.id}&user_id=eq.${u.id}`);if(!rows.length)fail(404,'Document not found.');
     const doc=rows[0];const info=await service('/storage/v1/object/info/student-documents/'+doc.path,{token});if(Number(info.size??info.metadata?.size)!==doc.size)fail(400,'The uploaded file size does not match.');
     const content=passwordAuth.enabled?await passwordAuth.storageRaw('/storage/v1/object/authenticated/student-documents/'+doc.path,{token}):await fetcher(url+'/storage/v1/object/authenticated/student-documents/'+doc.path,{headers:{apikey:key,Authorization:'Bearer '+token,Range:'bytes=0-15'},signal:AbortSignal.timeout(15000)});
     if(!content.ok)fail(400,'The uploaded file could not be checked.');const bytes=Buffer.from(await content.arrayBuffer());
     const type=bytes.subarray(0,5).toString()==='%PDF-'?'application/pdf':bytes.subarray(0,8).equals(Buffer.from([137,80,78,71,13,10,26,10]))?'image/png':bytes[0]===255&&bytes[1]===216&&bytes[2]===255?'image/jpeg':null;
     if(type!==doc.mime)fail(400,'The file contents do not match its declared type.');
     await db('documents',`?id=eq.${doc.id}&user_id=eq.${u.id}`,{method:'PATCH',body:{status:'uploaded'},headers:{Prefer:'return=minimal'}});return send(200,{ok:true,id:doc.id});
    }
    const v=validUpload(b),id=crypto.randomUUID(),path=`${u.id}/${id}.${v.ext}`;
    await db('documents','',{method:'POST',headers:{Prefer:'return=minimal'},body:{id,user_id:u.id,name:v.name,path,mime:v.mime,size:v.size}});
    const signed=await service('/storage/v1/object/upload/sign/student-documents/'+path,{token,method:'POST',body:{upsert:false}});
    return send(200,{ok:true,id,path,url:url+'/storage/v1'+signed.url,token:signed.token});
   }
   if(pathname==='/api/document-url'&&method==='GET'){
    const id=new URL(req.url,'https://local.invalid').searchParams.get('id');if(!/^[a-f0-9-]{36}$/.test(id||''))fail(400,'Invalid document.');const rows=await db('documents',`?id=eq.${id}&status=eq.uploaded`);if(!rows.length)fail(404,'Document not found.');const signed=await service('/storage/v1/object/sign/student-documents/'+rows[0].path,{token,method:'POST',body:{expiresIn:60}});return send(200,{url:url+'/storage/v1'+signed.signedURL});
   }
   if(pathname==='/api/create-order'&&method==='POST'){
    if(!env.RAZORPAY_KEY_ID||!env.RAZORPAY_KEY_SECRET||!env.SUPABASE_SECRET_KEY)fail(503,'Payments are not enabled yet. Please request a consultation.');
    const b=await bodyOf(req),code=text(b.package||b.slug||b.service),plan=PACKAGES[code];if(!plan)fail(400,'Choose a published fixed-price package.');
    const reply=await fetcher('https://api.razorpay.com/v1/orders',{method:'POST',headers:{Authorization:'Basic '+Buffer.from(env.RAZORPAY_KEY_ID+':'+env.RAZORPAY_KEY_SECRET).toString('base64'),'Content-Type':'application/json'},body:JSON.stringify({amount:plan.amount,currency:'INR',receipt:crypto.randomUUID(),notes:{user_id:u.id,package:code}}),signal:AbortSignal.timeout(15000)});const order=await reply.json();if(!reply.ok||order.amount!==plan.amount||order.currency!=='INR')fail(502,'Payment provider could not create your order.');
    await db('payment_orders','',{method:'POST',headers:{Prefer:'return=minimal'},body:{id:order.id,user_id:u.id,package:code,amount:plan.amount,currency:'INR'}});return send(200,{ok:true,key:env.RAZORPAY_KEY_ID,orderId:order.id,amount:plan.amount,currency:'INR',name:plan.name});
   }
   if(pathname==='/api/verify-payment'&&method==='POST'){
    if(!env.RAZORPAY_KEY_SECRET||!env.SUPABASE_SECRET_KEY)fail(503,'Payment verification is not enabled yet.');
    const b=await bodyOf(req),orderId=b.razorpay_order_id,paymentId=b.razorpay_payment_id;if(!/^order_[A-Za-z0-9]+$/.test(orderId||'')||!/^pay_[A-Za-z0-9]+$/.test(paymentId||''))fail(400,'Invalid payment reference.');
    const rows=await db('payment_orders',`?id=eq.${orderId}&user_id=eq.${u.id}`);if(!rows.length)fail(404,'Order not found.');if(!signatureValid(orderId,paymentId,b.razorpay_signature,env.RAZORPAY_KEY_SECRET))fail(400,'Payment signature could not be verified.');
    const reply=await fetcher('https://api.razorpay.com/v1/payments/'+paymentId,{headers:{Authorization:'Basic '+Buffer.from(env.RAZORPAY_KEY_ID+':'+env.RAZORPAY_KEY_SECRET).toString('base64')},signal:AbortSignal.timeout(15000)});const payment=await reply.json();if(!reply.ok||payment.order_id!==orderId||payment.amount!==rows[0].amount||payment.currency!=='INR'||payment.status!=='captured')fail(409,'Payment is not confirmed as captured. Please check again shortly.');
    if(rows[0].status!=='paid')await service(`/rest/v1/payment_orders?id=eq.${orderId}&user_id=eq.${u.id}&status=eq.created`,{secret:true,method:'PATCH',headers:{Prefer:'return=minimal'},body:{status:'paid',payment_id:paymentId,paid_at:new Date().toISOString()}});if(rows[0].package==='career-clarity')await service('/rest/v1/assessment_access?on_conflict=user_id',{secret:true,method:'POST',headers:{Prefer:'resolution=merge-duplicates,return=minimal'},body:{user_id:u.id,full_access:true}});return send(200,{ok:true,orderId});
   }
   fail(404,'API route not found.');
  }catch(error){send(error.status||500,{ok:false,error:error.status?error.message:'The request could not be completed. Please try again.',...(error.savedRevision?{revision:error.savedRevision,saved:true}:{})});}
 };
}
module.exports={createHandler,PACKAGES,validLead,validUpload,signatureValid,cookieHeaders,HttpError};
