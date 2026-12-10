/* UI-only enhancements. Original payment, lead and planner handlers remain intact. */
(() => {
 const live = ['unithink.in','www.unithink.in'].includes(location.hostname)||document.documentElement.dataset.backendEnabled==='true';
 document.querySelectorAll('form').forEach(form => {
   const guarded = form.matches('.callback,.checkout,.guide,.tl-form') || (form.method || '').toLowerCase() === 'post';
   if (!guarded) return; // Never intercept local planner/selector forms.
   let notice;
   if (!live) {
     notice = document.createElement('p'); notice.className = 'service-preview-notice';
     notice.setAttribute('role','status');
     notice.append(document.createTextNode(form.matches('.checkout') ? 'Local preview: no payment will be started. ' : 'Local preview: no enquiry will be sent. '));
     const link = document.createElement('a'); link.href = document.querySelector('link[rel=canonical]')?.href || 'https://unithink.in/';
     link.textContent = form.matches('.checkout') ? 'Open the original booking page' : 'Use the original live form';
     notice.append(link); form.append(notice);
   }
   form.addEventListener('submit', event => {
     if (!live) {
       event.preventDefault(); event.stopImmediatePropagation();
       if (form.reportValidity() && notice) { notice.tabIndex = -1; notice.focus(); }
     }
   }, true);
   form.querySelectorAll('.status').forEach(status => { status.setAttribute('role','status'); status.setAttribute('aria-live','polite'); });
 });
 document.querySelectorAll('.c-tbl').forEach(region => { region.tabIndex = 0; region.setAttribute('role','region'); region.setAttribute('aria-label','Country comparison; scroll horizontally to view all columns'); });
 const current = document.querySelector('link[rel=canonical]')?.href;
 if (current) document.querySelectorAll('.nav-desktop a,.nav-mobile nav a').forEach(a => {
   if (new URL(a.href).pathname === new URL(current).pathname) a.setAttribute('aria-current','page');
 });
 document.querySelectorAll('.nav-mobile').forEach(menu => menu.addEventListener('keydown', e => {
   if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); }
 }));
})();
