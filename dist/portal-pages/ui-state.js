/* Presentation state only. Never decides identity, permissions or data ownership. */
(function(root,factory){if(typeof module==='object'&&module.exports)module.exports=factory();else root.UnithinkPortalUI=factory();})(typeof window==='undefined'?this:window,()=>{
 const state=({demo,dashboard,signin,error})=>demo?'demo':error?'error':dashboard?'content':signin?'signin':'pending';
 return Object.freeze({state});
});
