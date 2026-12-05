const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..'),read=p=>fs.readFileSync(path.join(root,p),'utf8');
const html=read('docs/design/index.html');
test('preloader loads the generated helmet and displays the uppercase statement',()=>{
 assert.match(html,/<img class="pl-helmet"[^>]+src="design\/assets\/preloader-helmet\.webp\?v=/);
 assert(html.includes('ЗА КАЖДЫМ ОБЪЕКТОМ'));
 assert(html.includes('СИСТЕМА РЕШЕНИЙ'));
 assert(html.includes('rel="preload" as="image"'));
 assert(fs.statSync(path.join(root,'docs/design/assets/preloader-helmet.webp')).size<250000);
});
test('every design route gets one loader and staging restrictions stay intact',()=>{
 function files(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(f=>f.isDirectory()?files(path.join(dir,f.name)):f.name.endsWith('.html')?[path.join(dir,f.name)]:[])}
 const pages=files(path.join(root,'docs/design'));assert.equal(pages.length,30);
 for(const page of pages){const s=fs.readFileSync(page,'utf8');assert.equal((s.match(/id="brand-preloader"/g)||[]).length,1);assert(s.includes('design/preloader.css?v='));assert(s.includes('design/preloader.js?v='));assert(s.includes('noindex,nofollow'));}
 assert(!read('docs/index.html').includes('brand-preloader'));
});
