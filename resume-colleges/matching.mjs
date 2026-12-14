/* Deterministic name/state matching. No admissions, course or eligibility claims. */
export const AREAS = [
  {id:'engineering',label:'Engineering and technology',names:/\b(engineering|engg|technology|technical|polytechnic|information technology|computer)\b/i,resume:/\b(engineering|b\.?\s?tech|m\.?\s?tech|bachelor of engineering|computer science|software|python|java|javascript|civil engineering|mechanical|electronics|artificial intelligence|data science)\b/gi},
  {id:'business',label:'Business, commerce and management',names:/\b(management|mgmt|business|commerce|bba|mba)\b/i,resume:/\b(mba|bba|b\.?\s?com|m\.?\s?com|business|commerce|management|accounting|finance|marketing)\b/gi},
  {id:'nursing',label:'Nursing',names:/\bnursing\b/i,resume:/\b(nursing|nurse|gnm|anm)\b/gi},
  {id:'pharmacy',label:'Pharmacy',names:/\b(pharmacy|pharma|pharmaceutical)\b/i,resume:/\b(pharmacy|pharma|pharmaceutical|b\.?\s?pharm|d\.?\s?pharm)\b/gi},
  {id:'health',label:'Medicine and allied health',names:/\b(medical|medicine|dental|physiotherapy|health|mlt)\b/i,resume:/\b(mbbs|medicine|medical|dental|physiotherapy|laboratory|healthcare|mlt)\b/gi},
  {id:'education',label:'Teaching and education',names:/\b(education|teachers|teacher|teaching)\b/i,resume:/\b(teaching|teacher|b\.?\s?ed|m\.?\s?ed)\b/gi},
  {id:'law',label:'Law',names:/\b(law|legal|juridical)\b/i,resume:/\b(llb|llm|law|legal|juridical)\b/gi},
  {id:'arts',label:'Arts and sciences',names:/\b(arts|science|sciences|humanities)\b/i,resume:/\b(b\.?\s?sc|m\.?\s?sc|bachelor of arts|master of arts|physics|chemistry|biology|mathematics|humanities|psychology|literature)\b/gi},
  {id:'design',label:'Design, architecture and media',names:/\b(design|architecture|fashion|media|animation)\b/i,resume:/\b(design|architecture|fashion|media|animation|b\.?\s?arch|b\.?\s?des)\b/gi},
  {id:'agriculture',label:'Agriculture',names:/\b(agriculture|agricultural|horticulture|veterinary)\b/i,resume:/\b(agriculture|agricultural|horticulture|veterinary|agronomy)\b/gi},
  {id:'hospitality',label:'Hospitality and tourism',names:/\b(hotel|hospitality|tourism|catering)\b/i,resume:/\b(hotel|hospitality|tourism|catering)\b/gi}
];
const SKILLS=['python','java','javascript','data science','machine learning','accounting','finance','marketing','nursing','pharmacy','design','architecture','teaching','research','biology','chemistry','mathematics','mechanical','civil engineering','electronics','tourism'];
export function normalize(value){return String(value||'').normalize('NFKC').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,' ').trim();}
const contains=(text,term)=>(' '+normalize(text)+' ').includes(' '+normalize(term)+' ');
export function analyzeResume(text){
  const input=String(text||'').slice(0,120000);
  const detected=AREAS.map(a=>({id:a.id,label:a.label,hits:[...input.matchAll(new RegExp(a.resume.source,'gi'))].length})).filter(a=>a.hits).sort((a,b)=>b.hits-a.hits);
  return {areas:detected,skills:SKILLS.filter(s=>contains(input,s)),suggestedArea:detected[0]?.id||''};
}
export function validResumeText(text){return typeof text==='string'&&text.trim().length>=40&&(text.match(/\p{L}/gu)||[]).length>=20&&text.length<=120000;}
export function findColleges(colleges,{area,state='',query='',resumeText='',browse=false,includeGeneral=false}={}){
  const field=AREAS.find(a=>a.id===area);
  if(!browse&&!field)throw Error('Choose a study area before finding colleges.');
  const skills=analyzeResume(resumeText).skills;
  const search=normalize(query);
  return colleges.filter(c=>(!state||c.state===state)&&(!search||normalize(c.name+' '+c.state).includes(search))).map(c=>{
    const fieldMatch=!!field?.names.test(c.name);
    const recognized=AREAS.some(a=>a.names.test(c.name));
    if(!browse&&!fieldMatch&&!(includeGeneral&&!recognized))return null;
    const matchedSkills=skills.filter(s=>contains(c.name,s));
    const reasons=[];
    if(fieldMatch)reasons.push('The college name contains a '+field.label.toLowerCase()+' keyword.');
    if(state)reasons.push('Located in your selected state or location group: '+state+'.');
    if(matchedSkills.length)reasons.push('Name also matches resume terms: '+matchedSkills.join(', ')+'.');
    if(!browse&&!fieldMatch)reasons.push('General college record; the requested course is not verified.');
    return {...c,reasons,fieldMatch,score:(fieldMatch?10:0)+matchedSkills.length};
  }).filter(Boolean).sort((a,b)=>b.score-a.score||a.name.localeCompare(b.name)||a.state.localeCompare(b.state));
}
export function exportCSV(results){
  const cell=v=>'"'+String(v??'').replace(/^[=+@\-\t\r]/,"'$&").replace(/"/g,'""')+'"';
  return '\uFEFF'+[['College','State / location group','Matching reasons','Verification needed','Source rows'],...results.map(c=>[c.name,c.state,c.reasons.join(' '),'Course availability, fees, eligibility and admission cutoffs',c.sourceRows.join(', ')])].map(row=>row.map(cell).join(',')).join('\r\n');
}
