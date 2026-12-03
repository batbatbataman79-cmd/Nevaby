const {chromium}=require(process.env.PLAYWRIGHT_PATH||'playwright');
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const out=path.resolve(process.env.REVIEW_DIR||'review/generalny-podryad');
const url=process.env.REVIEW_URL||'http://127.0.0.1:5183/design/uslugi/generalny-podryad/';
const resourceURL=value=>{try{const u=new URL(value);return u.origin+u.pathname;}catch{return value;}};
(async()=>{
 fs.mkdirSync(out,{recursive:true});
 const browser=await chromium.launch({channel:'chrome',headless:true});
 const page=await browser.newPage();
 const errors=[],failed=[],consoleErrors=[],requestFailures=[];
 page.on('pageerror',e=>errors.push(e.message));page.on('console',message=>{if(message.type()==='error')consoleErrors.push({message:message.text(),url:resourceURL(message.location().url)});});
 page.on('requestfailed',request=>requestFailures.push({url:resourceURL(request.url()),error:request.failure()?.errorText}));
 page.on('response',r=>{if(r.status()>=400&&new URL(r.url()).origin===new URL(url).origin)failed.push(r.url());});
 const results=[];
 for(const width of [1920,1440,1280,1024,768,430,390,360]){
  await page.setViewportSize({width,height:width>850?1000:844});
  await page.goto(url,{waitUntil:'domcontentloaded'});await page.evaluate(()=>document.fonts.ready);
  await page.locator('.sv-hero img').evaluate(img=>img.decode());
  const result=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,h1:document.querySelectorAll('h1').length,benefitColumns:getComputedStyle(document.querySelector('.sv-benefit-grid')).gridTemplateColumns.split(' ').length,overflowHeadings:[...document.querySelectorAll('main h1,main h2,main h3,main dt')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent),badImages:[...document.querySelectorAll('main img')].filter(e=>e.complete&&!e.naturalWidth).map(e=>e.src)}));
  assert(result.scrollWidth<=width,`Overflow at ${width}: ${result.scrollWidth}`);assert.equal(result.h1,1);assert.equal(result.benefitColumns,width>850?4:2);assert.deepEqual(result.overflowHeadings,[]);assert.deepEqual(result.badImages,[]);results.push(result);
  if([1440,390].includes(width)){
   for(let y=0;y<await page.evaluate(()=>document.documentElement.scrollHeight);y+=650){await page.evaluate(y=>scrollTo(0,y),y);await page.waitForTimeout(70);}
   await page.waitForTimeout(800);await page.evaluate(()=>scrollTo(0,0));await page.waitForTimeout(700);
   await page.screenshot({path:path.join(out,width===1440?'desktop.jpg':'mobile.jpg'),fullPage:true,type:'jpeg',quality:85});
  }
 }
 const summary=page.locator('.sv-faq summary').first();await summary.focus();await page.keyboard.press('Enter');await page.waitForTimeout(350);
 assert.equal(await page.locator('.sv-faq details').first().getAttribute('open'),'');assert(await page.locator('.sv-faq .sv-answer').first().isVisible());await page.keyboard.press('Space');await page.waitForTimeout(350);assert.equal(await page.locator('.sv-faq details').first().getAttribute('open'),null);
 await page.emulateMedia({reducedMotion:'reduce'});await page.reload({waitUntil:'domcontentloaded'});assert.equal(await page.locator('.scroll-reveal:not(.scroll-visible)').count(),0);
 await page.locator('.menu-button').click();assert.equal(await page.locator('.menu-button').getAttribute('aria-expanded'),'true');assert(await page.locator('main').evaluate(e=>e.inert));await page.keyboard.press('Escape');
 await page.locator('.sv-hero [data-inquiry]').click();await page.locator('#inquiry').waitFor({state:'visible'});
 assert.equal((await page.locator('#inquiry-form [name=service]').inputValue()).replace(/\u00a0/g,' '),'Генеральный подряд');
 assert.equal(await page.locator('#inquiry-form').evaluate(e=>e.checkValidity()),false);
 await page.locator('#inquiry-form [name=name]').fill('Проверка прототипа');await page.locator('#inquiry-form [name=contact]').fill('-------');await page.locator('#inquiry-form [name=consent]').check();assert.equal(await page.locator('#inquiry-form').evaluate(e=>e.checkValidity()),false);
 await page.locator('#inquiry-form [name=contact]').fill('+375290000000');await page.locator('#inquiry-form [name=email]').fill('test@example.com');
 await page.locator('#inquiry [data-legal=privacy]').click();await page.locator('#legal-privacy').waitFor({state:'visible'});await page.locator('#legal-privacy [data-close]').click();assert(await page.locator('#inquiry').isVisible());
 assert.equal(await page.locator('#inquiry-form').evaluate(e=>e.checkValidity()),true);
 await page.locator('#inquiry-form [type=submit]').click();assert(await page.locator('#inquiry .success').isVisible());await page.keyboard.press('Escape');
 await page.setViewportSize({width:1440,height:1000});await page.locator('.sv-final [data-inquiry]').click();assert.equal((await page.locator('#inquiry-form [name=service]').inputValue()).replace(/\u00a0/g,' '),'Генеральный подряд');await page.keyboard.press('Escape');
 assert.deepEqual(errors,[]);assert.deepEqual(failed,[]);
 assert(!consoleErrors.some(error=>error.url.startsWith(new URL(url).origin)), 'Local resource console error');
 fs.writeFileSync(path.join(out,'results.json'),JSON.stringify({url,widths:results,jsErrors:errors,consoleErrors,requestFailures,failedLocalResources:failed,faq:'keyboard open/close passed',form:'validation, consent, privacy dialog, context and demo confirmation passed; no transmission',mobileMenu:'passed',reducedMotion:'passed'},null,2));
 console.log(JSON.stringify({widths:results,jsErrors:errors,consoleErrors,requestFailures,failedLocalResources:failed,interactions:'passed'},null,2));await browser.close();
})().catch(error=>{console.error(error);process.exit(1);});
