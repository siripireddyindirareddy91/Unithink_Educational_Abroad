export function filterRecords(records, {query='',country='',region='',source=''}={}) {
 const q=query.trim().toLocaleLowerCase();
 return records.filter(r=>(!country||r.countryCode===country)&&(!region||r.region===region)&&(!source||r.source===source)&&(!q||[r.name,r.region,r.city,r.country].join(' ').toLocaleLowerCase().includes(q)));
}
export function comparison(records, ids) {
 return [...new Set(ids)].slice(0,5).map(id=>records.find(r=>r.id===id)).filter(Boolean);
}
export function directoryPreview(records,region) {
 return filterRecords(records,{country:'india',region}).sort((a,b)=>a.name.localeCompare(b.name)||a.id.localeCompare(b.id)).slice(0,5);
}
