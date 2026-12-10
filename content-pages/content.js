/* Presentation-only enhancements; original article, story and gallery handlers remain intact. */
(() => {
 const {matches}=window.UnithinkContentFilter;
 const page=document.body.dataset.contentPage;
 if(page==='guides'||page==='journal'){
  const lists=[...document.querySelectorAll(page==='guides'?'.glist':'.jlist')];
  const records=lists.flatMap(list=>[...list.children].map(item=>({item,section:list.closest('section'),category:page==='guides'?list.closest('section').querySelector('h2')?.textContent.trim()||'':item.querySelector('.meta')?.textContent.split('·').pop().trim()||'',text:item.textContent})));
  if(records.length){
   const controls=document.createElement('section');controls.className='wrap content-search';controls.setAttribute('aria-label','Find articles');
   const searchLabel=document.createElement('label');searchLabel.textContent='Search articles';
   const input=document.createElement('input');input.type='search';input.className='ui-input';input.placeholder='Search by topic or question';searchLabel.append(input);
   const filterLabel=document.createElement('label');filterLabel.textContent=page==='guides'?'Category':'Country';
   const select=document.createElement('select');select.className='ui-input';select.add(new Option(page==='guides'?'All categories':'All countries',''));[...new Set(records.map(r=>r.category))].filter(Boolean).forEach(c=>select.add(new Option(c,c)));filterLabel.append(select);
   const reset=document.createElement('button');reset.type='button';reset.className='btn ghost';reset.textContent='Clear filters';
   const count=document.createElement('p');count.className='content-count';count.setAttribute('role','status');
   const empty=document.createElement('p');empty.className='content-empty';empty.hidden=true;empty.textContent=page==='guides'?'No articles match. Try fewer words or choose all categories.':'No articles match. Try fewer words or choose all countries.';
   controls.append(searchLabel,filterLabel,reset,count,empty);lists[0].closest('section').before(controls);
   const apply=()=>{let visible=0;for(const record of records){const show=matches(record.text,record.category,input.value,select.value);record.item.hidden=!show;if(show)visible++;}
    if(page==='guides') [...new Set(records.map(r=>r.section))].forEach(section=>{section.hidden=!records.some(r=>r.section===section&&!r.item.hidden);});
    count.textContent=`${visible} of ${records.length} articles`;empty.hidden=visible!==0;
   };
   input.addEventListener('input',apply);select.addEventListener('change',apply);reset.addEventListener('click',()=>{input.value='';select.value='';apply();input.focus();});apply();
  }
 }
 if(document.body.dataset.contentKind==='article'){
  const headings=[...document.querySelectorAll('main > section.section h2')].filter(h=>!h.closest('.callband,.plans-strip,.faq,.social-proof,.toolpick'));
  if(headings.length){
   const toc=document.createElement('details');toc.className='wrap content-toc';
   const title=document.createElement('summary');title.textContent='On this page';toc.append(title);
   const nav=document.createElement('nav');nav.setAttribute('aria-label','Article sections');
   headings.forEach((heading,index)=>{if(!heading.id){let id=`article-section-${index+1}`;while(document.getElementById(id))id+='-section';heading.id=id;}const link=document.createElement('a');link.href='#'+heading.id;link.textContent=heading.textContent;nav.append(link);});toc.append(nav);
   const hero=document.querySelector('main > .hero');if(hero)hero.after(toc);
  }
 }
 const dialog=document.querySelector('dialog.lb');
 if(dialog){
  const image=dialog.querySelector('img'),caption=dialog.querySelector('.cap');
  if(caption){caption.id=caption.id||'gallery-caption';dialog.setAttribute('aria-labelledby',caption.id);}
  const data=JSON.parse(document.querySelector('#gal-data').textContent);
  const count=document.createElement('p');count.className='gallery-count';count.setAttribute('role','status');dialog.append(count);
  const original=document.createElement('a');original.className='gallery-original';original.textContent='View original image';original.target='_blank';original.rel='noopener';dialog.append(original);
  const samePath=src=>new URL(src,location.href).pathname;
  const update=()=>{const index=data.findIndex(record=>samePath(record.src)===samePath(image.src));count.textContent=index>=0?`${index+1} of ${data.length}`:'';original.href=index>=0?new URL(data[index].src,'https://unithink.in').href:image.src;};
  new MutationObserver(update).observe(image,{attributes:true,attributeFilter:['src']});
  let opener;
  document.querySelectorAll('button.g[data-i]').forEach(button=>button.addEventListener('click',()=>{opener=button;}));
  dialog.addEventListener('close',()=>{if(opener?.isConnected)opener.focus();});
 }
 // Original story filtering stays authoritative; expose its existing selection state.
 const storyButtons=[...document.querySelectorAll('.filters button[data-f]')];
 const syncStories=()=>storyButtons.forEach(b=>b.setAttribute('aria-pressed',String(b.classList.contains('on'))));
 if(storyButtons.length){const selectionObserver=new MutationObserver(syncStories);storyButtons.forEach(b=>selectionObserver.observe(b,{attributes:true,attributeFilter:['class']}));syncStories();}
})();
