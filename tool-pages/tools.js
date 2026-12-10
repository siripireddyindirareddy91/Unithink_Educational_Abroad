/* Presentation and validation only; original calculation and storage modules stay unchanged. */
(() => {
 function button(text,cls='btn ghost'){const b=document.createElement('button');b.type='button';b.className=cls;b.textContent=text;return b;}
 function stepper(form,groups,required,finalButton,firstFieldset) {
  if(!form || !groups.length || !finalButton) return;
  let page=0,all=false;
  const top=document.createElement('div');top.className='tool-step-progress';
  const status=document.createElement('p');status.setAttribute('role','status');status.className='tool-step-status';
  const bar=document.createElement('progress');bar.max=groups.length;bar.setAttribute('aria-label','Questions answered');top.append(status,bar);form.prepend(top);
  const nav=document.createElement('div');nav.className='tool-step-nav';
  const prev=button('Previous'),next=button('Next','btn primary'),view=button('View all questions');nav.append(prev,next,view);finalButton.before(nav);
  const error=document.createElement('p');error.className='tool-question-error';error.setAttribute('role','alert');nav.after(error);
  const answered = group => !!group.querySelector('input:checked');
  function render(focus=false){
   groups.forEach((group,index)=>{group.hidden=!all && index!==page;});
   if(firstFieldset) firstFieldset.hidden=!all && page>=6;
   const count=groups.filter(answered).length;
   status.textContent=all?`${count} of ${groups.length} answered`:`Question ${page+1} of ${groups.length} · ${count} answered${required[page]?'':' · optional'}`;
   bar.value=count;prev.hidden=all;next.hidden=all||page===groups.length-1;prev.disabled=page===0;
   finalButton.hidden=!all&&page!==groups.length-1;view.textContent=all?'One question at a time':'View all questions';
   if(focus){groups[page].tabIndex=-1;groups[page].focus();}
  }
  prev.addEventListener('click',()=>{page=Math.max(0,page-1);error.textContent='';render(true);});
  next.addEventListener('click',()=>{if(required[page]&&!answered(groups[page])){error.textContent='Choose an answer before continuing.';return;}page=Math.min(groups.length-1,page+1);error.textContent='';render(true);});
  view.addEventListener('click',()=>{all=!all;error.textContent='';render();});
  form.addEventListener('change',()=>{error.textContent='';render();});
  form.addEventListener('reset',()=>queueMicrotask(()=>{page=0;all=false;render();}));
  finalButton.addEventListener('click',()=>{const missing=groups.findIndex((group,index)=>required[index]&&!answered(group));if(missing>=0){page=missing;render(true);}},true);
  render();
 }
 const career=document.querySelector('.quiz form.qs');
 if(career) stepper(career,[...career.querySelectorAll('.q')],Array(18).fill(true),career.querySelector('#see'));
 const happy=document.querySelector('.hp-form');
 if(happy){const first=happy.querySelector('fieldset'),groups=[...first.querySelectorAll('.q'),...happy.querySelectorAll(':scope > fieldset:not(:first-child)')];stepper(happy,groups,groups.map((_,i)=>i<6),happy.querySelector('.hp-go'),first);}
 document.querySelectorAll('form.controls').forEach(form=>{
  const root=form.closest('.pred,.calc,.emi');if(!root)return;
  const warning=document.createElement('p');warning.className='tool-input-error';warning.setAttribute('role','alert');warning.hidden=true;form.append(warning);
  form.querySelectorAll('input[type=number]:not([name=scholarship])').forEach(input=>input.required=true);
  const validate=()=>{const invalid=[...form.querySelectorAll('input,select')].find(input=>!input.validity.valid);root.classList.toggle('tool-invalid',!!invalid);warning.hidden=!invalid;
   form.querySelectorAll('input,select').forEach(input=>input.setAttribute('aria-invalid',String(!input.validity.valid)));
   warning.textContent=invalid?'Check the highlighted value. '+invalid.validationMessage:'';
  };
  form.addEventListener('input',validate,true);form.addEventListener('change',validate,true);
  form.addEventListener('submit',event=>{event.preventDefault();validate();form.reportValidity();});validate();
 });
 const numericControls=document.querySelector('form.controls');
 if(numericControls)document.querySelectorAll('form.tl-form').forEach(reportForm=>reportForm.addEventListener('submit',event=>{
  if(!numericControls.checkValidity()){event.preventDefault();event.stopImmediatePropagation();numericControls.reportValidity();}
 },true));
 document.querySelectorAll('.quiz .hint,.hp-need,#codeMsg,#restoreMsg,#storeWarn,#tabWarn,#need').forEach(node=>{node.setAttribute('role','status');node.setAttribute('aria-live','polite');});
 const local=!['unithink.in','www.unithink.in'].includes(location.hostname)&&document.documentElement.dataset.backendEnabled!=='true';
 document.body.dataset.localTool=String(local);
 const cp=document.querySelector('.cp');
 if(cp && local){
  const note=document.createElement('p');note.className='service-preview-notice';note.textContent='Local assessment engine only. Production sign-in, access-code verification, guardian email and cross-device sync are not connected here. Local availability of Full profile does not verify paid access.';cp.prepend(note);
  const report=document.querySelector('#report');
  const labelLocalReport=()=>{if(!report||report.hidden||report.querySelector('.local-report-notice'))return;const message=document.createElement('p');message.className='local-report-notice service-preview-notice';message.setAttribute('role','status');message.textContent='Local report generated on this device. No email delivery or counsellor callback has been confirmed.';report.prepend(message);};
  if(report){new MutationObserver(labelLocalReport).observe(report,{childList:true,subtree:true,attributes:true,attributeFilter:['hidden']});labelLocalReport();}
 }
 document.querySelectorAll('.dd-picks button').forEach(b=>b.addEventListener('keydown',event=>{
  const buttons=[...document.querySelectorAll('.dd-picks button')];let index=buttons.indexOf(b);
  if(event.key==='ArrowRight'||event.key==='ArrowLeft'){event.preventDefault();index=(index+(event.key==='ArrowRight'?1:-1)+buttons.length)%buttons.length;buttons[index].focus();buttons[index].click();}
 }));
})();
