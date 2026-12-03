const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const page=fs.readFileSync(`${__dirname}/../docs/design/o-kompanii/index.html`,'utf8');
const clean=s=>s.replace(/\u00a0/g,' ');
test('About page keeps staging exclusions and complete page metadata',()=>{
 assert.match(page,/<meta name="robots" content="noindex,nofollow">/);
 assert.match(clean(page),/<title>О компании НЕВАСТРОЙ — строительная организация в Минске<\/title>/);
 assert.equal((page.match(/<h1\b/g)||[]).length,1);
 assert.equal((page.match(/rel="canonical"/g)||[]).length,1);
 for(const tag of ['title','description','type','locale','url','image'])assert.equal((page.match(new RegExp(`property="og:${tag}"`,'g'))||[]).length,1);
 const graph=JSON.parse(page.match(/<script type="application\/ld\+json">(.*?)<\/script>/s)[1])['@graph'];
 for(const type of ['Organization','AboutPage','BreadcrumbList'])assert(graph.some(item=>item['@type']===type));
 assert.equal(graph.find(item=>item['@type']==='Organization').taxID,'191773148');
});
test('Hero loads eagerly; generated illustrations are disclosed; map and modal stay present',()=>{
 const hero=page.match(/<picture class="co-hero-picture">(.*?)<\/picture>/s)[1];
 assert.match(hero,/fetchpriority="high"/);assert.doesNotMatch(hero,/loading="lazy"/);assert.match(hero,/srcset=/);
 assert.match(page,/Архитектурные иллюстрации: AI/);assert.match(page,/<iframe/);assert.match(page,/id="inquiry-form"/);
 assert.doesNotMatch(page,/<(?:p|span) class="eyebrow"/);
 assert.match(clean(page),/2013 год не является датой основания/);
});
