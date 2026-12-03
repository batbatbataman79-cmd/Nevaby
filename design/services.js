/* Page context for the existing inquiry form; no second submission mechanism. */
document.querySelectorAll('[data-inquiry]').forEach(button=>button.addEventListener('click',()=>{
 const select=document.querySelector('#inquiry-form [name=service]');
 const option=[...select.options].find(option=>option.value.replace(/\u00a0/g,' ')==='Генеральный подряд');
 if(option)select.value=option.value;
}));
