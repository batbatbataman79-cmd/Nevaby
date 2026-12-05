(()=>{
 const root=document.documentElement,loader=document.querySelector('#brand-preloader');
 if(!loader||!root.classList.contains('preloader-active')){loader?.remove();return;}
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 if(reduced.matches){loader.remove();root.classList.remove('preloader-active');return;}
 const locked=[...document.querySelectorAll('header,main,footer,.mobile-cta')].filter(node=>!node.inert);
 locked.forEach(node=>{node.inert=true;node.setAttribute('data-preloader-inert','');});
 let finished=false;
 function release(){
  loader.remove();root.classList.remove('preloader-active');
  locked.filter(node=>node.hasAttribute('data-preloader-inert')).forEach(node=>{node.inert=false;node.removeAttribute('data-preloader-inert');});
  document.removeEventListener('keydown',onKey,true);reduced.removeEventListener('change',onReduced);removeEventListener('nevaby-preloader-timeout',onTimeout);
 }
 function finish(immediate=false){
  if(finished)return;finished=true;
  try{sessionStorage.setItem('nevaby-preloader-v2','seen');}catch{}
  if(immediate||reduced.matches){release();return;}
  loader.classList.add('pl-leaving');setTimeout(release,340);
 }
 function onKey(event){if(event.key==='Tab')event.preventDefault();if(event.key==='Escape')finish(true);}
 function onReduced(){if(reduced.matches)finish(true);}
 function onTimeout(){finished=true;release();}
 document.addEventListener('keydown',onKey,true);reduced.addEventListener('change',onReduced);
 addEventListener('nevaby-preloader-timeout',onTimeout);
 const finalAnimation=loader.querySelector('.pl-line-bottom').getAnimations()[0];
 if(finalAnimation)finalAnimation.finished.then(()=>setTimeout(()=>finish(),800)).catch(()=>finish(true));
 else setTimeout(()=>finish(),2200);
})();
