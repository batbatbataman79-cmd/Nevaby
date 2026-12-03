/* Run with PLAYWRIGHT_PATH pointing to an existing Playwright installation. */
const {chromium}=require(process.env.PLAYWRIGHT_PATH||'playwright');
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const out=path.resolve(process.env.REVIEW_DIR||'review/company');
const url=process.env.REVIEW_URL||'http://127.0.0.1:5183/design/o-kompanii/';
(async()=>{
 fs.mkdirSync(out,{recursive:true});
 const browser=await chromium.launch({channel:'chrome',headless:true});
 const page=await browser.newPage();
 const errors=[],failed=[];page.on('pageerror',e=>errors.push(e.message));page.on('response',r=>{if(r.status()>=400&&new URL(r.url()).origin===new URL(url).origin)failed.push(r.url());});
 await page.addInitScript(()=>{
  window.reviewVitals={lcp:0,cls:0};
  new PerformanceObserver(list=>{for(const e of list.getEntries())window.reviewVitals.lcp=e.startTime;}).observe({type:'largest-contentful-paint',buffered:true});
  new PerformanceObserver(list=>{for(const e of list.getEntries())if(!e.hadRecentInput)window.reviewVitals.cls+=e.value;}).observe({type:'layout-shift',buffered:true});
 });
 const results=[];
 for(const width of [1920,1440,1280,1024,768,430,390,360]){
  await page.setViewportSize({width,height:width>850?1000:844});
  await page.goto(url,{waitUntil:'domcontentloaded'});
  await page.evaluate(()=>document.fonts.ready);
  await page.locator('.co-hero-picture img').evaluate(img=>img.decode());
  const result=await page.evaluate(()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,h1:document.querySelectorAll('h1').length,heroHeight:document.querySelector('.co-hero').getBoundingClientRect().height,statsColumns:getComputedStyle(document.querySelector('.co-stats dl')).gridTemplateColumns.split(' ').length,headings:[...document.querySelectorAll('main h1,main h2,main h3')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent),vitals:window.reviewVitals}));
  assert(result.scrollWidth<=width,`Horizontal overflow at ${width}: ${result.scrollWidth}`);assert.equal(result.h1,1);assert.equal(result.statsColumns,width>850?4:2);assert.deepEqual(result.headings,[]);
  results.push(result);
  if([1440,390].includes(width)){
   for(let y=0;y<await page.evaluate(()=>document.documentElement.scrollHeight);y+=650){await page.evaluate(y=>scrollTo(0,y),y);await page.waitForTimeout(100);}
   await page.waitForTimeout(1000);await page.evaluate(()=>scrollTo(0,0));await page.waitForTimeout(700);
   await page.screenshot({path:path.join(out,width===1440?'desktop.jpg':'mobile.jpg'),fullPage:true,type:'jpeg',quality:85});
  }
 }
 await page.emulateMedia({reducedMotion:'reduce'});await page.reload({waitUntil:'domcontentloaded'});
 assert.equal(await page.locator('.scroll-reveal:not(.scroll-visible)').count(),0);
 await page.locator('.menu-button').click();assert.equal(await page.locator('.menu-button').getAttribute('aria-expanded'),'true');assert(await page.locator('main').evaluate(e=>e.inert));await page.keyboard.press('Escape');
 assert.equal(await page.locator('.menu-button').getAttribute('aria-expanded'),'false');
 await page.locator('.co-cta [data-inquiry]').click();await page.locator('#inquiry').waitFor({state:'visible'});
 assert.equal(await page.locator('#inquiry-form').evaluate(e=>e.checkValidity()),false);
 await page.locator('#inquiry-form [name=name]').fill('Проверка прототипа');await page.locator('#inquiry-form [name=contact]').fill('+375290000000');
 assert.equal(await page.locator('#inquiry-form').evaluate(e=>e.checkValidity()),true);
 await page.locator('#inquiry-form button[type=submit]').click();assert.equal(await page.locator('#inquiry-form').isVisible(),false);assert(await page.locator('#inquiry .success').isVisible());
 await page.keyboard.press('Escape');assert.equal(await page.locator('#inquiry').isVisible(),false);
 assert.deepEqual(errors,[]);assert.deepEqual(failed,[]);
 fs.writeFileSync(path.join(out,'results.json'),JSON.stringify({url,widths:results,consoleErrors:errors,failedLocalResources:failed,form:'passed; demo only, no request sent',mobileMenu:'passed',reducedMotion:'passed'},null,2));
 console.log(JSON.stringify({widths:results,form:'passed',mobileMenu:'passed',errors,failed,screenshots:out},null,2));await browser.close();
})().catch(error=>{console.error(error);process.exit(1);});
