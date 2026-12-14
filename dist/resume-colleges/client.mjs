import {AREAS,analyzeResume,findColleges,validResumeText,exportCSV} from './matching.mjs';
import {readResume,validateFile} from './read-resume.mjs';
const $=id=>document.getElementById(id),root=$('resume-colleges');
let catalog=null,results=[],shown=12,mode='match',job=0,controller=null,busy=false;
const node=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;};
const say=(message,error=false)=>{const e=$('rm-status');e.textContent=message;e.className=error?'rm-status rm-error':'rm-status';e.setAttribute('aria-live',error?'assertive':'polite');};
const setBusy=value=>{busy=value;root.setAttribute('aria-busy',String(value));$('rm-file').disabled=value;$('rm-text').disabled=value;$('rm-area').disabled=value;$('rm-find').disabled=value||!catalog;$('rm-read').disabled=value;$('rm-loading').hidden=!value;};
function clearResults(){results=[];shown=12;$('rm-results').replaceChildren();$('rm-results-title').textContent=mode==='browse'?'College catalogue':'Your college shortlist';$('rm-result-count').textContent=mode==='browse'?'Browse the supplied college list.':'Your matches will appear here after you review your background.';$('rm-more').hidden=true;$('rm-export').hidden=true;}
function renderSignals(){
  const profile=analyzeResume($('rm-text').value),host=$('rm-signals');host.replaceChildren();
  for(const item of [...profile.areas.slice(0,3).map(a=>a.label),...profile.skills.slice(0,6)])host.append(node('span',item,'rm-chip'));
  if(!host.children.length)host.append(node('p','No study area was detected. Choose the area you want to study.','rm-muted'));
  return profile;
}
function setMode(next){
  mode=next;$('rm-upload-step').hidden=next==='browse';$('rm-profile-step').hidden=next==='browse';$('rm-browse-controls').hidden=next!=='browse';
  for(const b of document.querySelectorAll('[data-rm-mode]'))b.setAttribute('aria-pressed',String(b.dataset.rmMode===next));
  clearResults();say('');if(next==='browse'&&catalog)run();
}
function render(){
  const host=$('rm-results');host.replaceChildren();
  $('rm-results-title').textContent=mode==='browse'?'Explore the college catalogue':'Colleges to explore';
  $('rm-result-count').textContent=results.length?'Showing '+Math.min(shown,results.length)+' of '+results.length+' matching college records.':'No colleges match these filters. Try another state, a broader name search, or include general college records.';
  for(const [index,c]of results.slice(0,shown).entries()){
    const card=node('article',undefined,'rm-college'),top=node('div',undefined,'rm-college-top');
    top.append(node('span',String(index+1).padStart(2,'0'),'rm-number'),node('span',c.state,'rm-state'));card.append(top,node('h3',c.name));
    if(mode==='match'){
      const list=node('ul',undefined,'rm-reasons');for(const reason of c.reasons)list.append(node('li',reason));card.append(list);
    }
    card.append(node('p','Confirm the course, fees, eligibility and current admission process with the college.','rm-verification'));
    const details=node('details'),summary=node('summary','Source details');details.append(summary,node('p','Provided college list, College Contacts sheet. Source '+(c.sourceRows.length>1?'rows ':'row ')+c.sourceRows.join(', ')+'. Location label: '+c.sourceState+'.'));card.append(details);host.append(card);
  }
  $('rm-more').hidden=shown>=results.length;$('rm-export').hidden=!results.length;
  $('rm-more').textContent='Show '+Math.min(12,Math.max(0,results.length-shown))+' more colleges';
}
function run(event){
  event?.preventDefault();if(!catalog||busy)return;
  if(mode==='match'&&!validResumeText($('rm-text').value)){say('Upload a readable resume or paste at least 40 characters of resume text first.',true);$('rm-text').focus();return;}
  try{
    results=findColleges(catalog.colleges,mode==='browse'?{browse:true,state:$('rm-browse-state').value,query:$('rm-query').value}:{area:$('rm-area').value,state:$('rm-state').value,resumeText:$('rm-text').value,includeGeneral:$('rm-general').checked});shown=12;render();
    say(mode==='browse'?'Catalogue updated.':results.length+' college records matched the selected background and location signals.');
    if(mode==='match')$('rm-results-title').focus();
  }catch(error){clearResults();say(error.message,true);$('rm-area').focus();}
}
async function selectFile(file){
  const ticket=++job;controller?.abort();controller=new AbortController();const currentController=controller;clearResults();
  $('rm-text').value='';$('rm-area').value='';$('rm-signals').replaceChildren();
  try{validateFile(file);}catch(error){setBusy(false);say(error.message,true);$('rm-file-name').textContent='No file selected';$('rm-file').value='';return;}
  const timeout=setTimeout(()=>currentController.abort(),25000);setBusy(true);$('rm-file-name').textContent=file.name;say('Reading the resume on this deviceâ€¦');
  try{
    const text=await readResume(file,{signal:currentController.signal,onProgress:(p,n)=>{if(ticket===job)say('Reading page '+p+' of '+n+' on this deviceâ€¦');}});
    if(ticket!==job)return;
    $('rm-text').value=text;const profile=renderSignals();$('rm-area').value=profile.suggestedArea;
    $('rm-text-details').open=true;say('Resume read. Review the text, confirm your study area and choose a location, then find colleges.');
  }catch(error){if(ticket!==job)return;say(error.name==='AbortError'?'Reading stopped. Try a smaller file, or paste your resume text.':error.message||'The resume could not be read. Try another file or paste the text.',true);}
  finally{clearTimeout(timeout);if(ticket===job)setBusy(false);}
}
$('rm-file').addEventListener('change',e=>{if(e.target.files[0])selectFile(e.target.files[0]);});
const drop=$('rm-drop');for(const event of ['dragenter','dragover'])drop.addEventListener(event,e=>{e.preventDefault();drop.classList.add('is-dragging');});
for(const event of ['dragleave','drop'])drop.addEventListener(event,e=>{e.preventDefault();drop.classList.remove('is-dragging');});
drop.addEventListener('drop',e=>{if(e.dataTransfer.files.length!==1){say('Drop one resume at a time.',true);return;}selectFile(e.dataTransfer.files[0]);});
$('rm-read').onclick=()=>{if(!validResumeText($('rm-text').value)){say('Paste at least 40 characters of readable resume text, up to 120,000 characters.',true);return;}const profile=renderSignals();$('rm-area').value=profile.suggestedArea;clearResults();say('Background updated. Confirm your study area before matching.');};
$('rm-text').addEventListener('input',()=>{clearResults();$('rm-signals').replaceChildren();say('Text changed. Review the detected background again before matching.');});
for(const id of ['rm-area','rm-state','rm-general'])$(id).addEventListener('change',()=>{clearResults();say('Preferences changed. Find colleges again to update your shortlist.');});
$('rm-form').onsubmit=run;$('rm-browse-form').onsubmit=run;
for(const b of document.querySelectorAll('[data-rm-mode]'))b.onclick=()=>setMode(b.dataset.rmMode);
$('rm-more').onclick=()=>{shown+=12;render();};
$('rm-reset').onclick=()=>{++job;controller?.abort();setBusy(false);$('rm-file').value='';$('rm-file-name').textContent='No file selected';$('rm-text').value='';$('rm-area').value='';$('rm-state').value='';$('rm-general').checked=false;$('rm-signals').replaceChildren();clearResults();say('Resume and shortlist cleared from this page.');};
$('rm-export').onclick=()=>{const url=URL.createObjectURL(new Blob([exportCSV(results)],{type:'text/csv;charset=utf-8'}));const link=node('a');link.href=url;link.download='unithink-college-shortlist.csv';document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1500);};
window.addEventListener('pagehide',()=>{++job;controller?.abort();});
for(const a of document.querySelectorAll('.nav-mobile nav a'))a.addEventListener('click',()=>a.closest('details').removeAttribute('open'));
for(const area of AREAS){const option=node('option',area.label);option.value=area.id;$('rm-area').append(option);}
try{
  const response=await fetch(root.dataset.catalog,{credentials:'omit'});if(!response.ok)throw Error();const data=await response.json();
  if(data.schemaVersion!==1||!Array.isArray(data.colleges)||!data.colleges.length)throw Error();catalog=data;
  for(const id of ['rm-state','rm-browse-state'])for(const state of data.states){const option=node('option',state);option.value=state;$(id).append(option);}
  $('rm-catalog-count').textContent=data.colleges.length.toLocaleString('en-IN');$('rm-location-count').textContent=data.states.length;
  $('rm-source-summary').textContent=data.source.rowsImported.toLocaleString('en-IN')+' spreadsheet rows, consolidated into '+data.colleges.length.toLocaleString('en-IN')+' unique name/location records. Contacts are excluded.';
  $('rm-find').disabled=false;$('rm-browse-submit').disabled=false;$('rm-catalog-status').textContent='College catalogue ready.';
  setMode(new URLSearchParams(location.search).get('view')==='browse'?'browse':'match');
}catch{$('rm-catalog-status').textContent='The college list could not load. Reload this page to try again.';say('The college catalogue is unavailable. No matches can be generated until it loads.',true);}
