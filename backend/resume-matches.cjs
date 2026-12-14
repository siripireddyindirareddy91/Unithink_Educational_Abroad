/* Stateless preview: never persists guest profile fields or creates an account. */
async function handleResumeMatches({pathname,method,req,bodyOf,service,send,fail}){
 if(pathname!=='/api/college-resume-matches')return false;
 if(method!=='POST')fail(405,'Use POST to analyse reviewed academic details.');
 const b=await bodyOf(req);
 if(b.consent!==true)fail(400,'Review the extracted fields and consent to this one-time analysis.');
 const {validateProfile}=await import('../college-ai/profile/parser.mjs');
 let profile,preferences;
 try{profile=validateProfile(b.profile);preferences=require('./recommendation-engine.cjs').validatePreferences(b.preferences);}catch(e){fail(400,e.message);}
 // Identity is never a scoring signal. Discard it even if a client sends it.
 profile.personal={};profile.review={confirmed:true};
 const data=await require('./recommendations.cjs').catalogue(service,fail);
 const result=require('./recommendation-engine.cjs').recommend({...data,profile,preferences});
 send(200,{...result,results:result.results.map(r=>({...r,details_url:require('./college-details.cjs').detailURL(r.id)})),saved:false,scope:'Verified India course and admission criteria only. Abroad directory records are not eligibility recommendations.',privacy:'One-time analysis. No profile or resume is saved by this endpoint.'});
 return true;
}
module.exports={handleResumeMatches};
