const crypto=require('node:crypto');
const TOKEN=/^[a-f0-9]{64}$/;
const MESSAGE='Request received. If an eligible account matches, check your inbox and spam for a reset link. If no message arrives, retry in a few minutes.';
function createRecovery({env,gateway,fetcher,fail,ownCookies}){
 const configured=!!(env.RESEND_API_KEY&&env.MAIL_FROM&&env.RECOVERY_SERVER_SECRET?.length>=32&&env.APP_URL);
 async function handle({pathname,method,req,res,bodyOf,send}){
  if(!['/api/auth/reset','/api/auth/password'].includes(pathname))return false;
  if(method!=='POST')fail(405,'Use POST.');const b=await bodyOf(req);
  if(pathname==='/api/auth/password'){
   if(!TOKEN.test(b.recoveryToken||'')||typeof b.password!=='string'||b.password.length<12||Buffer.byteLength(b.password)>72||/[\x00-\x1f]/.test(b.password))fail(400,'Use a valid reset link and a password of at least 12 characters (maximum 72 UTF-8 bytes).');
   const result=await gateway({action:'recovery-complete',recoveryToken:b.recoveryToken,password:b.password});
   if(result.ok!==true)fail(400,'This reset link is invalid, expired or already used. Request a new link.');
   res.setHeader('Set-Cookie',ownCookies(null,env.NODE_ENV!=='test'));send(200,{ok:true,requiresSignIn:true,message:'Password updated. All previous sessions are signed out. Sign in with your new password.'});return true;
  }
  if(!configured)fail(503,'Reset email delivery is temporarily unavailable. Please try again later.');
  if(typeof b.email!=='string'||b.email.length>254||!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(b.email.trim()))fail(400,'Enter a valid email address.');
  let destination;try{destination=new URL('/login',env.APP_URL);if(destination.protocol!=='https:'||destination.username||destination.password)throw Error();}catch{fail(503,'Reset email delivery is temporarily unavailable.');}
  const began=Date.now(),token=crypto.randomBytes(32).toString('hex'),digest=crypto.createHash('sha256').update(token).digest('hex');
  const peer=req.headers['x-real-ip']||req.headers['x-forwarded-for']||'unknown';const clientHash=crypto.createHmac('sha256',env.RECOVERY_SERVER_SECRET).update(String(peer)).digest('hex');
  const started=await gateway({action:'recovery-start',key:env.RECOVERY_SERVER_SECRET,email:b.email.trim().toLowerCase(),digest,clientHash});
  if(started.ok!==true)fail(503,'Password recovery is temporarily unavailable.');
  if(started.eligible){
   destination.hash='reset='+token;let accepted=false,reference=null;
   try{const response=await fetcher('https://api.resend.com/emails',{method:'POST',headers:{Authorization:'Bearer '+env.RESEND_API_KEY,'Content-Type':'application/json','Idempotency-Key':'ut-reset-'+digest},body:JSON.stringify({from:env.MAIL_FROM,to:[b.email.trim().toLowerCase()],subject:'Reset your Unithink password',text:'A password reset was requested for your Unithink account.\n\n'+destination.href+'\n\nThis link expires in 20 minutes and works once. If you did not request this, ignore this message.\n\nUnithink Education International'}),signal:AbortSignal.timeout(12000)});const payload=await response.json().catch(()=>null);accepted=response.ok&&typeof payload?.id==='string';reference=accepted?payload.id:null;}catch{}
   try{await gateway({action:'recovery-delivery',key:env.RECOVERY_SERVER_SECRET,digest,state:accepted?'accepted':'failed',reference});}catch{console.error('Password recovery delivery audit unavailable.');}
   if(!accepted)console.error('Password recovery email delivery failed; no delivery success is claimed.');
  }
  if(env.NODE_ENV!=='test')await new Promise(resolve=>setTimeout(resolve,Math.max(0,1500+crypto.randomInt(150)-Date.now()+began)));
  send(202,{ok:true,message:MESSAGE});return true;
 }
 return {configured,handle};
}
module.exports={createRecovery,MESSAGE};
