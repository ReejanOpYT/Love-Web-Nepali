const http = require('http');
const fs = require('fs');
const path = require('path');
const root = __dirname;
const mime = {
  '.html':'text/html; charset=utf-8','.js':'application/javascript','.css':'text/css',
  '.gif':'image/gif','.mp4':'video/mp4','.mpeg':'audio/mpeg','.mp3':'audio/mpeg',
  '.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg','.webp':'image/webp',
  '.svg':'image/svg+xml','.ico':'image/x-icon','.json':'application/json','.txt':'text/plain'
};
const server = http.createServer((req,res)=>{
  let url = decodeURIComponent(req.url.split('?')[0]);
  if (url === '/') url = '/index.html';
  const file = path.join(root, url);
  if (!file.startsWith(root)) { res.statusCode=403; res.end('forbidden'); return; }
  fs.stat(file,(err,st)=>{
    if (err || !st.isFile()) { res.statusCode=404; res.end('not found'); return; }
    res.setHeader('Content-Type', mime[path.extname(file).toLowerCase()] || 'application/octet-stream');
    res.setHeader('Content-Length', st.size);
    fs.createReadStream(file).pipe(res);
  });
});
server.listen(8080, '0.0.0.0', ()=> console.log('serving on http://0.0.0.0:8080'));
