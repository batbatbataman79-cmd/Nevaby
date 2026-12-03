(()=>{
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 const header=document.querySelector('.header');
 let last=scrollY,travel=0,direction=0,frame=false;
 addEventListener('scroll',()=>{if(frame)return;frame=true;requestAnimationFrame(()=>{const y=Math.max(0,scrollY),delta=y-last;const next=Math.sign(delta);if(next!==direction){travel=0;direction=next;}travel+=Math.abs(delta);if(y<60||header.contains(document.activeElement)||document.querySelector('#navigation.open')||header.querySelector('details[open]'))header.classList.remove('header-hidden');else if(travel>14)header.classList.toggle('header-hidden',delta>0);last=y;frame=false;});},{passive:true});
 header.addEventListener('focusin',()=>header.classList.remove('header-hidden'));
 if(!reduced.matches&&'IntersectionObserver' in window){
  const blocks=[...document.querySelectorAll('main>section:not(.design-hero):not(.statement)>.wrap,footer>.wrap')];
  const observer=new IntersectionObserver(entries=>{for(const entry of entries){if(entry.isIntersecting){entry.target.classList.add('scroll-visible');observer.unobserve(entry.target);}}},{rootMargin:'0px 0px -6% 0px',threshold:0});
  for(const block of blocks){if(block.getBoundingClientRect().top>=innerHeight){block.classList.add('scroll-reveal');observer.observe(block);}}
  document.addEventListener('focusin',event=>event.target.closest('.scroll-reveal')?.classList.add('scroll-visible'));
  reduced.addEventListener('change',()=>{if(reduced.matches){observer.disconnect();blocks.forEach(block=>block.classList.add('scroll-visible'));}});
 }
 const panel=document.querySelector('.statement>.wrap');
 if(panel&&!reduced.matches){
  panel.classList.add('statement-ready');let revealAt=0,highlightTimer;
  function highlight(){const r=panel.getBoundingClientRect();const centered=Math.abs(r.top+r.height/2-innerHeight/2)<innerHeight*.18;if(centered&&revealAt&&performance.now()-revealAt>=800)panel.classList.add('statement-lit');}
  new IntersectionObserver(entries=>{for(const entry of entries){if(entry.isIntersecting){if(!revealAt){revealAt=performance.now();panel.classList.add('statement-visible');highlightTimer=setTimeout(highlight,850);}}else{revealAt=0;clearTimeout(highlightTimer);panel.classList.remove('statement-visible','statement-lit');}}},{threshold:.15}).observe(panel);
  addEventListener('scroll',highlight,{passive:true});addEventListener('resize',highlight);
 }
 document.querySelectorAll('[data-legal]').forEach(button=>button.addEventListener('click',()=>document.querySelector('#legal-'+button.dataset.legal).showModal()));
 const inlineForm=document.querySelector('.inline-inquiry');
 if(inlineForm){
  const note=inlineForm.querySelector('.inline-result'),initialNote=note.textContent;
  inlineForm.addEventListener('input',()=>{note.textContent=initialNote;});
  inlineForm.addEventListener('submit',event=>{event.preventDefault();if(!inlineForm.reportValidity())return;note.textContent='Спасибо! Форма заполнена верно. Это прототип — заявка не отправлена.';});
 }
 const carousel=document.querySelector('.hero-photo-panel');if(!carousel)return;
 const image=carousel.querySelector('.belexpo-photo'),project=carousel.querySelector('.photo-project'),status=carousel.querySelector('.slide-status');
 const slides=[{src:'design/assets/belexpo-editorial.webp',title:'BELEXPO',description:'Благоустройство территории',href:'design/obekty/belexpo/index.html',alt:'AI-визуализация BELEXPO по фотографии объекта'},{src:'design/assets/ratomka-editorial.webp',title:'Ратомка',description:'Инженерные сети и благоустройство',href:'design/obekty/ratomka/index.html',alt:'AI-визуализация двора жилого комплекса в Ратомке по фотографии объекта'},{src:'design/assets/minsk-mir-editorial.webp',title:'Минск-Мир',description:'Генплан, благоустройство и инженерные сети',href:'design/obekty/minsk-mir/index.html',alt:'AI-визуализация жилого комплекса Минск-Мир'}];
 let index=0,timer,changing=false,hovered=false;
 const layer=document.createElement('img');layer.className='belexpo-photo slide-layer';layer.alt='';layer.setAttribute('aria-hidden','true');carousel.insertBefore(layer,image.nextSibling);
 function schedule(){clearTimeout(timer);if(!reduced.matches&&!document.hidden&&!hovered&&!carousel.contains(document.activeElement))timer=setTimeout(()=>show(index+1),6500);}
 function show(next){if(changing)return;changing=true;clearTimeout(timer);const nextIndex=(next+slides.length)%slides.length;const slide=slides[nextIndex];const update=()=>{carousel.classList.add('slide-changing');setTimeout(()=>{index=nextIndex;image.src=slide.src;image.alt=slide.alt;project.querySelector('strong').textContent=slide.title;project.querySelector('p').textContent=slide.description;project.href=slide.href;status.textContent=`${index+1} / ${slides.length}`;carousel.classList.remove('slide-changing');changing=false;schedule();},reduced.matches?0:500);};layer.onload=()=>{layer.onload=null;update();};layer.onerror=()=>{changing=false;schedule();};layer.src=slide.src;if(layer.complete&&layer.naturalWidth){layer.onload=null;update();}}
 carousel.querySelector('[data-slide="next"]').addEventListener('click',()=>show(index+1));
 carousel.querySelector('[data-slide="previous"]').addEventListener('click',()=>show(index-1));
 carousel.addEventListener('focusin',()=>clearTimeout(timer));
 carousel.addEventListener('focusout',()=>requestAnimationFrame(schedule));
 carousel.addEventListener('mouseenter',()=>{hovered=true;clearTimeout(timer);});
 carousel.addEventListener('mouseleave',()=>{hovered=false;schedule();});
 document.addEventListener('visibilitychange',schedule);reduced.addEventListener('change',schedule);schedule();
})();
