const {createHandler}=require('../backend/server.cjs');
const handler=createHandler();
module.exports=(req,res)=>{
 const parsed=new URL(req.url,'https://local.invalid');
 const route=req.query?.backend_route||parsed.searchParams.get('backend_route');
 parsed.searchParams.delete('backend_route');
 // Vercel catch-all parameters are routing metadata, not application filters.
 parsed.searchParams.delete('path');
 if(route)parsed.pathname='/api/'+(Array.isArray(route)?route.join('/'):route);
 req.url=parsed.pathname+parsed.search;
 return handler(req,res);
};
