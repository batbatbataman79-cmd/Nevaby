const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const page=fs.readFileSync(path.join(__dirname,'../docs/design/index.html'),'utf8');
const pattern=page.match(/name="phone"[^>]*pattern="([^"]+)"/)[1];
test('Phone pattern compiles in the browser Unicode Sets mode and rejects invalid contacts',()=>{
 const phone=new RegExp(`^(?:${pattern})$`,'v');
 for(const value of ['abcdefg','-------','123456','+375abc1234567','+1234567890123456','++375290000000']) assert.equal(phone.test(value),false,value);
 for(const value of ['+375 (29) 000-00-00','+375290000000','1234567','8 (017) 334-66-14']) assert.equal(phone.test(value),true,value);
});
