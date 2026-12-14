const VALID_TOKEN=/^[a-f0-9]{64}$/;
const UUID=/^[a-f0-9-]{36}$/;
function ownCookies(token,secure=true){const attributes='; Path=/; HttpOnly; SameSite=Lax'+(secure?'; Secure':'');return ['ut_access='+(token||'')+'; Max-Age='+(token?604800:0)+attributes,'ut_refresh=; Max-Age=0'+attributes];}
function createPasswordAuth({env,fetcher,fail}){
 const enabled=env.UNITHINK_AUTH_PROVIDER==='password';
 const legacyAllowed=env.UNITHINK_AUTH_PROVIDER==='legacy-supabase'||env.NODE_ENV!=='production';
 function assertConfigured(){if(!enabled&&!legacyAllowed)fail(503,'The account provider is not configured.');}
 async function raw(data){if(!env.SUPABASE_URL||!env.SUPABASE_PUBLISHABLE_KEY)fail(503,'Account storage is not configured.');return fetcher(env.SUPABASE_URL+'/functions/v1/unithink-accounts',{method:'POST',headers:{apikey:env.SUPABASE_PUBLISHABLE_KEY,Authorization:'Bearer '+(env.SUPABASE_EDGE_API_KEY||env.SUPABASE_PUBLISHABLE_KEY),'Content-Type':'application/json'},body:JSON.stringify(data),signal:AbortSignal.timeout(20000)});}
 async function gateway(data){const r=await raw(data),body=await r.json().catch(()=>null);if(!r.ok)fail([400,401,403,404,409,413,429].includes(r.status)?r.status:503,body?.error||'Account service unavailable.');if(!body)fail(503,'The account response could not be verified.');return body;}
 const recovery=require('./password-recovery.cjs').createRecovery({env,gateway,fetcher,fail,ownCookies});
 async function user(token){if(!VALID_TOKEN.test(token||''))fail(401,'Please sign in to continue.');const data=await gateway({action:'session',token});if(!UUID.test(data.user?.id||''))fail(401,'The account session could not be verified.');return data.user;}
 async function handle({pathname,method,req,res,token,bodyOf,send}){
  if(pathname.startsWith('/api/auth/'))assertConfigured();
  if(!enabled||!pathname.startsWith('/api/auth/'))return false;
  if(await recovery.handle({pathname,method,req,res,bodyOf,send}))return true;
  if(pathname==='/api/auth/options'&&method==='GET'){send(200,{provider:'unithink-password',method:'email-password',emailEnabled:true,emailConfirmationRequired:false,registrationRequiresSignIn:true,recoveryAvailable:recovery.configured});return true;}
  if(pathname==='/api/auth/signup'&&method==='POST'){
   const b=await bodyOf(req);if(typeof b.name!=='string'||b.name.trim().length<2||b.name.trim().length>120||typeof b.email!=='string'||!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(b.email.trim())||typeof b.password!=='string'||b.password.length<12||Buffer.byteLength(b.password,'utf8')>72||/[\x00-\x1f]/.test(b.password))fail(400,'Enter your name, a valid email, and a password of 12–72 UTF-8 bytes.');
   const result=await gateway({action:'signup',email:b.email.trim().toLowerCase(),name:b.name.trim(),password:b.password});
   if(result.ok!==true||result.requiresSignIn!==true)fail(503,'Account creation could not be verified.');
   send(201,{ok:true,requiresSignIn:true,confirmationRequired:false,message:'Account created. Sign in with your email and password.'});return true;
  }
  if(pathname==='/api/auth/login'&&method==='POST'){
   const b=await bodyOf(req);if(typeof b.email!=='string'||typeof b.password!=='string'||Buffer.byteLength(b.password)>72||!b.password.length)fail(400,'Enter your email and password.');
   const result=await gateway({action:'login',email:b.email.trim().toLowerCase(),password:b.password});
   if(result.ok!==true||!VALID_TOKEN.test(result.token||'')||!UUID.test(result.user?.id||''))fail(401,'Sign-in could not be verified.');
   res.setHeader('Set-Cookie',ownCookies(result.token,env.NODE_ENV!=='test'));send(200,{ok:true});return true;
  }
  if(pathname==='/api/auth/logout'&&method==='POST'){try{if(VALID_TOKEN.test(token||''))await gateway({action:'logout',token});}catch(e){if(e.status!==401)throw e;}finally{res.setHeader('Set-Cookie',ownCookies(null,env.NODE_ENV!=='test'));}send(200,{ok:true});return true;}
  if(pathname==='/api/auth/session'&&method==='GET'){let u=null;if(token)try{u=await user(token);}catch(e){if(e.status!==401&&e.status!==403)throw e;}send(200,{user:u?{id:u.id,email:u.email,name:u.user_metadata?.name||''}:null});return true;}
  if(pathname==='/api/auth/token'&&method==='GET'){await user(token);send(200,{token});return true;}
  fail(410,'This sign-in method is no longer used. Sign in with your Unithink email and password.');
 }
 return {enabled,user,handle,assertConfigured,storageRaw:(path,{token,method='GET',body}={})=>raw({action:'storage',token,path,method,body})};
}
module.exports={createPasswordAuth,ownCookies};
