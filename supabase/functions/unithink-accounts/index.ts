// Own email/password authentication. No calls to Supabase Auth /auth/v1.
const respond=(status:number,data:unknown)=>new Response(JSON.stringify(data),{status,headers:{'Content-Type':'application/json','Cache-Control':'no-store'}});
const uuid=/^[a-f0-9-]{36}$/;
const email=(s:unknown)=>typeof s==='string'&&s.length<=254&&/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(s);
const hex=(b:ArrayBuffer)=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
Deno.serve(async(req:Request)=>{
 if(req.method!=='POST')return respond(405,{error:'Use POST.'});
 const base=Deno.env.get('SUPABASE_URL')||'',secret=Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')||'';
 if(!base||!secret)return respond(503,{error:'Account storage is unavailable.'});
 const headers={apikey:secret,Authorization:'Bearer '+secret,'Content-Type':'application/json'};
 async function rpc(name:string,body:unknown){const r=await fetch(base+'/rest/v1/rpc/'+name,{method:'POST',headers,body:JSON.stringify(body)});if(!r.ok)throw Error('Account storage request failed.');return r.json();}
 try{
  const raw=await req.text();if(raw.length>12000)return respond(413,{error:'Request too large.'});let b;try{b=JSON.parse(raw);}catch{return respond(400,{error:'Invalid JSON.'});}if(!b||typeof b!=='object'||Array.isArray(b))return respond(400,{error:'Invalid request.'});
  if(b.action==='recovery-start'){
   if(!email(b.email)||!/^([a-f0-9]{64})$/.test(b.digest||'')||!/^([a-f0-9]{64})$/.test(b.clientHash||''))return respond(400,{error:'Invalid recovery request.'});
   const result=await rpc('ut_recovery_start',{p_key:b.key,p_email:b.email.trim().toLowerCase(),p_hash:b.digest,p_client:b.clientHash});
   if(!result?.ok)return respond(result?.code==='rate'?429:403,{error:result?.code==='rate'?'Too many reset requests. Try again later.':'Recovery request could not be verified.'});
   return respond(200,result);
  }
  if(b.action==='recovery-delivery'){
   const ok=await rpc('ut_recovery_delivery',{p_key:b.key,p_hash:b.digest,p_state:b.state,p_reference:b.reference||null});return respond(ok?200:403,{ok:!!ok});
  }
  if(b.action==='recovery-complete'){
   if(!/^[a-f0-9]{64}$/.test(b.recoveryToken||'')||typeof b.password!=='string'||b.password.length<12||new TextEncoder().encode(b.password).length>72||/[\x00-\x1f]/.test(b.password))return respond(400,{error:'Invalid reset link or password.'});
   const ok=await rpc('ut_recovery_finish',{p_token:b.recoveryToken,p_password:b.password});return respond(ok?200:400,{ok:!!ok,...ok?{}:{error:'Reset link is invalid, expired or already used.'}});
  }
  if(b.action==='signup'){
   if(!email(b.email)||typeof b.name!=='string'||b.name.trim().length<2||b.name.trim().length>120||typeof b.password!=='string'||b.password.length<12||new TextEncoder().encode(b.password).length>72||/[\x00-\x1f]/.test(b.password))return respond(400,{error:'Enter your name, a valid email, and a password of 12–72 UTF-8 bytes.'});
   const peer=req.headers.get('x-real-ip')||req.headers.get('x-forwarded-for')?.split(',').at(-1)?.trim()||'unknown';
   const client=hex(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(secret+':registration:'+peer)));
   const result=await rpc('ut_password_register',{p_email:b.email.trim().toLowerCase(),p_name:b.name.trim(),p_password:b.password,p_client_key:client});
   if(!result?.ok)return respond(result?.code==='rate'?429:result?.code==='invalid'?400:409,{error:result?.code==='rate'?'Too many account requests. Try again later.':'Account could not be created. If you already have an account, sign in.'});
   return respond(201,{ok:true,requiresSignIn:true,confirmationRequired:false,message:'Account created. Sign in with your email and password.'});
  }
  if(b.action==='login'){
   if(!email(b.email)||typeof b.password!=='string'||!b.password.length||new TextEncoder().encode(b.password).length>72||/[\x00-\x1f]/.test(b.password))return respond(400,{error:'Enter your email and password.'});
   const token=hex(crypto.getRandomValues(new Uint8Array(32)).buffer);
   const user=await rpc('ut_password_login',{p_email:b.email.trim().toLowerCase(),p_password:b.password,p_token:token});
   if(!user?.id)return respond(401,{error:'Email or password could not be verified. After repeated failures, wait 15 minutes before retrying.'});
   return respond(200,{ok:true,user,token});
  }
  if(!/^[a-f0-9]{64}$/.test(b.token||''))return respond(401,{error:'Please sign in to continue.'});
  const user=await rpc('ut_password_session',{p_token:b.token});
  if(!user?.id)return respond(401,{error:'Your session expired. Please sign in again.'});
  if(b.action==='session')return respond(200,{user});
  if(b.action==='logout'){await rpc('ut_password_logout',{p_token:b.token});return respond(200,{ok:true});}
  if(b.action!=='storage')return respond(400,{error:'Unsupported account action.'});
  // Admin storage credentials stay in this function. Every object operation
  // requires an active own session, a record, and an exact approved owner path.
  let bucket:string,path:string,operation:string;const method=b.method||'GET';
  const match=String(b.path||'').match(/^\/storage\/v1\/object\/(upload\/sign|sign|info|authenticated)\/(student-documents|college-application-documents)\/([a-f0-9-]{36}\/[a-f0-9-]{36}\.(?:pdf|png|jpg|jpeg))$/);
  if(match){[,operation,bucket,path]=match;if(!((['upload/sign','sign'].includes(operation)&&method==='POST')||(['info','authenticated'].includes(operation)&&method==='GET')))return respond(405,{error:'Unsupported storage operation.'});}
  else{const deletion=String(b.path||'').match(/^\/storage\/v1\/object\/(student-documents|college-application-documents)$/);if(!deletion||method!=='DELETE'||!Array.isArray(b.body?.prefixes)||b.body.prefixes.length!==1)return respond(400,{error:'Invalid private file request.'});bucket=deletion[1];path=b.body.prefixes[0];operation='delete';}
  if(!/^[a-f0-9-]{36}\/[a-f0-9-]{36}\.(pdf|png|jpg|jpeg)$/.test(path))return respond(400,{error:'Invalid object path.'});
  const owner=path.split('/')[0];if(!uuid.test(owner))return respond(400,{error:'Invalid owner.'});
  if(owner!==user.id){
   if(bucket!=='student-documents'||!['sign','info','authenticated'].includes(operation))return respond(403,{error:'This document is not accessible.'});
   const r=await fetch(base+'/rest/v1/guardian_links?guardian_id=eq.'+user.id+'&student_id=eq.'+owner,{headers});const links=await r.json();if(!r.ok||!Array.isArray(links)||links.length!==1)return respond(403,{error:'Student access is not approved.'});
  }
  const table=bucket==='student-documents'?'documents':'college_application_documents';
  const lookup=await fetch(base+'/rest/v1/'+table+'?user_id=eq.'+owner+'&path=eq.'+encodeURIComponent(path)+'&select=id,status',{headers});const rows=await lookup.json();
  if(!lookup.ok||!Array.isArray(rows)||rows.length!==1||operation==='sign'&&rows[0].status!=='uploaded')return respond(404,{error:'Private document unavailable.'});
  const body=operation==='upload/sign'?{upsert:false}:operation==='sign'?{expiresIn:60}:operation==='delete'?{prefixes:[path]}:undefined;
  const result=await fetch(base+b.path,{method,headers:{...headers,...(operation==='authenticated'?{Range:'bytes=0-15'}:{})},body:body===undefined?undefined:JSON.stringify(body)});
  if(!result.ok)return respond(result.status,{error:'Private storage could not complete this request.'});
  return new Response(result.body,{status:result.status,headers:{'Content-Type':result.headers.get('Content-Type')||'application/octet-stream','Cache-Control':'no-store'}});
 }catch{return respond(503,{error:'The account service could not complete this request. Try again later.'});}
});
