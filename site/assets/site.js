{
 // Döviz kuru: sunucudaki mevcut doviz.php varsa güncel değerleri ondan alır
 const fx=document.querySelector('.fx[data-src]');
 if(fx&&location.protocol.startsWith('http'))fetch(fx.dataset.src).then(r=>r.ok?r.text():'').then(t=>{
  const n=(new DOMParser().parseFromString(t,'text/html').body.textContent.match(/\d+[.,]\d{4}/g)||[]);
  if(n.length!==6)return;
  fx.querySelectorAll('td').forEach((c,i)=>c.textContent=n[i].replace('.',',')+' TL');
  document.querySelector('#fxnote').textContent='Güncel değerler. Kaynak: TCMB.';
 }).catch(()=>{});
 const low=s=>s.toLocaleLowerCase('tr');
 const q=document.querySelector('#ara');
 if(q){
  const items=[...document.querySelectorAll('[data-list] li')],none=document.querySelector('#yok');
  none.querySelector('button').onclick=()=>{q.value='';q.dispatchEvent(new Event('input'));q.focus()};
  q.addEventListener('input',()=>{
   const v=low(q.value.trim());let any=0;
   for(const i of items){const m=low(i.textContent).includes(v);i.hidden=!m;any+=m}
   for(const d of document.querySelectorAll('[data-list] details')){if(!d.querySelector('li'))continue;const m=!!d.querySelector('li:not([hidden])');d.hidden=!m;d.open=!!v&&m}
   none.hidden=!!any;none.querySelector('span').textContent=q.value.trim();
  });
 }
 document.addEventListener('click',e=>{for(const d of document.querySelectorAll('header details[open]'))if(!d.contains(e.target))d.open=false});
 document.addEventListener('keydown',e=>{if(e.key==='Escape')for(const d of document.querySelectorAll('header details[open]')){d.open=false;d.firstElementChild.focus()}});
}
