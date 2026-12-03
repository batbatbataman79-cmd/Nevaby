const menu=document.querySelector('.menu-button'),nav=document.querySelector('#navigation');
function setMenu(open){
 menu.setAttribute('aria-expanded',String(open));menu.setAttribute('aria-label',open?'Закрыть меню':'Открыть меню');nav.classList.toggle('open',open);document.body.style.overflow=open?'hidden':'';
 document.querySelectorAll('main,footer,.mobile-cta').forEach(element=>element.inert=open);
 if(open){nav.scrollTop=0;menu.focus();}else if(nav.contains(document.activeElement)){menu.focus();}
}
menu.addEventListener('click',()=>setMenu(menu.getAttribute('aria-expanded')!=='true'));
function closeMenu(){setMenu(false);}
document.addEventListener('keydown',e=>{
 if(e.key==='Escape')closeMenu();
 if(e.key==='Tab'&&menu.getAttribute('aria-expanded')==='true'){
  const controls=[menu,...nav.querySelectorAll('a[href],button,summary')].filter(element=>element.getClientRects().length>0);
  const index=controls.indexOf(document.activeElement);e.preventDefault();controls[(index+(e.shiftKey?-1:1)+controls.length)%controls.length].focus();
 }
});
matchMedia('(min-width:851px)').addEventListener('change',event=>{if(event.matches)closeMenu();});
nav.addEventListener('click',e=>{if(e.target.closest('a,button'))closeMenu();});
const inquiry=document.querySelector('#inquiry'),form=document.querySelector('#inquiry-form'),success=document.querySelector('.success');
function resetForm(){form.reset();form.hidden=false;success.hidden=true;document.querySelector('.file-name').textContent='Файл остаётся на вашем устройстве';}
document.querySelectorAll('[data-inquiry]').forEach(btn=>btn.addEventListener('click',()=>{resetForm();const subject=btn.dataset.inquiry||'';const option=[...form.elements.service.options].find(o=>o.value.replace(/\u00a0/g,' ')===subject.replace(/\u00a0/g,' '));if(option){form.elements.service.value=option.value;}else{form.elements.message.value='Интересует техника: '+subject;}inquiry.showModal();}));
document.querySelectorAll('dialog').forEach(dialog=>{dialog.querySelectorAll('.dialog-close,[data-close]').forEach(btn=>btn.addEventListener('click',()=>dialog.close()));dialog.addEventListener('click',e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close();}});});
form.addEventListener('submit',e=>{e.preventDefault();if(!form.reportValidity())return;form.hidden=true;success.hidden=false;inquiry.scrollTop=0;success.querySelector('button').focus();});
document.querySelector('[data-reset-form]').addEventListener('click',resetForm);
inquiry.addEventListener('close',resetForm);
form.elements.brief.addEventListener('change',()=>{document.querySelector('.file-name').textContent=form.elements.brief.files[0]?.name||'Файл остаётся на вашем устройстве';});
document.querySelectorAll('.about-prototype').forEach(btn=>btn.addEventListener('click',()=>document.querySelector('#prototype-info').showModal()));
document.querySelectorAll('[data-filter]').forEach(btn=>btn.addEventListener('click',()=>{document.querySelectorAll('[data-filter]').forEach(b=>{b.classList.toggle('active',b===btn);b.setAttribute('aria-pressed',String(b===btn));});let count=0;document.querySelectorAll('.filter-grid>[data-category]').forEach(card=>{card.hidden=!/^Вс[ея]/.test(btn.dataset.filter)&&card.dataset.category!==btn.dataset.filter;if(!card.hidden)count++;});document.querySelector('#filter-status').textContent=`Показано: ${count}`;}));
document.querySelectorAll('[data-image]').forEach(btn=>btn.addEventListener('click',()=>{const d=document.querySelector('#image-viewer');d.querySelector('img').src=btn.dataset.image;d.querySelector('img').alt=btn.querySelector('img')?.alt||'Увеличенная фотография';d.showModal();}));
document.querySelector('#archive-period')?.addEventListener('change',e=>{document.querySelectorAll('.archive-year').forEach(section=>{section.hidden=Boolean(e.target.value)&&section.dataset.year!==e.target.value;if(e.target.value&&!section.hidden)section.open=true;});});
const mobileCTA=document.querySelector('.mobile-cta');
if(mobileCTA&&'IntersectionObserver'in window){
 const visible=new Set();const observer=new IntersectionObserver(entries=>{entries.forEach(entry=>{entry.isIntersecting?visible.add(entry.target):visible.delete(entry.target);});mobileCTA.classList.toggle('is-hidden',visible.size>0);},{threshold:0});
 document.querySelectorAll('main [data-inquiry],.inline-inquiry,footer').forEach(element=>observer.observe(element));
}
document.documentElement.dataset.appReady='true';
