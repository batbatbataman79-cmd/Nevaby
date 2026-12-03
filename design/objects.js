(()=>{
 const root=document.querySelector('.oc-catalog');if(!root)return;
 const cards=[...root.querySelectorAll('.oc-card')],buttons=[...root.querySelectorAll('[data-oc-year]')];
 const load=root.querySelector('.oc-load'),reset=root.querySelector('.oc-reset'),status=root.querySelector('#oc-status');
 const storageKey='nevaby-object-catalog:'+location.pathname.replace(/index\.html$/,'');
 let year='all',limit=12,returnFocus,previousOverflow='',filterAnimation;
 try{const saved=JSON.parse(sessionStorage.getItem(storageKey));if(saved&&buttons.some(b=>b.dataset.ocYear===saved.year)){year=saved.year;limit=Math.max(12,Number(saved.limit)||12);}}catch{}
 function save(){try{sessionStorage.setItem(storageKey,JSON.stringify({year,limit,scroll:scrollY}));}catch{}}
 function update(animate=false){
  const found=cards.filter(card=>year==='all'||(year==='unknown'?!card.dataset.years:card.dataset.years.split(',').includes(year)));
  cards.forEach(card=>{card.hidden=true;});found.slice(0,limit).forEach(card=>{card.hidden=false;});
  buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.ocYear===year)));
  reset.hidden=year==='all';load.hidden=found.length<=limit;
  status.textContent=`Найдено объектов: ${found.length}. Показано: ${Math.min(limit,found.length)}.`;
  filterAnimation?.cancel();
  if(animate&&!matchMedia('(prefers-reduced-motion: reduce)').matches)filterAnimation=root.querySelector('.oc-grid').animate([{opacity:.75},{opacity:1}],{duration:180,easing:'ease-out'});
 }
 buttons.forEach(button=>button.addEventListener('click',()=>{year=button.dataset.ocYear;limit=12;update(true);save();}));
 reset.addEventListener('click',()=>{year='all';limit=12;update();buttons[0].focus();save();});
 load.addEventListener('click',()=>{const before=cards.filter(c=>!c.hidden);limit+=12;update();const next=cards.find(c=>!c.hidden&&!before.includes(c));next?.querySelector('.oc-more')?.focus({preventScroll:true});save();});
 root.querySelector('.oc-controls').hidden=false;update();
 addEventListener('pagehide',save);
 const hashCard=location.hash.startsWith('#project-')?cards.find(c=>'#'+c.id===location.hash):null;
 if(hashCard){year='all';limit=Math.ceil((cards.indexOf(hashCard)+1)/12)*12;update();requestAnimationFrame(()=>hashCard.scrollIntoView());}
 else {try{const saved=JSON.parse(sessionStorage.getItem(storageKey));if(saved?.scroll>0)requestAnimationFrame(()=>scrollTo(0,saved.scroll));}catch{}}
 const dialog=document.querySelector('#object-detail'),content=dialog.querySelector('.oc-dialog-content');
 root.querySelectorAll('.oc-details>summary').forEach(summary=>summary.addEventListener('click',event=>{
  event.preventDefault();returnFocus=summary;const body=summary.nextElementSibling.cloneNode(true);
  body.querySelector('h2').id='oc-dialog-title';content.replaceChildren(body);bindFallbacks(content);
  previousOverflow=document.body.style.overflow;document.body.style.overflow='hidden';dialog.showModal();
 }));
 dialog.addEventListener('close',()=>{document.body.style.overflow=previousOverflow;returnFocus?.focus({preventScroll:true});content.replaceChildren();});
 function bindFallbacks(scope){scope.querySelectorAll('.oc-image>img').forEach(img=>{
  function failed(){img.hidden=true;const frame=img.closest('.oc-image');frame.classList.add('oc-image-failed');frame.querySelector('.oc-placeholder').removeAttribute('aria-hidden');}
  img.addEventListener('error',failed,{once:true});if(img.complete&&!img.naturalWidth)failed();
 });}
 bindFallbacks(root);
})();
