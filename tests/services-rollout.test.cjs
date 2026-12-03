const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.join(__dirname,'..');
const services=JSON.parse(fs.readFileSync(path.join(root,'docs/assets/services.json'),'utf8')).filter(s=>!s.url.includes('generalny-podryad'));
const text=value=>value.replace(/\u00a0/g,' ');
test('Twelve specialist pages retain routes, unique metadata and matching service context',()=>{
 const titles=new Set(),descriptions=new Set(),heroImages=new Set();
 assert.equal(services.length,12);
 for(const service of services){
  const slug=service.url.split('/').filter(Boolean).at(-1);
  const html=fs.readFileSync(path.join(root,'docs/design',service.url,'index.html'),'utf8');
  assert.equal((html.match(/<h1\b/g)||[]).length,1,slug);
  assert.match(html,/<meta name="robots" content="noindex,nofollow">/);
  const title=text(html.match(/<title>(.*?)<\/title>/s)[1]);assert(title.includes(service.name));titles.add(title);
  descriptions.add(html.match(/<meta name="description" content="([^"]+)"/)[1]);
  const canonical=html.match(/rel="canonical" href="([^"]+)"/)[1];assert(canonical.endsWith(`/design${service.url}index.html`));
  assert(html.includes(`data-service-name="${service.name}"`));
  const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);assert.equal(ids.length,new Set(ids).size,`Duplicate id: ${slug}`);
  const graph=JSON.parse(html.match(/<script type="application\/ld\+json">(.*?)<\/script>/s)[1])['@graph'];
  assert.equal(graph.find(item=>item['@type']==='Service').serviceType,service.name);
  assert.equal(graph.find(item=>item['@type']==='BreadcrumbList').itemListElement.at(-1).name,service.name);
  const hero=html.match(/<section class="sv-hero".*?<\/section>/s)[0];assert.match(hero,/fetchpriority="high"/);assert.doesNotMatch(hero,/loading="lazy"/);
  heroImages.add(hero.match(/<img src="([^"]+)"/)[1]);
  for(const id of ['overview','scope','technology','applications','initial-data','price','faq','related','contact-project'])assert(ids.includes(id),`${slug}: ${id}`);
  assert.doesNotMatch(html,/<(?:p|span) class="eyebrow"/);assert.match(html,/Иллюстрации услуги: AI/);
  assert.match(html,/name="consent" required/);assert.match(html,/id="legal-privacy"/);
 }
 assert.equal(titles.size,12);assert.equal(descriptions.size,12);assert.equal(heroImages.size,12);
});
test('Unverified specialist case claims are omitted',()=>{
 for(const slug of ['gnb','demontazhnye-raboty','zemlyanye-raboty','santekhnicheskie-raboty']){
  const html=fs.readFileSync(path.join(root,`docs/design/uslugi/${slug}/index.html`),'utf8');
  assert(!html.includes('class="sv-evidence"'),slug);
 }
});
