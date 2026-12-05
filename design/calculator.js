const CostModel=(()=>{
 const works={
  concrete:{name:'Монолитные работы',unit:'м³',label:'Объём бетона',hint:'Например, плита 100 м² толщиной 0,2 м — это 20 м³ бетона',scope:'Монтаж арматуры и бетонирование лент или перекрытий по готовому проекту',exclude:'Не включены бетон, арматура, опалубка, бетононасос, земляные работы и проектирование',rate:[160,260],max:10000},
  masonry:{name:'Кладка блоков',unit:'м³',label:'Объём кладки',hint:'Длина стен × высота × толщина, за вычетом дверных и оконных проёмов',scope:'Кладка прямых стен из газосиликатных или керамзитобетонных блоков',exclude:'Не включены блоки, клей, перемычки, армопояса, леса, доставка и проектирование',rate:[60,100],max:10000},
  paving:{name:'Тротуарная плитка',unit:'м²',label:'Площадь мощения',hint:'Укажите общую площадь дорожек или площадки. Например, 10 × 12 м — это 120 м²',scope:'Разметка, укладка и подрезка обычной плитки на подготовленном основании',exclude:'Не включены плитка, подготовка основания, бордюры, демонтаж, доставка и вывоз грунта',rate:[22,40],max:100000},
  pipes:{name:'Наружные трубы',unit:'пог. м',label:'Длина трассы',hint:'Суммарная длина трубопровода в метрах. Например, от границы участка до здания — 30 м',scope:'Укладка типовых труб водоснабжения или канализации в готовой траншее',exclude:'Не включены трубы, колодцы, земляные работы, спецтехника, врезка и согласования',rate:[26,60],max:100000}
 };
 const locations={minsk:{label:'Минск и до 30 км',factor:1},region:{label:'Минская область, дальше 30 км',factor:1.08},belarus:{label:'Другой регион Беларуси',factor:1.15}};
 const access={normal:{label:'Обычные условия',factor:1},limited:{label:'Ограниченный доступ',factor:1.15},tight:{label:'Стеснённый участок',factor:1.3}};
 const timing={planned:{label:'Сроки согласуем',factor:1},urgent:{label:'В ближайшие две недели',factor:1.15}};
 function quantity(value){const s=String(value).trim();return /^\d+(?:[.,]\d{1,2})?$/.test(s)?Number(s.replace(',','.')):NaN;}
 function estimate({work,volume,location,access:condition,timing:deadline}){
  const item=Object.hasOwn(works,work)?works[work]:null;
  if(!item||!Object.hasOwn(locations,location)||!Object.hasOwn(access,condition)||!Object.hasOwn(timing,deadline))throw new Error('Проверьте выбранные условия');
  const amount=quantity(volume);if(!Number.isFinite(amount)||amount<=0||amount>item.max)throw new Error('Проверьте объём работ');
  const factor=locations[location].factor*access[condition].factor*timing[deadline].factor;
  return {low:Math.floor(amount*item.rate[0]*factor/10)*10,high:Math.max(10,Math.ceil(amount*item.rate[1]*factor/10)*10),amount,factor,item};
 }
 return {works,locations,access,timing,quantity,estimate};
})();
if(typeof module!=='undefined'&&module.exports)module.exports=CostModel;
if(typeof document!=='undefined')(()=>{
 const trigger=document.querySelector('.cost-trigger'),dialog=document.querySelector('#work-calculator');if(!trigger||!dialog)return;
 const form=dialog.querySelector('form'),title=dialog.querySelector('h2'),panels=[...dialog.querySelectorAll('[data-cost-step]')];
 const next=dialog.querySelector('.cost-next'),back=dialog.querySelector('.cost-back'),actions=dialog.querySelector('.cost-actions'),result=dialog.querySelector('.cost-result');
 const counter=dialog.querySelector('.cost-step-count'),volume=form.elements.volume;
 const format=new Intl.NumberFormat('ru-BY',{maximumFractionDigits:2});
 let step=0,selection='',lastResult=null;
 function answers(){return Object.fromEntries(new FormData(form));}
 function show(index,focus=true){
  step=index;panels.forEach((p,i)=>{p.hidden=i!==index;});result.hidden=index!==3;actions.hidden=index===3;back.hidden=index===0;
  counter.textContent=index===3?'Расчёт готов':`Шаг ${index+1} из 3`;
  title.textContent=['Какие работы нужны','Какой объём планируете','Условия вашего объекта','Ваш ориентир по стоимости'][index];
  dialog.querySelectorAll('.cost-progress i').forEach((bar,i)=>bar.classList.toggle('is-current',i<=index));
  next.innerHTML=index===2?'Рассчитать <span aria-hidden="true">↗</span>':'Далее <span aria-hidden="true">→</span>';
  dialog.querySelector('.cost-footnote').hidden=index===3;
  dialog.scrollTop=0;if(focus)title.focus({preventScroll:true});
 }
 function updateWork(){
  const work=form.elements.work.value;if(!work)return;
  if(selection!==work){volume.value='';volume.setCustomValidity('');selection=work;}
  const item=CostModel.works[work];
  dialog.querySelector('.cost-volume-label').textContent=`${item.label}, ${item.unit}`;
  dialog.querySelector('.cost-unit').textContent=item.unit;
  dialog.querySelector('#cost-volume-hint').textContent=item.hint+`. От 0,01 до ${format.format(item.max)} ${item.unit}`;
  dialog.querySelector('.cost-scope').textContent=item.scope;
 }
 function renderResult(){
  const data=answers(),estimate=CostModel.estimate(data);lastResult={data,estimate};
  dialog.querySelector('.cost-total').textContent=`${format.format(estimate.low)} – ${format.format(estimate.high)} BYN`;
  const rows=[['Вид работ',estimate.item.name],['Объём',`${format.format(estimate.amount)} ${estimate.item.unit}`],['Расположение',CostModel.locations[data.location].label],['Условия',CostModel.access[data.access].label],['Начало работ',CostModel.timing[data.timing].label]];
  const breakdown=dialog.querySelector('.cost-breakdown');breakdown.replaceChildren();
  for(const [label,value] of rows){const row=document.createElement('div'),dt=document.createElement('dt'),dd=document.createElement('dd');dt.textContent=label;dd.textContent=value;row.append(dt,dd);breakdown.append(row);}
  dialog.querySelector('.cost-exclusions').textContent=estimate.item.exclude;
  dialog.querySelector('.cost-formula').textContent=`Базовый ориентир: ${estimate.item.rate.join('–')} BYN / ${estimate.item.unit} × ${format.format(estimate.amount)} ${estimate.item.unit}. Коэффициенты: расположение ×${CostModel.locations[data.location].factor}, условия ×${CostModel.access[data.access].factor}, сроки ×${CostModel.timing[data.timing].factor}. Диапазон округлён наружу до 10 BYN. Коэффициенты условные, для предварительной оценки.`;
  show(3);
 }
 trigger.hidden=false;
 trigger.addEventListener('click',()=>{dialog.showModal();document.documentElement.classList.add('cost-open');show(step);});
 dialog.querySelector('.cost-close').addEventListener('click',()=>dialog.close());
 dialog.addEventListener('close',()=>{document.documentElement.classList.remove('cost-open');trigger.focus({preventScroll:true});});
 dialog.addEventListener('keydown',e=>{
  if(e.key!=='Tab')return;
  const controls=[...dialog.querySelectorAll('button,input,select,textarea,a[href],summary')].filter(n=>!n.disabled&&n.getClientRects().length);
  const first=controls[0],last=controls.at(-1),active=document.activeElement;
  if(e.shiftKey&&(active===first||active===title)){e.preventDefault();last.focus();}
  else if(!e.shiftKey&&active===last){e.preventDefault();first.focus();}
 });
 form.addEventListener('change',e=>{if(e.target.name==='work')updateWork();});
 volume.addEventListener('input',()=>volume.setCustomValidity(''));
 form.addEventListener('submit',e=>{
  e.preventDefault();
  if(step===1){const amount=CostModel.quantity(volume.value),item=CostModel.works[selection];volume.setCustomValidity(!Number.isFinite(amount)||amount<=0||amount>item.max?`Укажите число больше нуля, не более ${format.format(item.max)}. Допустимы две цифры после запятой.`:'');}
  const fields=[...panels[step].querySelectorAll('input,select')];const invalid=fields.find(input=>!input.checkValidity());if(invalid){invalid.reportValidity();return;}
  if(step===2)renderResult();else{updateWork();show(step+1);}
 });
 back.addEventListener('click',()=>show(step-1));
 dialog.querySelector('.cost-restart').addEventListener('click',()=>{form.reset();selection='';lastResult=null;volume.setCustomValidity('');show(0);});
 dialog.querySelector('.cost-discuss').addEventListener('click',()=>{
  if(!lastResult)return;
  const {estimate}=lastResult;
  const summary=`Предварительный расчёт: ${estimate.item.name}, ${format.format(estimate.amount)} ${estimate.item.unit}; ${format.format(estimate.low)}–${format.format(estimate.high)} BYN без материалов и НДС. ${CostModel.locations[lastResult.data.location].label}; ${CostModel.access[lastResult.data.access].label}; ${CostModel.timing[lastResult.data.timing].label}. Прошу уточнить состав и стоимость работ.`;
  dialog.close();document.querySelector('[data-inquiry]')?.click();
  const message=document.querySelector('#inquiry-form [name="message"]');if(message)message.value=summary;
 });
})();
