const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
const data=JSON.parse(fs.readFileSync(path.join(root,'design/projects.json'),'utf8'));
const source=JSON.parse(fs.readFileSync(path.join(root,'source-content.json'),'utf8')).projects;
const html=fs.readFileSync(path.join(root,'docs/design/obekty/index.html'),'utf8');
test('every original portfolio record survives exactly once with its complete text',()=>{
 const records=data.projects.flatMap(p=>p.stages);
 const expected=source.flatMap((g,gi)=>g.items.map((text,i)=>({key:`${gi}:${i}`,text:gi===0?g.items.join(' '):text})).filter((_,i)=>gi!==0||i===0));
 assert.equal(records.length,50);assert.equal(new Set(records.map(s=>s.sourceRecord)).size,50);
 for(const r of expected)assert.equal(records.find(s=>s.sourceRecord===r.key)?.description,r.text,r.key);
 assert.equal(data.projects.length,42);assert.equal(data.merges.length,7);
});
test('years respect documented spans, open dates and separated mentions',()=>{
 assert.deepEqual(data.projects.find(p=>p.id==='minsk-mir').years,[2020]);
 assert.equal(data.projects.find(p=>p.id==='minsk-mir').endYear,null);
 assert.deepEqual(data.projects.find(p=>p.id==='mikhanovichi').years,[2013,2015]);
 assert.deepEqual(data.projects.find(p=>p.id==='belexpo').years,[2024,2025]);
 assert.deepEqual(data.projects.find(p=>p.id==='skoriny').years,[2018,2019]);
 for(const p of data.projects)assert.deepEqual(p.years,[...new Set(p.stages.flatMap(s=>s.years))].sort((a,b)=>a-b));
});
test('real pictures and all original source galleries are retained without invented images',()=>{
 assert.equal(data.projects.filter(p=>p.photo).length,7);
 assert.equal(data.projects.filter(p=>!p.photo).length,35);
 const available=new Set([...data.projects.flatMap(p=>p.gallery),...data.unassignedGalleries.flatMap(g=>g.images)]);
 for(const s of source.flatMap(g=>g.images))assert(available.has(s),s);
 for(const s of available)assert(fs.existsSync(path.join(root,'docs',s)),s);
});
test('catalogue is server-rendered, semantic, unindexed and uses preserved routes',()=>{
 assert.equal((html.match(/class="oc-card"/g)||[]).length,42);
 assert.equal((html.match(/<h1[ >]/g)||[]).length,1);
 assert(html.includes('noindex,nofollow'));assert(html.includes('rel="canonical"'));
 assert(html.includes('CollectionPage'));assert(html.includes('ItemList'));assert(html.includes('BreadcrumbList'));
 assert(!html.includes('class="project-archive"'));assert(!html.includes('class="featured-projects"'));
 for(const p of data.projects){assert(html.includes(`id="project-${p.id}"`));if(p.url)assert(html.includes(`href="${p.url}"`));}
 assert.equal(html,fs.readFileSync(path.join(root,'design/obekty/index.html'),'utf8'));
});
