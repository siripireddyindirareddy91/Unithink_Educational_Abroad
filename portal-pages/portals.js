/* Additive UI only: original Clerk, authorization and data scripts stay authoritative. */
(() => {
 const local=!['unithink.in','www.unithink.in'].includes(location.hostname)&&document.documentElement.dataset.backendEnabled!=='true';
 const config=document.querySelector('[data-cfg]');
 const main=document.querySelector('main');
 if(!main)return;
 if(local){
  const notice=document.createElement('p');notice.className='wrap portal-review';
  notice.textContent='Local interface review. Secure sign-in and private account data require the original website. No referral will be sent from this preview.';
  main.prepend(notice);
  document.addEventListener('submit',event=>{
   if(!event.target.matches('[data-refer]'))return;
   event.preventDefault();event.stopImmediatePropagation();
   const form=event.target,status=form.querySelector('.status');
   if(form.reportValidity()&&status){status.textContent='Local preview: nothing was sent. Use the original website to submit a referral.';status.tabIndex=-1;status.focus();}
  },true);
 }
 document.querySelectorAll('[data-msg],.status,.doc-msg').forEach(el=>{el.setAttribute('role','status');el.setAttribute('aria-live','polite');});
 document.querySelectorAll('[data-demo]').forEach(el=>{el.setAttribute('role','note');});
 document.querySelectorAll('.tbl').forEach(el=>{el.tabIndex=0;el.setAttribute('role','region');el.setAttribute('aria-label','Referred students; scroll horizontally to view all columns');});
 if(document.documentElement.dataset.backendEnabled==='true')return;
 if(!config)return; // /login remains the original choice screen, not an invented login form.
 const status=document.createElement('section');status.className='portal-access';status.setAttribute('aria-label','Portal access');
 const message=document.createElement('p');message.setAttribute('role','status');message.setAttribute('aria-live','polite');
 const link=document.createElement('a');link.href=document.querySelector('link[rel=canonical]')?.href||'https://unithink.in/login';link.className='btn ghost';link.textContent='Open secure portal on Unithink';
 status.append(message,link);
 const mount=document.querySelector('#clerk-signin');mount?.before(status);
 let delayed=false,failed=false,last='';
 const visible=el=>!!el&&!el.hidden;
 const update=()=>{
  const msg=document.querySelector('[data-msg]');
  const state=window.UnithinkPortalUI.state({demo:visible(document.querySelector('[data-demo]')),dashboard:visible(document.querySelector('[data-dash],[data-docs]')),signin:visible(mount)&&!!mount?.childElementCount,error:failed||(visible(msg)&&!!msg.textContent.trim())});
  const key=state+':'+delayed;if(key===last)return;last=key;
  status.hidden=!['pending','error'].includes(state);
  message.textContent=state==='error'?'Secure access could not finish. Use the original portal or reload this page.':delayed?'Secure sign-in is taking longer than expected. You can reload or open the original portal.':'Loading secure sign-in…';
  status.classList.toggle('is-pending',state==='pending'&&!delayed);
 };
 new MutationObserver(update).observe(main,{subtree:true,childList:true,attributes:true,attributeFilter:['hidden']});
 window.addEventListener('error',event=>{if(event.target?.tagName==='SCRIPT'&&/clerk/i.test(event.target.src)){failed=true;update();}},true);
 setTimeout(()=>{delayed=true;update();},25000);
 update();
})();
