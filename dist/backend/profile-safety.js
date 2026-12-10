(async()=>{await window.Unithink.isolateAssessment();
/* Runs before the original module. Never changes its canonical key or answer schema. */
(() => {
 const key = 'ut-career-profile-v1', backupKey = 'ut-cp-ui-backups-v1:'+(window.Unithink.accountId||'signed-out');
 const loadedRaw=(()=>{try{return localStorage.getItem(key);}catch{return null;}})(); // In-memory fallback if the original version gate clears an incompatible record.
 function capture() {
  try {
   const raw = localStorage.getItem(key);
   const backups = JSON.parse(localStorage.getItem(backupKey) || '[]');
   if (!Array.isArray(backups)) return {ok:false,count:0};
   if (raw && !backups.some(record => record.raw === raw)) {
    backups.push({savedAt:new Date().toISOString(),raw});
    const serialized=JSON.stringify(backups);
    if(serialized.length>256*1024) return {ok:false,count:backups.length-1}; // Reserve storage for the canonical answers; never prune older copies.
    localStorage.setItem(backupKey,serialized);
   }
   return {ok:true,count:backups.length};
  } catch { return {ok:false,count:0}; }
 }
 const initial = capture();
 const statusText = result => !result.ok ? 'The extra recovery copy could not be saved. Check the assessment’s save warning before continuing.' : result.count ? 'An extra recovery copy is kept on this device. Original assessment saving is unchanged.' : 'Recovery copies will be made when saved answers are available. Original assessment saving is unchanged.';
 document.addEventListener('DOMContentLoaded', () => {
  const root=document.querySelector('.cp'); if (!root) return;
  const panel=document.createElement('details');panel.className='profile-recovery';
  const title=document.createElement('summary');title.textContent='Saved-answer recovery';panel.append(title);
  const status=document.createElement('p');status.setAttribute('role','status');status.textContent=statusText(initial);panel.append(status);
  panel.addEventListener('toggle',()=>{if(panel.open)status.textContent=statusText(capture());});
  const button=document.createElement('button');button.type='button';button.className='btn ghost';button.textContent='Download saved-answer backup';
  button.addEventListener('click', () => {
   const result=capture(); status.textContent=statusText(result);
   try {
    let records=[];try{const saved=JSON.parse(localStorage.getItem(backupKey)||'[]');if(Array.isArray(saved))records=saved.filter(record=>record&&typeof record.raw==='string');}catch{}
    const current=localStorage.getItem(key);for(const raw of [loadedRaw,current])if(raw&&!records.some(record=>record.raw===raw))records.push({savedAt:new Date().toISOString(),raw});
    if(!records.length) {status.textContent='No saved-answer backup is available yet.';return;}
    const url=URL.createObjectURL(new Blob([JSON.stringify({format:'Unithink local recovery export v1',records},null,2)],{type:'application/json'}));
    const a=document.createElement('a');a.href=url;a.download='unithink-saved-answer-backup.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
   } catch {status.textContent='Could not download a backup. No saved answers were changed.';}
  });panel.append(button);
  const help=document.createElement('p');help.className='small';help.textContent='Contains private assessment information. Keep it securely. Recovery exports are not uploaded and are not automatically restored into a different question-bank version. If backup storage fails, download a copy before closing this page.';panel.append(help);root.prepend(panel);
 });
 document.addEventListener('click', event => {
  if(event.target.closest?.('#resetBtn,#quizRestart')) capture();
 },true);
 window.addEventListener('pagehide',capture);
 // Exposes only the operation/status for integration tests, never saved answers.
 window.UnithinkProfileRecovery=Object.freeze({capture});
})();

})();