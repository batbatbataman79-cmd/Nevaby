const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const root=path.resolve(__dirname,'..'),read=p=>fs.readFileSync(path.join(root,p),'utf8');
const html=read('docs/design/index.html'),original=read('docs/assets/compact_color.svg');
test('preloader uses exactly the original logo contours split into three emblem pieces',()=>{
 const logo=html.match(/<svg class="pl-logo".*?<\/svg>/s)[0];
 const parts=[...logo.matchAll(/<path class="pl-part [^"]+" fill="([^"]+)" d="([^"]+)"/g)];assert.equal(parts.length,3);
 const paths=[...original.matchAll(/<path[^>]+d="([^"]+)"/g)];
 assert.equal(parts[0][2]+' '+parts[1][2],paths[0][1]);assert.equal(parts[2][2],paths[1][1]);
 for(const p of paths.slice(2))assert(logo.includes(`d="${p[1]}"`));
 assert.equal((logo.match(/<path/g)||[]).length,13);
});
test('every design route gets one loader and staging restrictions stay intact',()=>{
 function files(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(f=>f.isDirectory()?files(path.join(dir,f.name)):f.name.endsWith('.html')?[path.join(dir,f.name)]:[])}
 const pages=files(path.join(root,'docs/design'));assert.equal(pages.length,30);
 for(const page of pages){const s=fs.readFileSync(page,'utf8');assert.equal((s.match(/id="brand-preloader"/g)||[]).length,1);assert(s.includes('design/preloader.css?v='));assert(s.includes('design/preloader.js?v='));assert(s.includes('noindex,nofollow'));}
 assert(!read('docs/index.html').includes('brand-preloader'));
});
