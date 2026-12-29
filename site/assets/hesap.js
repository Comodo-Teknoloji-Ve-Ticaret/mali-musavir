// Hesaplama kuralları. Tutar ve oranlar veri.js dosyasından gelir (kaynak/tutarlar.json).
const V=typeof module!=='undefined'?require('./veri.js'):VERI,O=V.oran,DV=O.damga;
const dilim=L=>L&&L.map(([u,o])=>[u??Infinity,o]);
const P=Object.fromEntries(Object.entries(V.yil).map(([y,d])=>[y,{asgari:d.asgariBrut.deger,tavan:d.sgkTavan.deger,kv:d.kurumlar.oran,tahmini:d.tarife.durum!=='resmi',ucret:dilim(d.tarife.ucret),diger:dilim(d.tarife.diger)}]));
const NET=1-O.sgkIsci-O.issizlikIsci;
const kr=x=>Math.round((x+Number.EPSILON)*100)/100;
function vergi(m,t){let v=0,a=0;for(const[u,o]of t){if(m<=a)break;v+=(Math.min(m,u)-a)*o;a=u}return v}
function ay(brut,yil,oncekiMatrah,i,isvOran){
 const p=P[yil],spek=Math.min(brut,p.tavan),sgk=kr(spek*O.sgkIsci),iss=kr(spek*O.issizlikIsci),matrah=brut-sgk-iss;
 const am=p.asgari*NET,ist=vergi(am*(i+1),p.ucret)-vergi(am*i,p.ucret);
 const gv=kr(Math.max(0,vergi(oncekiMatrah+matrah,p.ucret)-vergi(oncekiMatrah,p.ucret)-ist)),dv=kr(Math.max(0,brut-p.asgari)*DV);
 const isv=kr(spek*isvOran),isvIss=kr(spek*O.issizlikIsveren);
 return{brut,sgk,iss,matrah,gv,dv,net:kr(brut-sgk-iss-gv-dv),isv,isvIss,maliyet:kr(brut+isv+isvIss)}
}
function yilBrutten(brut,yil,isvOran=.2175){const r=[];let m=0;for(let i=0;i<12;i++){const a=ay(brut,yil,m,i,isvOran);m+=a.matrah;r.push(a)}return r}
function yilNetten(net,yil,isvOran=.2175){const r=[];let m=0;for(let i=0;i<12;i++){let lo=net,hi=net*2.2+1000;for(let k=0;k<60;k++){const c=(lo+hi)/2;ay(c,yil,m,i,isvOran).net<net?lo=c:hi=c}const a=ay(kr(hi),yil,m,i,isvOran);m+=a.matrah;r.push(a)}return r}
function kdv(tutar,oran,dahil,pay){const matrah=dahil?tutar/(1+oran):tutar,k=matrah*oran,tev=k*pay;return{matrah:kr(matrah),kdv:kr(k),tevkifat:kr(tev),beyan:kr(k-tev),toplam:kr(matrah+k),tahsil:kr(matrah+k-tev)}}
const gun=s=>{const[y,m,d]=s.split('-').map(Number);return new Date(Date.UTC(y,m-1,d))};
function sure(b,s){ // son çalışılan gün dahil
 const a=gun(b),z=gun(s);z.setUTCDate(z.getUTCDate()+1);
 let ay=(z.getUTCFullYear()-a.getUTCFullYear())*12+z.getUTCMonth()-a.getUTCMonth();
 const ekle=n=>{const g=a.getUTCDate(),t=new Date(Date.UTC(a.getUTCFullYear(),a.getUTCMonth()+n,1)),son=new Date(Date.UTC(t.getUTCFullYear(),t.getUTCMonth()+1,0)).getUTCDate();t.setUTCDate(Math.min(g,son));return t};
 if(ekle(ay)>z)ay--;return{yil:Math.floor(ay/12),ay:ay%12,gun:Math.round((z-ekle(ay))/864e5),toplamAy:ay}
}
function tazminat({giris,cikis,brut,giydirilmis,neden,gvOran}){
 const s=sure(giris,cikis),tavanK=V.kidemTavani.find(k=>k.deger&&cikis>=k.bas);if(!tavanK||s.toplamAy<0)return null;
 const t=s.toplamAy,hafta=t<6?2:t<18?4:t<36||(t===36&&!s.gun)?6:8,kidemHak=neden!=='istifa'&&t>=12,ihbarHak=neden==='isveren';
 const esas=Math.min(giydirilmis,tavanK.deger),kidem=kidemHak?kr(esas*(s.yil+s.ay/12+s.gun/365)):0,kdv=kr(kidem*DV);
 const ihbar=ihbarHak?kr(giydirilmis/30*7*hafta):0,ig=kr(ihbar*gvOran),idv=kr(ihbar*DV);
 return{s,tavan:tavanK.deger,donem:tavanK,tavanEski:cikis>tavanK.bit,tavanaTakildi:giydirilmis>tavanK.deger,esas,kidemHak,ihbarHak,hafta,kidem,kidemDv:kdv,kidemNet:kr(kidem-kdv),ihbar,ihbarGv:ig,ihbarDv:idv,ihbarNet:kr(ihbar-ig-idv)}
}
function sirket(kar,dagitim){
 const p=P[V.temettuSinir.yil],sahis=kr(vergi(kar,p.diger)),kv=kr(kar*p.kv),dag=(kar-kv)*dagitim,st=kr(dag*O.stopaj),yarim=dag/2,beyan=yarim>V.temettuSinir.deger,ek=beyan?kr(vergi(yarim,p.diger)-st):0;
 return{sahis,sahisNet:kr(kar-sahis),kv,dag:kr(dag),st,beyan,ek,sirketVergi:kr(kv+st+ek),ortakNet:kr(dag-st-ek),kalan:kr((kar-kv)*(1-dagitim))}
}
if(typeof module!=='undefined')module.exports={P,NET,vergi,yilBrutten,yilNetten,kdv,sure,tazminat,sirket};
