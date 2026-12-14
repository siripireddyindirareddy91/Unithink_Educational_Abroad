/* Real same-origin API client. Never creates a session or successful result locally. */
(() => {
 document.documentElement.dataset.backendEnabled='true';
 let sessionCache=null;
 async function request(path,options={}){
  const response=await fetch(path,{credentials:'same-origin',...options,headers:{'Content-Type':'application/json',...options.headers}});
  const data=await response.json().catch(()=>({}));if(!response.ok)throw Object.assign(new Error(data.error||'The request could not be completed.'),{status:response.status});return data;
 }
 const status=(form,message,error=false)=>{let el=form.querySelector('[data-backend-status]');if(!el){el=document.createElement('p');el.dataset.backendStatus='';el.setAttribute('role','status');el.setAttribute('aria-live','polite');form.append(el);}el.textContent=message;el.className=error?'backend-error':'backend-success';};
 const U=window.Unithink={request,assessmentRevision:0,session:async()=>{if(U.confirming)await U.confirming;return sessionCache||=(await request('/api/auth/session'));},async logout(){await request('/api/auth/logout',{method:'POST',body:'{}'});sessionCache=null;location.href='/login';}};
 const params=new URLSearchParams(location.search),fragment=new URLSearchParams(location.hash.slice(1));
 if(params.has('token_hash')||fragment.has('refresh_token')){
  const token=params.get('token_hash'),type=params.get('type');params.delete('token_hash');params.delete('type');history.replaceState(null,'',location.pathname+(params.size?'?'+params.toString():''));
  U.confirming=request(token?'/api/auth/confirm':'/api/auth/exchange',{method:'POST',body:JSON.stringify(token?{token_hash:token,type}:{refresh_token:fragment.get('refresh_token')})});U.confirming.catch(()=>{});
 }
 U.isolateAssessment=()=>U.isolationPromise||=(async()=>{
  const data=await U.session();const id=data.user?.id||'signed-out';U.accountId=id;
  const key='ut-career-profile-v1',ownerKey='ut-cp-owner';
  try{const previous=localStorage.getItem(ownerKey),raw=localStorage.getItem(key);
   if(previous!==id){if(raw)localStorage.setItem(previous?'ut-cp-account:'+previous:'ut-cp-unassigned-backup',raw);const own=localStorage.getItem('ut-cp-account:'+id);if(own)localStorage.setItem(key,own);else localStorage.removeItem(key);localStorage.setItem(ownerKey,id);}
   const backup=()=>{const state=localStorage.getItem(key);if(state)localStorage.setItem('ut-cp-account:'+id,state);};window.addEventListener('pagehide',backup);document.addEventListener('visibilitychange',backup);
  }catch{throw Error('Browser storage is unavailable. Enable storage before starting a saved assessment.');}
 })();
 U.prepareAssessment=body=>{
  let state=body.state;try{if(!state)state=JSON.parse(localStorage.getItem('ut-career-profile-v1')||'null');}catch{}
  const consent=document.querySelector('#startForm [name=consent]')?.checked===true||state?.consent===true||body.consent===true;return {...body,...state?{state:{...state,consent}}: {},consent,revision:U.assessmentRevision};
 };
 U.renderAuth=(host,returnTo=location.pathname)=>{
  host.replaceChildren();const form=document.createElement('form');form.className='backend-auth';form.dataset.auth='login';
  form.innerHTML='<h2>Sign in to Unithink</h2><p>Use your email and password. Sign-in does not send an OTP. Your saved assessments and documents stay private to your account.</p><p data-auth-configuration role="status">Checking account registration requirements...</p><label>Email<input type="email" name="email" autocomplete="email" required></label><label>Password<span class="backend-password"><input type="password" name="password" autocomplete="current-password" minlength="1" maxlength="72" required><button type="button" data-show-password aria-label="Show password">Show</button></span></label><label hidden data-signup-name>Your name<input name="name" autocomplete="name" maxlength="120"></label><button class="btn primary" type="submit">Sign in</button><div class="backend-auth-actions"><button type="button" data-auth-mode>Create an account</button><button type="button" data-auth-reset>Forgot password?</button></div>';
  form.dataset.returnTo=returnTo.startsWith('/')&&!returnTo.startsWith('//')?returnTo:'/portal';host.append(form);
  request('/api/auth/options').then(options=>{if(options.recoveryAvailable===false){form.querySelector('[data-auth-reset]').disabled=true;form.querySelector('[data-auth-reset]').textContent='Password recovery: contact support';}form.querySelector('[data-auth-configuration]').textContent=options.emailConfirmationRequired?'New account activation currently requires an email confirmation link. Existing activated accounts can sign in with their password.':'Create an account, then sign in with your email and password. No OTP or confirmation email is required. Passwords must be 12–72 UTF-8 bytes.';}).catch(()=>{form.querySelector('[data-auth-configuration]').textContent='Sign in with your existing email and password. Registration requirements could not be checked.';});
  form.querySelector('[data-show-password]').onclick=event=>{const input=form.elements.password,show=input.type==='password';input.type=show?'text':'password';event.target.textContent=show?'Hide':'Show';event.target.setAttribute('aria-label',show?'Hide password':'Show password');};
  form.setAuthMode=signup=>{form.dataset.auth=signup?'signup':'login';form.querySelector('h2').textContent=signup?'Create your account':'Sign in to Unithink';form.querySelector('[data-signup-name]').hidden=!signup;form.elements.name.required=signup;form.elements.name.disabled=!signup;form.elements.password.minLength=signup?12:1;form.elements.password.autocomplete=signup?'new-password':'current-password';form.querySelector('[type=submit]').textContent=signup?'Create account':'Sign in';form.querySelector('[data-auth-mode]').textContent=signup?'I already have an account':'Create an account';};
  form.setAuthMode(false);form.querySelector('[data-auth-mode]').onclick=()=>form.setAuthMode(form.dataset.auth!=='signup');
  form.querySelector('[data-auth-reset]').onclick=async()=>{try{if(!form.elements.email.validity.valid)throw Error('Enter your email first.');const data=await request('/api/auth/reset',{method:'POST',body:JSON.stringify({email:form.elements.email.value})});status(form,data.message);}catch(error){status(form,error.message,true);}};
 };
 document.addEventListener('submit',async event=>{
  const form=event.target;if(!(form instanceof HTMLFormElement))return;
  if(form.dataset.recovery==='true')return;
  const handled=form.matches('.callback,.checkout,.tl-form,.pe-form,.lk-form,form.guide,[data-refer],.backend-auth')||(form.method.toLowerCase()==='post'&&!form.matches('.doc-up'));
  if(!handled)return;
  event.preventDefault();event.stopImmediatePropagation();if(!form.reportValidity())return;
  const button=form.querySelector('[type=submit],button:not([type=button])');if(button?.disabled)return;if(button)button.disabled=true;status(form,form.matches('.backend-auth')?(form.dataset.auth==='signup'?'Creating your account…':'Signing in…'):'Saving…');
  try{
   const fields=Object.fromEntries(new FormData(form));
   if(form.matches('.backend-auth')){const data=await request('/api/auth/'+form.dataset.auth,{method:'POST',body:JSON.stringify(fields)});if(data.requiresSignIn){form.setAuthMode(false);form.elements.password.value='';form.elements.password.focus();status(form,data.message||'Account created. Sign in with your email and password.');sessionCache=null;return;}if(data.confirmationRequired){status(form,data.message);return;}sessionCache=null;location.href=form.dataset.returnTo||'/portal';return;}
   if(form.matches('.checkout')){
    const auth=await U.session();if(!auth.user)throw Error('Please sign in before making a payment.');
    const slug=form.dataset.package||location.pathname.split('/').pop();const order=await request('/api/create-order',{method:'POST',body:JSON.stringify({package:slug})});
    if(!window.Razorpay)await new Promise((resolve,reject)=>{const s=document.createElement('script');s.src='https://checkout.razorpay.com/v1/checkout.js';s.onload=resolve;s.onerror=()=>reject(Error('Payment checkout could not load.'));document.head.append(s);});
    new window.Razorpay({key:order.key,order_id:order.orderId,amount:order.amount,currency:order.currency,name:'Unithink Education International',description:order.name,handler:async payment=>{try{await request('/api/verify-payment',{method:'POST',body:JSON.stringify(payment)});status(form,'Payment confirmed. Your receipt is available in your portal.');}catch(error){status(form,error.message,true);}},modal:{ondismiss:()=>status(form,'Checkout closed. No payment confirmation was received.')}}).open();return;
   }
   const data=await request(form.matches('[data-refer]')?'/api/partner-refer':'/api/lead',{method:'POST',body:JSON.stringify({...fields,source:location.pathname,consent:form.querySelector('[name=consent]')?.checked||fields.consent})});
   status(form,data.message||`Saved successfully. Reference: ${data.id}`);form.reset();
  }catch(error){status(form,error.message,true);}finally{if(button)button.disabled=false;}
 },true);
 // A cloud save never overwrites another browser's newer revision automatically.
 async function assessmentPanel(){
  const kind=location.pathname==='/tools/career-assessment'?'career-assessment':location.pathname==='/happy-path'?'happy-path':null;if(!kind)return;
  const host=document.querySelector('.quiz,.hp');if(!host)return;
  const panel=document.createElement('aside');panel.className='backend-save';const button=document.createElement('button');button.type='button';button.className='btn ghost';button.textContent='Save answers to my account';const note=document.createElement('p');note.setAttribute('role','status');panel.append(button,note);host.prepend(panel);let revision=0;
  try{const auth=await U.session();if(auth.user){const saved=await request('/api/assessments?kind='+kind);revision=saved.revision;for(const [name,value]of Object.entries(saved.progress?.answers||{})){const inputs=document.getElementsByName(name);for(const input of inputs)if(input instanceof HTMLInputElement&&input.value===value){input.checked=true;input.dispatchEvent(new Event('change',{bubbles:true}));}}if(saved.found)note.textContent='Saved answers restored.';}else note.textContent='Sign in to save and resume on another device.';}catch(error){note.textContent=error.message;}
  button.onclick=async()=>{button.disabled=true;try{const auth=await U.session();if(!auth.user){location.href='/login';return;}const answers=Object.fromEntries(new FormData(host.querySelector('form')));const saved=await request('/api/assessments?kind='+kind,{method:'PUT',body:JSON.stringify({revision,state:{answers}})});revision=saved.revision;note.textContent='Answers saved to your account.';}catch(error){note.textContent=error.message;}finally{button.disabled=false;}};
 }
 async function documents(){if(location.pathname!=='/portal/documents')return;const student=new URLSearchParams(location.search).get('student');const data=await request('/api/my-documents'+(student?'?student='+encodeURIComponent(student):''));const list=document.querySelector('[data-docs]');if(!list)return;list.hidden=false;list.replaceChildren();
  for(const doc of data.documents){const li=document.createElement('li');li.className='doc';const name=document.createElement('b');name.textContent=doc.name;const view=document.createElement('button');view.type='button';view.textContent='Open document';view.onclick=async()=>{try{const signed=await request('/api/document-url?id='+doc.id);location.href=signed.url;}catch(error){view.textContent=error.message;}};li.append(name,view);list.append(li);}
  const li=document.createElement('li');li.className='doc';const form=document.createElement('form');form.className='doc-up';form.innerHTML='<label>Upload a document<input type="file" name="file" accept=".pdf,.jpg,.jpeg,.png" required></label><p>PDF, JPG or PNG, up to 10 MB. Files are private.</p><button type="submit" class="btn primary">Upload document</button>';li.append(form);list.append(li);
  form.onsubmit=async event=>{event.preventDefault();event.stopImmediatePropagation();const file=form.elements.file.files[0];if(!file)return;const button=form.querySelector('button');button.disabled=true;try{const ticket=await request('/api/upload-document',{method:'POST',body:JSON.stringify({name:file.name,type:file.type,size:file.size})});const uploaded=await fetch(ticket.url,{method:'PUT',headers:{'Content-Type':file.type},body:file});if(!uploaded.ok)throw Error('Upload did not complete. Please try again.');await request('/api/upload-document',{method:'POST',body:JSON.stringify({action:'finish',id:ticket.id})});status(form,'Document uploaded.');await documents();}catch(error){status(form,error.message,true);}finally{button.disabled=false;}};
 }
 async function start(){
  if(U.confirming){try{const confirmed=await U.confirming;U.confirming=null;sessionCache=null;if(confirmed.recovery){const host=document.createElement('section');host.className='wrap backend-login';const form=document.createElement('form');form.className='backend-auth';form.dataset.recovery='true';form.innerHTML='<h2>Choose a new password</h2><label>New password<input name="password" type="password" minlength="12" maxlength="128" autocomplete="new-password" required></label><button type="submit" class="btn primary">Update password</button>';host.append(form);document.querySelector('main').prepend(host);form.onsubmit=async event=>{event.preventDefault();event.stopImmediatePropagation();try{const result=await request('/api/auth/password',{method:'POST',body:JSON.stringify({password:form.elements.password.value})});status(form,result.message);location.href='/login';}catch(error){status(form,error.message,true);}};return;}location.href='/portal';return;}catch(error){U.confirming=null;const note=document.createElement('p');note.className='wrap backend-error';note.textContent=error.message;document.querySelector('main').prepend(note);}}
  if(location.pathname==='/login'){const host=document.createElement('section');host.className='wrap backend-login';document.querySelector('main').append(host);U.renderAuth(host,'/portal');}
  for(const el of document.querySelectorAll('.home-preview-form-note,.service-preview-notice,.tool-preview-notice,.portal-review,[data-responsive-preview],.portal-access'))el.hidden=true;
  const auth=await U.session().catch(()=>({user:null}));
  if(auth.user){document.querySelectorAll('[data-account]').forEach(a=>{a.textContent='My account';a.href='/portal';});if(location.pathname==='/portal/documents')documents().catch(error=>{const msg=document.querySelector('[data-msg]');if(msg){msg.hidden=false;msg.textContent=error.message;}});}
  if(!auth.user&&location.pathname==='/portal/documents'){const host=document.querySelector('#clerk-signin');if(host){host.hidden=false;U.renderAuth(host);}}
  if(auth.user&&location.pathname==='/portal'){
   try{const links=await request('/api/guardian-students');if(links.students.length){const section=document.createElement('section');section.className='wrap backend-save';const label=document.createElement('label');label.textContent='Approved student access ';const select=document.createElement('select');const own=document.createElement('option');own.value='';own.textContent='My account';select.append(own);links.students.forEach((link,index)=>{const o=document.createElement('option');o.value=link.student_id;o.textContent='Linked student '+(index+1);select.append(o);});select.value=new URLSearchParams(location.search).get('student')||'';select.onchange=()=>location.href='/portal'+(select.value?'?student='+encodeURIComponent(select.value):'');label.append(select);section.append(label);document.querySelector('.pt-head')?.after(section);const student=select.value;if(student)document.querySelectorAll('a[href="/portal/documents"]').forEach(a=>a.href='/portal/documents?student='+encodeURIComponent(student));}
    const me=await request('/api/me');if(me.role==='admin'){const data=await request('/api/enquiries');const section=document.createElement('section');section.className='wrap backend-save';const title=document.createElement('h2');title.textContent='Saved enquiries';section.append(title);for(const enquiry of data.enquiries){const p=document.createElement('p');p.textContent=[enquiry.name,enquiry.phone,enquiry.email||'',enquiry.source,enquiry.id].join(' · ');section.append(p);}document.querySelector('main').append(section);}
   }catch(error){console.warn('Account panel could not load.');}
  }
  assessmentPanel();
 }
 document.addEventListener('DOMContentLoaded',start,{once:true});
})();
