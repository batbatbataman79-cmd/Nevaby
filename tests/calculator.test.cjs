const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const model=require('../design/calculator.js');
const base={work:'paving',volume:'100',location:'minsk',access:'normal',timing:'planned'};
test('work units and base ranges produce the expected BYN estimate',()=>{
 assert.deepEqual([model.estimate(base).low,model.estimate(base).high],[2200,4000]);
 for(const [work,low,high] of [['concrete',16000,26000],['masonry',6000,10000],['pipes',2600,6000]]){
  const result=model.estimate({...base,work});assert.deepEqual([result.low,result.high],[low,high]);
 }
 assert.equal(model.works.paving.unit,'м²');assert.equal(model.works.masonry.unit,'м³');assert.equal(model.works.pipes.unit,'пог. м');
});
test('decimal comma, condition factors and outward rounding are consistent',()=>{
 const r=model.estimate({...base,volume:'12,5',location:'region',access:'limited',timing:'urgent'});
 const factor=1.08*1.15*1.15;assert.equal(r.amount,12.5);assert.equal(r.factor,factor);
 assert(r.low<=12.5*22*factor);assert(r.high>=12.5*40*factor);
 assert(model.estimate({...base,access:'tight'}).high>model.estimate(base).high);
});
test('invalid input cannot yield a price or overflow the estimate',()=>{
 for(const volume of ['',0,-1,'1e4','Infinity','NaN','<script>','1.234','100001'])assert.throws(()=>model.estimate({...base,volume}));
 for(const key of ['work','location','access','timing'])assert.throws(()=>model.estimate({...base,[key]:'__proto__'}));
 assert.doesNotThrow(()=>model.estimate({...base,volume:'0,01'}));
});
test('all design routes receive one accessible calculator, with no price gate or sending form',()=>{
 const root=path.resolve(__dirname,'../docs/design');
 function files(dir){return fs.readdirSync(dir,{withFileTypes:true}).flatMap(f=>f.isDirectory()?files(path.join(dir,f.name)):f.name.endsWith('.html')?[path.join(dir,f.name)]:[])}
 const pages=files(root);assert.equal(pages.length,30);
 for(const file of pages){const s=fs.readFileSync(file,'utf8');assert.equal((s.match(/id="work-calculator"/g)||[]).length,1);assert(s.includes('aria-controls="work-calculator"'));assert(s.includes('design/calculator.js?v='));assert(s.includes('design/calculator.css?v='));assert(s.includes('noindex,nofollow'));}
 assert.equal(fs.readFileSync(path.join(root,'calculator.js'),'utf8'),fs.readFileSync(path.resolve(__dirname,'../design/calculator.js'),'utf8'));
});
