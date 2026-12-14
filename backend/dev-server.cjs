/* Local API + generated-site verification; never a production server. */
const http=require('node:http'),fs=require('node:fs'),path=require('node:path');
const config=JSON.parse(fs.readFileSync(path.join(__dirname,'.qa-credentials.json'),'utf8').replace(/^\uFEFF/,''));
const env={...config.env,NODE_ENV:'test',APP_URL:'http://127.0.0.1:4183'};
const handler=require('./server.cjs').createHandler({env});const root=path.resolve(__dirname,'../dist');
http.createServer(async(req,res)=>{
 if(req.url==='/__qa'){
  res.writeHead(200,{'Content-Type':'text/html'});return res.end('<h1>Isolated backend QA</h1><p>Synthetic test accounts only. These are not real students.</p><button onclick="login(0)">Sign in as QA account A</button><button onclick="login(1)">Sign in as QA account B</button><script>async function login(account){const r=await fetch("/__qa/login",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({account})});if(r.ok)location.href="/portal";else document.body.append("Sign-in failed");}</script>');
 }
 if(req.url==='/__qa/login'&&req.method==='POST'){
  let raw='';for await(const chunk of req)raw+=chunk;const index=JSON.parse(raw).account;if(index!==0&&index!==1){res.writeHead(400);return res.end();}
  req.url='/api/auth/login';req.body={email:config.accounts[index].email,password:config.accounts[index].password};return handler(req,res);
 }
 if(req.url.startsWith('/api/'))return handler(req,res);
 const pathname=new URL(req.url,'http://local').pathname;let file=path.resolve(root,'.'+decodeURIComponent(pathname));
 if(!file.startsWith(root+path.sep)&&file!==root){res.writeHead(403);return res.end();}
 if(fs.existsSync(file)&&fs.statSync(file).isDirectory())file=path.join(file,'index.html');
 if(!fs.existsSync(file)){res.writeHead(404);return res.end('Page not found');}
 const type={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.mjs':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json'}[path.extname(file)]||'application/octet-stream';res.writeHead(200,{'Content-Type':type,'Cache-Control':'no-store'});if(path.extname(file)==='.html'){const html=fs.readFileSync(file,'utf8').replace('<main ', '<main ');return res.end(html.replace(/(<main\b[^>]*>)/,'$1<aside style="padding:12px;background:#1e3a5f;color:white">LOCAL BACKEND QA — synthetic test accounts; no real student information.</aside>'));}fs.createReadStream(file).pipe(res);
}).listen(4183,'127.0.0.1',()=>console.log('Backend preview: http://127.0.0.1:4183'));
