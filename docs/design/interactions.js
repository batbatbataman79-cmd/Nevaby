(()=>{
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 const header=document.querySelector('.header');
 let last=scrollY,travel=0,direction=0,frame=false;
 addEventListener('scroll',()=>{if(frame)return;frame=true;requestAnimationFrame(()=>{const y=Math.max(0,scrollY),delta=y-last;const next=Math.sign(delta);if(next!==direction){travel=0;direction=next;}travel+=Math.abs(delta);if(y<60||header.contains(document.activeElement)||document.querySelector('#navigation.open')||header.querySelector('details[open]'))header.classList.remove('header-hidden');else if(travel>14)header.classList.toggle('header-hidden',delta>0);last=y;frame=false;});},{passive:true});
 header.addEventListener('focusin',()=>header.classList.remove('header-hidden'));
 const panel=document.querySelector('.statement>.wrap');
 if(panel&&!reduced.matches){panel.classList.add('statement-ready');new IntersectionObserver(entries=>{for(const entry of entries){panel.classList.toggle('statement-visible',entry.isIntersecting);const threshold=Math.min(.99,innerHeight*.85/entry.boundingClientRect.height);panel.classList.toggle('statement-lit',entry.intersectionRatio>=threshold);}},{threshold:Array.from({length:21},(_,i)=>i/20)}).observe(panel);}
 const carousel=document.querySelector('.hero-photo-panel');if(!carousel)return;
 const image=carousel.querySelector('.belexpo-photo'),project=carousel.querySelector('.photo-project'),status=carousel.querySelector('.slide-status');
 const slides=[{src:'design/assets/belexpo-editorial.png',title:'BELEXPO',description:'Благоустройство территории',href:'design/obekty/belexpo/index.html',alt:'AI-визуализация BELEXPO по фотографии объекта'},{src:'design/assets/ratomka-editorial.png',title:'Ратомка',description:'Инженерные сети и благоустройство',href:'design/obekty/ratomka/index.html',alt:'AI-визуализация двора жилого комплекса в Ратомке по фотографии объекта'},{src:'design/assets/minsk-mir-editorial.png',title:'Минск-Мир',description:'Генплан, благоустройство и инженерные сети',href:'design/obekty/minsk-mir/index.html',alt:'AI-визуализация жилого комплекса Минск-Мир'}];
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
