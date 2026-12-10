const {createHandler}=require('../backend/server.cjs');
const handler=createHandler();
module.exports=(req,res)=>{const parsed=new URL(req.url,'https://local.invalid');const route=req.query?.backend_route||parsed.searchParams.get('backend_route');if(route){parsed.searchParams.delete('backend_route');req.url='/api/'+(Array.isArray(route)?route.join('/'):route)+(parsed.search?'?'+parsed.searchParams.toString():'');}return handler(req,res);};
