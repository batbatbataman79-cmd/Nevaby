const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const root=path.resolve(__dirname,'..'),read=p=>fs.readFileSync(path.join(root,p),'utf8');
const html=read('docs/design/index.html'),original=read('design/assets/preloader-symbol.svg');
test('helmet carries the supplied symbol without changing its contours',()=>{
 const logo=html.match(/<g class="pl-helmet-symbol".*?<\/g>/s)[0];
 const paths=[...original.matchAll(/<path[^>]+d="([^"]+)"/g)];
 assert.equal(paths.length,2);
 for(const p of paths)assert(logo.includes(`d="${p[1]}"`));
 assert(html.includes('За каждым объектом'));
 assert(html.includes('система решений'));
});
test('every design route gets one loader and staging restrictions stay intact',()=>{
 function files(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(f=>f.isDirectory()?files(path.join(dir,f.name)):f.name.endsWith('.html')?[path.join(dir,f.name)]:[])}
 const pages=files(path.join(root,'docs/design'));assert.equal(pages.length,30);
 for(const page of pages){const s=fs.readFileSync(page,'utf8');assert.equal((s.match(/id="brand-preloader"/g)||[]).length,1);assert(s.includes('design/preloader.css?v='));assert(s.includes('design/preloader.js?v='));assert(s.includes('noindex,nofollow'));}
 assert(!read('docs/index.html').includes('brand-preloader'));
});
