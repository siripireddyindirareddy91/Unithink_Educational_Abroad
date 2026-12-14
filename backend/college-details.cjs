const known=new Set(require('../college-data/colleges.json').map(c=>c.id));
const ID=/^[a-z0-9][a-z0-9-]{5,79}$/;
function detailURL(id){return known.has(id)?'/study-in-india/college-ai/colleges/'+id:'/study-in-india/college-ai/colleges?id='+encodeURIComponent(id);}
function getIds(url,key,max){const q=new URL(url,'https://local.invalid').searchParams;if([...q.keys()].some(k=>k!==key)||q.getAll(key).length!==1)throw Error('Provide one '+key+' parameter.');const ids=(q.get(key)||'').split(',');if(!ids.length||ids.length>max||ids.some(id=>!ID.test(id))||new Set(ids).size!==ids.length)throw Error('Choose at most '+max+' distinct valid college IDs.');return ids;}
const FIELDS='id,name,city,region_id,ownership,website,admission_url,courses,accreditations,placements,sources,checked_on,details,india_college_rankings(*)';
async function handleDetails({pathname,method,req,service,send,fail}){
 if(!['/api/college-details','/api/college-comparison','/api/college-profiles'].includes(pathname))return false;
 if(method!=='GET')fail(405,'College profiles and comparison are read-only.');
 if(pathname==='/api/college-profiles'){
  if(new URL(req.url,'https://local.invalid').search)fail(400,'The college index does not accept filters.');const colleges=[];
  for(let offset=0;offset<5000;offset+=500){const rows=await service('/rest/v1/india_colleges?published=eq.true&select=id,name,city,region_id,ownership&order=name,id&limit=500&offset='+offset);if(!Array.isArray(rows))fail(502,'College index response could not be verified.');colleges.push(...rows.map(c=>({...c,details_url:detailURL(c.id)})));if(rows.length<500)return send(200,{colleges,maxCompare:5}),true;}
  fail(503,'The college index exceeds its supported size; refine the catalogue service.');
 }
 let ids;try{ids=getIds(req.url,pathname==='/api/college-details'?'id':'ids',pathname==='/api/college-details'?1:5);}catch(e){fail(400,e.message);}
 const rows=await service('/rest/v1/india_colleges?published=eq.true&id=in.('+ids.join(',')+')&select='+FIELDS);if(!Array.isArray(rows)||rows.some(c=>!ids.includes(c.id)))fail(502,'College detail response could not be verified.');
 const records=ids.map(id=>rows.find(c=>c.id===id)).filter(Boolean).map(c=>({...c,details_url:detailURL(c.id)})),missingIds=ids.filter(id=>!records.some(c=>c.id===id));
 if(pathname==='/api/college-details'){if(!records.length)fail(404,'This college is unavailable or not published.');return send(200,{college:records[0]}),true;}
 send(200,{records,missingIds,maxCompare:5,notice:'Differences describe sourced facts or evidence coverage, not a ranking or admission outcome.'});return true;
}
module.exports={handleDetails,detailURL,getIds};
