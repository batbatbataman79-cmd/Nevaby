/* Full rollout QA. PLAYWRIGHT_PATH may point to an existing installation. */
const {chromium}=require(process.env.PLAYWRIGHT_PATH||'playwright');
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const out=path.resolve(process.env.REVIEW_DIR||path.join(root,'review/services'));
const baseURL=process.env.REVIEW_BASE||'http://127.0.0.1:5183';
const services=JSON.parse(fs.readFileSync(path.join(root,'docs/assets/services.json'),'utf8')).filter(s=>!s.url.includes('generalny-podryad')).filter(s=>!process.env.SERVICE_FILTER||s.url.includes(process.env.SERVICE_FILTER));
const widths=(process.env.QA_WIDTHS||'1920,1440,1280,1024,768,430,390,360').split(',').map(Number);
const clean=value=>value.replace(/\u00a0/g,' ');
const safeURL=value=>{try{const u=new URL(value);return u.origin+u.pathname;}catch{return value;}};
(async()=>{
 fs.mkdirSync(out,{recursive:true});
 const browser=await chromium.launch({channel:'chrome',headless:true});
 const context=await browser.newContext();
 const reports=[];
 for(const service of services){
  const slug=service.url.split('/').filter(Boolean).at(-1);
  const folder=path.join(out,slug);fs.mkdirSync(folder,{recursive:true});
  const page=await context.newPage();
  const report={slug,name:service.name,widths:[],jsErrors:[],localResourceErrors:[],externalConsoleErrors:[],interactions:[]};
  page.on('pageerror',e=>report.jsErrors.push(e.message));
  page.on('console',message=>{if(message.type()==='error'){
   const url=safeURL(message.location().url);
   (url.startsWith(baseURL)?report.localResourceErrors:report.externalConsoleErrors).push({message:message.text(),url});
  }});
  page.on('response',response=>{if(response.status()>=400&&response.url().startsWith(baseURL))report.localResourceErrors.push({status:response.status(),url:safeURL(response.url())});});
  for(const width of widths){
   await page.setViewportSize({width,height:width>850?1000:844});
   await page.goto(baseURL+'/design'+service.url,{waitUntil:'domcontentloaded'});
   await page.evaluate(()=>document.fonts.ready);await page.locator('.sv-hero img').evaluate(img=>img.decode());
   const layout=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,overflowHeadings:[...document.querySelectorAll('main h1,main h2,main h3,main dt')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent),benefitColumns:getComputedStyle(document.querySelector('.sv-benefit-grid')).gridTemplateColumns.split(' ').length,brokenImages:[...document.querySelectorAll('main img')].filter(e=>e.complete&&!e.naturalWidth).map(e=>e.getAttribute('src'))}));
   assert(layout.scrollWidth<=width,`${slug}: viewport overflow at ${width}: ${layout.scrollWidth}`);assert.deepEqual(layout.overflowHeadings,[],`${slug}: heading overflow at ${width}`);assert.equal(layout.benefitColumns,width>850?4:2);assert.deepEqual(layout.brokenImages,[]);report.widths.push(layout);
   if([1440,390].includes(width)){
    await page.screenshot({path:path.join(folder,width===1440?'desktop-first-screen.jpg':'mobile-first-screen.jpg'),type:'jpeg',quality:85});
    for(let y=0;y<await page.evaluate(()=>document.documentElement.scrollHeight);y+=650){await page.evaluate(y=>scrollTo(0,y),y);await page.waitForTimeout(60);}
    await page.waitForTimeout(800);await page.evaluate(()=>scrollTo(0,0));await page.waitForTimeout(650);
    await page.screenshot({path:path.join(folder,width===1440?'desktop.jpg':'mobile.jpg'),fullPage:true,type:'jpeg',quality:85});
   }
  }
  await page.setViewportSize({width:390,height:844});await page.emulateMedia({reducedMotion:'reduce'});await page.reload({waitUntil:'domcontentloaded'});
  assert.equal(await page.locator('.scroll-reveal:not(.scroll-visible)').count(),0);report.interactions.push('reduced motion');
  const faq=page.locator('.sv-faq details').first();await faq.locator('summary').focus();await page.keyboard.press('Enter');assert.equal(await faq.getAttribute('open'),'');await page.keyboard.press('Space');assert.equal(await faq.getAttribute('open'),null);report.interactions.push('FAQ Enter/Space');
  await page.evaluate(()=>scrollTo(0,0));await page.locator('.menu-button').click();assert.equal(await page.locator('.menu-button').getAttribute('aria-expanded'),'true');assert(await page.locator('main').evaluate(e=>e.inert));await page.keyboard.press('Escape');report.interactions.push('mobile menu, Escape and background inert');
  await page.locator('.sv-hero [data-inquiry]').click();await page.locator('#inquiry').waitFor({state:'visible'});
  const form=page.locator('#inquiry-form');assert.equal(clean(await form.locator('[name=service]').inputValue()),service.name);
  assert.equal(await form.evaluate(e=>e.checkValidity()),false);
  await form.locator('[name=name]').fill('Проверка прототипа');await form.locator('[name=contact]').fill('-------');await form.locator('[name=consent]').check();assert.equal(await form.evaluate(e=>e.checkValidity()),false);
  await form.locator('[name=contact]').fill('+375290000000');await form.locator('[name=email]').fill('test@example.com');
  await form.locator('[name=brief]').setInputFiles({name:'prototype-brief.pdf',mimeType:'application/pdf',buffer:Buffer.from('%PDF-1.4\nPrototype QA fixture\n%%EOF')});
  assert.equal(await page.locator('.file-name').innerText(),'prototype-brief.pdf');
  await form.locator('[data-legal=privacy]').click();await page.locator('#legal-privacy').waitFor({state:'visible'});await page.locator('#legal-privacy [data-close]').click();assert(await page.locator('#inquiry').isVisible());
  assert.equal(await form.evaluate(e=>e.checkValidity()),true);await form.locator('[type=submit]').click();assert(await page.locator('#inquiry .success').isVisible());await page.keyboard.press('Escape');
  report.interactions.push('service context, required fields, phone, email, consent, attachment, privacy dialog, demo confirmation');
  await page.setViewportSize({width:1440,height:1000});await page.locator('.header [data-inquiry]').click();assert.equal(clean(await form.locator('[name=service]').inputValue()),service.name);await page.keyboard.press('Escape');report.interactions.push('header inquiry context');
  assert.deepEqual(report.jsErrors,[]);assert.deepEqual(report.localResourceErrors,[]);
  fs.writeFileSync(path.join(folder,'results.json'),JSON.stringify(report,null,2));reports.push(report);
  console.log(`PASS ${slug}: ${report.widths.length} widths; FAQ, form, attachment, menu and reduced motion`);await page.close();
 }
 fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(reports,null,2));
 const rows=reports.map(r=>`<tr><th>${r.name}</th><td><a href="${r.slug}/desktop.jpg">Десктоп</a></td><td><a href="${r.slug}/mobile.jpg">Телефон</a></td><td><a href="${r.slug}/results.json">Протокол</a></td></tr>`).join('');
 fs.writeFileSync(path.join(out,'index.html'),'<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>НЕВАСТРОЙ — проверка страниц услуг</title><style>body{font:16px/1.6 system-ui;max-width:1100px;margin:40px auto;padding:0 20px;color:#1f1f1f}table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:14px;border-bottom:1px solid #ddd}a{color:#963b00}@media(max-width:600px){th,td{font-size:13px;padding:10px 6px}}</style><h1>Проверка страниц услуг</h1><p>Полноразмерные скриншоты: 1440 px и 390 px. Формы проверены в демонстрационном режиме, данные не отправлялись.</p><table>'+rows+'</table></html>');
 await browser.close();console.log(`PASS ${reports.length} specialist services. Reports: ${out}`);
})().catch(error=>{console.error(error);process.exit(1);});
