{
 const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
 const esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
 const tl=x=>x.toLocaleString('tr-TR',{minimumFractionDigits:2,maximumFractionDigits:2})+' TL',tr=s=>s.split('-').reverse().join('.');
 const say=s=>{s=s.trim().replace(/\s|TL|₺/gi,'');if(!/^\d[\d.,]*$/.test(s))return NaN;if(s.includes(','))s=s.replace(/\./g,'').replace(',','.');else if(/^\d{1,3}(\.\d{3})+$/.test(s))s=s.replace(/\./g,'');return Number(s)};
 const satir=L=>'<dl>'+L.map(([a,b])=>`<div><dt>${a}</dt><dd>${typeof b==='number'?tl(b):b}</dd></div>`).join('')+'</dl>';
 const etiket=d=>d==='tahmini'?'<span class="etiket">Tahmini</span>':d==='bekleniyor'?'<span class="etiket">Bekleniyor</span>':'';
 const kay=k=>`<a href="${V.kaynaklar[k].url}">${esc(V.kaynaklar[k].ad)}</a>`,src=(d,...k)=>`<p class="src">Geçerlilik: ${d}. Kaynak: ${[...new Set(k)].map(kay).join('; ')}.</p>`;
 const yilDonem=y=>`01.01.${y}–31.12.${y}`,uyari=m=>`<p class="uyari">${m}</p>`;
 const bugun=(d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`)(new Date());
 const AY='Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split(' ');
 const hata=(alan,mesaj)=>({alan,mesaj}),kare=(c,m)=>`<span style="color:${c}" aria-hidden="true">■</span> ${m}`;
 const tutar=(f,a,min=.01,max=1e11)=>{const x=say(f[a].value);if(Number.isNaN(x))return hata(a,'Tutarı rakamla girin. Örnek: 50.000 veya 50.000,75');if(x<min)return hata(a,min>1?`En az ${tl(min)} girin.`:'Sıfırdan büyük bir tutar girin.');if(x>max)return hata(a,`En fazla ${tl(max)} girilebilir.`);return x};
 const hesapla={
  ucret(f){
   const y=+f.yil.value,o=+f.isv.value,net=f.yon.value==='net',p=P[y],d=V.yil[y],t=tutar(f,'tutar',net?d.asgariNet.deger:p.asgari,5e7);if(t.alan)return t;
   const r=net?yilNetten(t,y,o):yilBrutten(t,y,o),a=r[0],top=k=>kr(r.reduce((s,x)=>s+x[k],0)),kes=kr(a.sgk+a.iss),v=kr(a.gv+a.dv),i=kr(a.isv+a.isvIss),w=x=>`flex:${Math.max(x,0)}`;
   const tablo=$('[data-tablo]',f.closest('.hesap')),B=['Brüt','SGK + işsizlik','Gelir vergisi','Damga vergisi','Net','İşveren maliyeti'],h=L=>L.map((z,n)=>`<td data-l="${B[n]}">${tl(z)}</td>`).join('');
   if(tablo)tablo.innerHTML=`<h2>${y} aylık döküm ${p.tahmini?etiket('tahmini'):''}</h2><table class="tbl satir"><thead><tr><th scope="col">Ay</th>${B.map(b=>`<th scope="col">${b}</th>`).join('')}</tr></thead><tbody>`+r.map((x,n)=>`<tr><th scope="row">${AY[n]}</th>${h([x.brut,x.sgk+x.iss,x.gv,x.dv,x.net,x.maliyet])}</tr>`).join('')+`</tbody><tfoot><tr><th scope="row">Yıllık</th>${h([top('brut'),top('sgk')+top('iss'),top('gv'),top('dv'),top('net'),top('maliyet')])}</tr></tfoot></table>`;
   return`<p>Ocak ${y} ${net?'brüt':'net'} ücret ${p.tahmini?etiket('tahmini'):''}</p><p class="main">${tl(net?a.brut:a.net)}</p><div class="bar" aria-hidden="true"><i style="background:#d9b980;${w(a.net)}"></i><i style="background:#8fa3bf;${w(kes)}"></i><i style="background:#c9735a;${w(v)}"></i><i style="background:#4d6486;${w(i)}"></i></div>`+
    satir([[kare('#d9b980','Net ücret'),a.net],[kare('#8fa3bf','İşçi SGK ve işsizlik primi'),kes],[kare('#c9735a','Gelir ve damga vergisi'),v],[kare('#4d6486','İşveren primleri'),i],['İşverene toplam maliyet',a.maliyet],['Aralık ayı net ücret',r[11].net],['Yıllık net toplam',top('net')]])+
    (p.tahmini?uyari(`<b>Tahmini:</b> ${y} gelir vergisi dilimleri ${tr(V.guncelleme)} itibarıyla resmî olarak yayımlanmadı; yeniden değerleme oranıyla hesaplanan dilimler kullanıldı.`):'')+src(yilDonem(y),d.asgariBrut.kaynak,d.sgkTavan.kaynak,d.tarife.kaynak);
  },
  kdv(f){const t=tutar(f,'tutar');if(t.alan)return t;const r=kdv(t,+f.oran.value,f.dahil.value==='1',+f.pay.value/10);
   return`<p>${+f.pay.value?'Tahsil edilecek tutar':'KDV dahil tutar'}</p><p class="main">${tl(r.tahsil)}</p>`+satir([['Matrah',r.matrah],['Hesaplanan KDV',r.kdv],['Tevkif edilen KDV (alıcı öder)',r.tevkifat],['Satıcının beyan edeceği KDV',r.beyan],['KDV dahil toplam',r.toplam]])+`<p class="src">Oranlar seçiminize göredir; ${tr(V.guncelleme)} tarihinde kontrol edildi. Dayanak: 3065 sayılı KDV Kanunu ve KDV Genel Uygulama Tebliği.</p>`},
  tazminat(f){
   const g=f.giris.value,c=f.cikis.value,ilk=V.kidemTavani.at(-1).bas;
   if(!g)return hata('giris','İşe giriş tarihini seçin.');if(!c)return hata('cikis','Son çalışma gününü seçin.');if(g>c)return hata('cikis','Son çalışma günü, işe giriş tarihinden önce olamaz.');if(c<ilk)return hata('cikis',`${tr(ilk)} ve sonrası için hesaplanır.`);
   const b=tutar(f,'brut',1,5e7);if(b.alan)return b;
   const r=tazminat({giris:g,cikis:c,giydirilmis:b,neden:f.neden.value,gvOran:+f.gv.value}),k=r.donem;
   return`<p>Kıdem ve ihbar tazminatı, net toplam ${r.tavanEski&&r.kidemHak?etiket('tahmini'):''}</p><p class="main">${tl(kr(r.kidemNet+r.ihbarNet))}</p>`+satir([['Çalışma süresi',`${r.s.yil} yıl ${r.s.ay} ay ${r.s.gun} gün`],['Uygulanan kıdem tavanı',r.tavan],['Brüt kıdem tazminatı',r.kidem],['Net kıdem tazminatı',r.kidemNet],['İhbar süresi',r.ihbarHak?r.hafta+' hafta':'Yok'],['Brüt ihbar tazminatı',r.ihbar],['Net ihbar tazminatı',r.ihbarNet]])+
    (!r.kidemHak?uyari(f.neden.value==='istifa'?'İstifada kural olarak kıdem tazminatı doğmaz.':'Kıdem tazminatı için en az bir yıl çalışma gerekir.'):'')+(r.tavanaTakildi&&r.kidemHak?uyari('Ücret kıdem tavanını aştığı için kıdem tazminatı tavan üzerinden hesaplandı.'):'')+(r.tavanEski&&r.kidemHak?uyari('<b>Tahmini:</b> Çıkış tarihindeki kıdem tavanı bekleniyor; son açıklanan tavan kullanıldı.'):'')+src(`kıdem tavanı ${tr(k.bas)}–${tr(k.bit)}`,k.kaynak,'is')},
  sirket(f){f.querySelector('output').textContent='%'+f.dag.value;const k=tutar(f,'kar');if(k.alan)return k;const r=sirket(k,+f.dag.value/100),y=V.temettuSinir.yil,yz=x=>'%'+(x/k*100).toFixed(1).replace('.',',');
   return`<div class="cmp"><div><p>Şahıs işletmesi, toplam vergi</p><p class="main">${tl(r.sahis)}</p>${satir([['Gelir vergisi',r.sahis],['Vergi sonrası kalan',r.sahisNet],['Vergi / kâr',yz(r.sahis)]])}</div><div><p>Limited / anonim, toplam vergi</p><p class="main">${tl(r.sirketVergi)}</p>${satir([['Kurumlar vergisi',r.kv],['Kâr payı stopajı',r.st],['Ortağın beyan farkı',r.beyan?r.ek:'Beyan yok'],['Ortağın eline geçen',r.ortakNet],['Şirkette kalan',r.kalan],['Vergi / kâr',yz(r.sirketVergi)]])}</div></div>${r.ek<0?uyari('Eksi beyan farkı, mahsup sonrası iade doğabileceğini gösterir.'):''}`+src(yilDonem(y),V.yil[y].tarife.kaynak,V.yil[y].kurumlar.kaynak,V.temettuSinir.kaynak)}
 };
 const isaretle=(el,m)=>{const id=el.id+'-hata';let p=$('#'+id);if(m){if(!p){p=document.createElement('p');p.id=id;p.className='hata';el.after(p)}p.textContent=m;el.setAttribute('aria-invalid','true');el.setAttribute('aria-describedby',id)}else{p?.remove();el.removeAttribute('aria-invalid');el.removeAttribute('aria-describedby')}};
 const etiketi=el=>$(`label[for="${el.id}"]`).firstChild.textContent.replace(/:\s*$/,'').trim(),degeri=el=>el.type==='date'?(el.value?tr(el.value):'–'):el.type==='range'?'%'+el.value:el.tagName==='SELECT'?el.selectedOptions[0].text:el.value;
 for(const f of $$('form[data-hesap]')){
  const o=$('.out',f.parentNode),kutu=f.closest('.hesap'),yaz=$('.yaz',kutu);if(f.cikis&&!f.cikis.value)f.cikis.value=bugun;
  const c=()=>{const r=hesapla[f.dataset.hesap](f),E=[...f.elements].filter(x=>x.id),kotu=typeof r!=='string';for(const x of E)isaretle(x,kotu&&x.name===r.alan?r.mesaj:'');
   o.innerHTML=kotu?'<div class="bos-durum"><b>Sonuç hesaplanamadı</b><p>İşaretli alanı düzeltince sonuç burada görünür.</p></div>':'<div class="girdi">'+satir(E.map(x=>[esc(etiketi(x)),esc(degeri(x))]))+'</div>'+r;
   if(yaz)yaz.hidden=kotu;const t=$('[data-tablo]',kutu);if(t)t.hidden=kotu};
  let z;f.addEventListener('input',e=>{clearTimeout(z);e.target.inputMode==='decimal'?z=setTimeout(c,250):c()});f.addEventListener('submit',e=>{e.preventDefault();clearTimeout(z);c();$('[aria-invalid]',f)?.focus()});c()}
 $$('[data-yazdir]').forEach(b=>b.onclick=()=>print());
 const tabs=$$('[role=tab]');
 if(tabs.length){const ac=(t,odak)=>{for(const x of tabs){const s=x===t;x.setAttribute('aria-selected',s);x.tabIndex=s?0:-1;$('#'+x.getAttribute('aria-controls')).hidden=!s}if(odak)t.focus()};
  tabs.forEach((t,i)=>{t.onclick=()=>{ac(t);history.replaceState(null,'','#'+t.dataset.ad)};t.onkeydown=e=>{const n=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(n)ac(tabs[(i+n+tabs.length)%tabs.length],true)}});
  ac(tabs.find(t=>'#'+t.dataset.ad===location.hash)||tabs[0])}
 const cal=$('.cal');
 if(cal){for(const l of $$('li',cal))l.classList.toggle('old',l.dataset.d<bugun);
  $$('.chips [data-t]').forEach(b=>b.onclick=()=>{$$('.chips [data-t]').forEach(x=>x.setAttribute('aria-pressed',x===b));for(const l of $$('li',cal))l.hidden=!!b.dataset.t&&l.dataset.t!==b.dataset.t;for(const s of $$('section',cal))s.hidden=!$('li:not([hidden])',s)})}
 const nx=$('.next');
 if(nx){let n=0;for(const l of $$('li',nx)){l.hidden=l.dataset.d<bugun||n>=6;if(l.hidden)continue;n++;const k=Math.round((gun(l.dataset.d)-gun(bugun))/864e5);$('em',l).textContent=k?k===1?'Yarın':k+' gün kaldı':'Bugün'}if(!n){nx.hidden=true;$('#takvim-bitti').hidden=false}}
 const m=$('.msg');
 if(m){
  const ok=$('#gonderildi'),no=$('#gonderilemedi'),b=$('button[type=submit]',m),M={ad:'Adınızı ve soyadınızı yazın.',eposta:'Geçerli bir e-posta adresi yazın. Örnek: ad@firma.com',konu:'Konuyu yazın.',mesaj:'Mesajınızı yazın.',kvkk:'Göndermek için bilgilendirmeyi okuduğunuzu işaretleyin.'};
  const posta=()=>'mailto:info@tanjutas.com.tr?subject='+encodeURIComponent(m.konu.value)+'&body='+encodeURIComponent(m.mesaj.value+'\n\n'+m.ad.value),sunucusuz=location.hostname.endsWith('.github.io');
  if(sunucusuz)b.textContent='E-posta uygulamasında aç'; // GitHub Pages PHP çalıştırmaz
  m.noValidate=true;const dene=x=>{const kotu=!x.validity.valid||(x.type!=='checkbox'&&!x.value.trim());isaretle(x,kotu?M[x.name]:'');return!kotu},A=[...m.elements].filter(x=>M[x.name]);
  A.forEach(x=>x.addEventListener('input',()=>x.hasAttribute('aria-invalid')&&dene(x)));
  const goster=x=>{m.hidden=x!==m;ok.hidden=x!==ok;no.hidden=x!==no;(x===m?m.ad:$('h2',x)).focus()};
  m.addEventListener('submit',async e=>{e.preventDefault();const kotu=A.filter(x=>!dene(x));if(kotu.length)return kotu[0].focus();
   if(sunucusuz){location.href=posta();return}
   b.disabled=true;b.textContent='Gönderiliyor…';let iyi=false;
   try{const r=await fetch(m.action,{method:'POST',body:new FormData(m),signal:AbortSignal.timeout(15000)});iyi=r.ok&&(await r.json()).ok===true}catch{}
   b.disabled=false;b.textContent='Gönder';
   if(iyi){m.reset();goster(ok)}else{$('#eposta-ac').href=posta();goster(no)}});
  $$('[data-form]').forEach(x=>x.onclick=()=>goster(m));
 }
}
