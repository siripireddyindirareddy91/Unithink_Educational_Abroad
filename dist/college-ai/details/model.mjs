export const MAX_COMPARE=5;
export const validId=id=>typeof id==='string'&&/^[a-z0-9][a-z0-9-]{5,79}$/.test(id);
export function parseSelection(value){if(!Array.isArray(value)||value.length>MAX_COMPARE||value.some(id=>!validId(id))||new Set(value).size!==value.length)throw Error('Choose at most five distinct college IDs.');return value;}
export function difference(values){const known=values.filter(v=>v.known);if(!known.length)return 'unknown';if(known.length!==values.length)return 'coverage';return new Set(known.map(v=>v.text.replace(/\s+/g,' ').trim().toLocaleLowerCase())).size>1?'different':'same';}
export const regionName=id=>String(id||'').split('-').map(w=>w.charAt(0).toUpperCase()+w.slice(1)).join(' ');
const unknown=label=>({label,known:false,text:'Not verified in this database.',entries:[]});
const fact=(label,entries)=>entries.length?{label,known:true,text:entries.map(x=>x.text).join('\n'),entries}:unknown(label);
export function duration(c,course){return (c.details?.course_durations||[]).find(d=>d.course_name===course.name&&d.level===course.level)||null;}
export function facts(c){const d=c.details||{},courses=c.courses||[],rankings=c.india_college_rankings||[];
 return [
 fact('Overview',d.overview?[d.overview]:[]),fact('Establishment year',d.establishment?[{text:String(d.establishment.year),source:d.establishment.source}]:[]),
 fact('Address and location',[{text:c.city+' · '+regionName(c.region_id),source:c.sources?.identity},...(d.address?[d.address]:[{text:'Full postal address not verified.',source:null}])]),
 fact('College type',c.ownership==='unknown'?[]:[{text:c.ownership==='government'?'Government':'Private',source:c.sources?.ownership}]),
 fact('Accreditation',(c.accreditations||[]).map(a=>({text:a.agency+' '+a.grade+' · award '+a.award_year+' · current validity '+(a.valid_until||'not verified')+'. '+(a.note||''),source:a.source}))),
 fact('Available courses',courses.map(x=>({text:x.name+' · '+x.level,source:x.source}))),
 fact('Specializations',courses.flatMap(x=>(x.specializations||[]).map(s=>({text:x.name+': '+s,source:x.source})))),
 fact('Course duration',courses.flatMap(x=>{const value=duration(c,x);return value?[{text:x.name+' · '+x.level+': '+value.text,source:value.source}]:[];})),
 fact('Eligibility criteria',courses.filter(x=>x.eligibility?.text).map(x=>({text:x.name+' · '+x.level+': '+x.eligibility.text,source:x.eligibility.source}))),
 fact('Entrance examinations',courses.flatMap(x=>(x.exams||[]).map(e=>({text:x.name+': '+e.name,source:e.source})))),
 fact('Tuition fees',courses.filter(x=>x.fee).map(x=>({text:x.name+' · '+x.level+': ₹'+Number(x.fee.amount).toLocaleString('en-IN')+' · '+x.fee.basis+' · '+x.fee.academic_year+'. '+x.fee.note,source:x.fee.source}))),
 fact('Hostel fees',d.hostel_fees||[]),fact('Scholarships',d.scholarships||[]),
 fact('Placement statistics',(c.placements||[]).map(p=>({text:p.year+': median annual salary ₹'+Number(p.median_annual_inr).toLocaleString('en-IN')+'; '+p.placed+' of '+p.graduates+' graduates placed. '+p.scope+'. Historical institution-reported cohort, not a guarantee.',source:p.source}))),
 fact('Recruiters',d.recruiters||[]),fact('Infrastructure',d.infrastructure||[]),fact('Faculty information',d.faculty?[d.faculty]:[]),
 fact('Admission procedure',d.admission_procedure?[d.admission_procedure]:[]),
 fact('Important dates',(d.important_dates||[]).map(x=>({text:x.date+' · '+x.label+' · cycle '+x.cycle+(x.date<new Date().toISOString().slice(0,10)?' · past dated entry, not upcoming.':' · verify the official date and availability.'),source:x.source}))),
 fact('Official website',c.website?[{text:c.website,source:c.sources?.website,href:c.website}]:[]),
 fact('Official application portal',c.admission_url?[{text:c.sources?.admission_url?.title||'Official programme information; current availability unverified.',source:c.sources?.admission_url,href:c.admission_url}]:[]),
 fact('Contact information',d.contact?[{text:[d.contact.scope,d.contact.email,d.contact.phone].filter(Boolean).join(' · '),source:d.contact.source}]:[]),
 fact('Rankings',rankings.map(r=>({text:'NIRF '+r.year+' · '+r.category+' · national rank '+r.rank,source:r.source}))),fact('Hostel facilities',d.hostel_facilities||[])
 ];
}
export const COMPARISON_FIELDS=['Available courses','Specializations','Course duration','Tuition fees','Hostel fees','Eligibility criteria','Entrance examinations','Rankings','Accreditation','Placement statistics','Scholarships','Hostel facilities','Address and location','College type'];
