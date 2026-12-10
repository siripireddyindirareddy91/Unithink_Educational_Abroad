/* Additive homepage interactions; the original callback handler is preserved. */
(() => {
 const form = document.querySelector('[data-home-callback]');
 if (form) {
   const local = !['unithink.in', 'www.unithink.in'].includes(location.hostname)&&document.documentElement.dataset.backendEnabled!=='true';
   const note = form.querySelector('.home-preview-form-note');
   if (local && note) note.hidden = false;
   form.addEventListener('submit', e => {
     if (local) {
       e.preventDefault(); e.stopImmediatePropagation();
       if (form.reportValidity() && note) { note.hidden = false; note.tabIndex = -1; note.focus(); }
     } else if (form.querySelector('button[type=submit],button')?.disabled) {
       e.preventDefault(); e.stopImmediatePropagation();
     }
   }, true);
   const phone = form.querySelector('[name=phone]');
   if (phone) phone.type = 'tel';
 }
 const track = document.querySelector('#home-stories');
 const controls = document.querySelector('.home-story-controls');
 if (track && controls) {
   const cards = [...track.querySelectorAll('.story')]; let current = 0;
   controls.hidden = false;
   const update = () => { controls.querySelector('[data-story-status]').textContent = `${current + 1} of ${cards.length}`; };
   const go = step => { current = (current + step + cards.length) % cards.length; track.scrollLeft = cards[current].offsetLeft - track.offsetLeft; update(); };
   controls.querySelector('[data-story-prev]').addEventListener('click', () => go(-1));
   controls.querySelector('[data-story-next]').addEventListener('click', () => go(1));
   track.addEventListener('scroll', () => { current = cards.reduce((best, card, index) => Math.abs(card.offsetLeft - track.offsetLeft - track.scrollLeft) < Math.abs(cards[best].offsetLeft - track.offsetLeft - track.scrollLeft) ? index : best, 0); update(); }, {passive:true});
   update();
 }
 document.querySelectorAll('.nav-mobile').forEach(menu => menu.addEventListener('keydown', e => { if(e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); } }));
})();
