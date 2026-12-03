const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('fs'),path=require('path');
const root=path.resolve(__dirname,'..'),read=p=>fs.readFileSync(path.join(root,p),'utf8');
const source=JSON.parse(read('source-content.json')).equipment,assets=JSON.parse(read('design/equipment-assets.json'));
test('all equipment identities, categories, original photos and enquiry subjects are retained',()=>{
 const html=read('docs/design/nasha-tekhnika/index.html'),old=read('docs/nasha-tekhnika/index.html');
 const clean=s=>s.replace(/\u00a0/g,' ');
 assert.equal((html.match(/<article class="equipment-card"/g)||[]).length,16);
 assert.equal((html.match(/data-filter=/g)||[]).length,4);
 assert.deepEqual([...html.matchAll(/data-category="([^"]*)"/g)].map(m=>m[1]),[...old.matchAll(/data-category="([^"]*)"/g)].map(m=>m[1]));
 for(const p of source){assert(clean(html).includes(p.name));assert(html.includes(`data-image="${p.src}"`));assert(clean(html).includes(`data-inquiry="${p.name}"`));}
 assert.equal((html.match(/<h1[ >]/g)||[]).length,1);assert(html.includes('noindex,nofollow'));
});
test('isolated assets exist, have documented origin and match published source',()=>{
 assert.equal(assets.length,16);assert.equal(new Set(assets.map(a=>a.file)).size,16);
 assert.equal(assets.filter(a=>a.method==='background-cutout').length,5);
 assert.equal(assets.filter(a=>a.method==='reference-edit').length,11);
 for(const p of assets){assert(source.some(s=>s.src===p.original&&s.name===p.name));const local=fs.readFileSync(path.join(root,'design/assets/equipment',p.file));assert.equal(local.toString('ascii',0,4),'RIFF');assert.deepEqual(local,fs.readFileSync(path.join(root,'docs/design/assets/equipment',p.file)));}
 assert.equal(read('design/nasha-tekhnika/index.html'),read('docs/design/nasha-tekhnika/index.html'));
});
