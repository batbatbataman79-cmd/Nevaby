const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const page=fs.readFileSync(`${__dirname}/../docs/design/uslugi/generalny-podryad/index.html`,'utf8');
test('General contracting SEO, staging exclusions and complete service structure',()=>{
 assert.match(page,/<meta name="robots" content="noindex,nofollow">/);
 assert.match(page.replace(/\u00a0/g,' '),/<title>Генеральный подряд в Минске и Беларуси — НЕВАСТРОЙ<\/title>/);
 assert.equal((page.match(/<h1\b/g)||[]).length,1);
 assert.equal((page.match(/rel="canonical"/g)||[]).length,1);
 const graph=JSON.parse(page.match(/<script type="application\/ld\+json">(.*?)<\/script>/s)[1])['@graph'];
 assert.equal(graph.find(item=>item['@type']==='Service').provider.legalName,'ООО «Авикомтрейд»');
 assert.equal(graph.find(item=>item['@type']==='BreadcrumbList').itemListElement.length,3);
 for(const id of ['overview','scope','portfolio','cooperation','price','expertise','faq','related','contact-project'])assert(page.includes(`id="${id}"`));
 assert.doesNotMatch(page,/<(?:p|span) class="eyebrow"/);
 assert.equal((page.match(/class="sv-case"/g)||[]).length,3);
});
test('Existing inquiry is extended with valid telephone pattern, consent and optional email',()=>{
 const input=page.match(/<input name="contact"[^>]+>/)[0];
 const phone=new RegExp(`^(?:${input.match(/pattern="([^"]+)"/)[1]})$`,'v');
 assert(phone.test('+375 (29) 000-00-00'));assert(!phone.test('-------'));
 assert.match(page,/name="consent" required/);assert.match(page,/name="email" type="email"/);
 assert.match(page,/id="legal-privacy"/);assert.match(page,/name="brief"/);
 assert.match(page,/fetchpriority="high"/);assert.match(page,/srcset=/);
 assert.match(page,/Иллюстрации услуги: AI/);
});
