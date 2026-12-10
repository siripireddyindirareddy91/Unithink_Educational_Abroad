/* UI semantics and safe local preview only; no auth, data, calculation or API changes. */
(() => {
 const local=!['unithink.in','www.unithink.in'].includes(location.hostname);
 // Capture before target listeners so imported forms cannot transmit from this review.
 if(local)document.addEventListener('submit',event=>{
  const form=event.target;
  if(!form.matches('form'))return;
  if(form.matches('[data-refer],.callback,.checkout,.tl-form')||(form.method||'').toLowerCase()==='post'){
   event.preventDefault();event.stopImmediatePropagation();
   let note=form.querySelector('[data-responsive-preview]');
   if(!note){note=document.createElement('p');note.dataset.responsivePreview='';note.setAttribute('role','status');form.append(note);}
   note.textContent='Local review: nothing was sent. Use the original Unithink website to submit.';
  }
 },true);
 document.querySelectorAll('.nav-mobile').forEach(menu=>menu.addEventListener('keydown',event=>{
  if(event.key==='Escape'&&menu.open){menu.open=false;menu.querySelector('summary')?.focus();}
 }));
 document.querySelectorAll('.tbl,.c-tbl,.table-wrap,.comparison-table').forEach(region=>{
  if(!region.hasAttribute('tabindex'))region.tabIndex=0;
  if(!region.hasAttribute('role'))region.setAttribute('role','region');
  if(!region.hasAttribute('aria-label'))region.setAttribute('aria-label','Data table; scroll horizontally to view all columns');
 });
 // Use original marker titles; original click/keyboard handlers retain all map logic.
 document.querySelectorAll('.ex-svg').forEach(map=>{
  const labelMarkers=()=>map.querySelectorAll('[tabindex]').forEach(marker=>{
   const name=marker.querySelector('title')?.textContent.trim();
   if(name&&!marker.hasAttribute('aria-label'))marker.setAttribute('aria-label',name);
   if(name&&!marker.hasAttribute('role'))marker.setAttribute('role','button');
  });
  new MutationObserver(labelMarkers).observe(map,{childList:true,subtree:true});labelMarkers();
  map.addEventListener('keydown',event=>{
   const marker=event.target.closest('[tabindex][role="button"]');
   if(event.key===' '&&marker){event.preventDefault();marker.dispatchEvent(new MouseEvent('click',{bubbles:true}));}
  });
 });
})();
