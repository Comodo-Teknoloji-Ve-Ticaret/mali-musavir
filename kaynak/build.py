"""Siteyi üretir:  python3 kaynak/build.py   ->  site/
İçerik veriler.json içindedir; ortak menü, altbilgi ve sayfa düzenleri bu dosyadadır."""
import json,re,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent)); from takvim import uret,AY
from html import escape as e
K=pathlib.Path(__file__).parent; O=K.parent/'site'; D=json.loads((K/'veriler.json').read_text('utf-8')); V=json.loads((K/'tutarlar.json').read_text('utf-8')); V.pop('_not')
(O/'assets/veri.js').write_text('// Üretilen dosya: kaynak/tutarlar.json\nconst VERI='+json.dumps(V,ensure_ascii=False,separators=(',',':'))+";\nif(typeof module!=='undefined')module.exports=VERI;\n",'utf-8')
MB='https://www.muhasebeyazilari.com/bilgi2/'
TEL='<a class="tel{}" href="tel:+905553030698">0555 303 06 98</a>'
MAIL='<a href="mailto:info@tanjutas.com.tr">info@tanjutas.com.tr</a>'
ADR='Kuzeyyaka Mah. 2550 Sok. Akay Apt. No:\u00a043/9 Kepez/ANTALYA'
QUICK=[('Vergi Takvimi',MB+'vergitakvimi.php'),('Ticaret Sicil Gazetesi',MB+'ticaretsicilgazetesi.php'),('Resmi Gazete',MB+'resmigazete.php'),('T.C. Kimlik No',MB+'tcno.php'),('İnternet Vergi Dairesi',MB+'internetvergidairesi.php'),('Dilekçematik',MB+'dilekcematik.php'),('E-Beyanname',MB+'ebeyanname.php'),('E-Bildirge','https://ebildirge.sgk.gov.tr/WPEB/amp/loginldap')]
MAIN=[('Hakkımızda','hakkimizda'),('Hizmetlerimiz','hizmetlerimiz'),('Hesaplamalar','hesaplamalar'),('Vergi Takvimi','vergi-takvimi')]
INFO=[('Faydalı Linkler','linkler'),('Duyurular ve Yazılar','duyurular'),('Sık Sorulan Sorular','sorular'),('Mükellef Bilgi Panosu','mukellef'),('Pratik Bilgiler','pratikbilgiler'),('Güncel Mevzuat','guncelmevzuat'),('Basından Yazılar','guncelyazilar'),('Ekonomi Haberleri','ekonomihaberleri'),('Muhasebe Standartları','muhasebestandartlari'),('Tek Düzen Hesap Planı','tekduzenhesapplani'),('KOSGEB Mevzuatı','kosgebmevzuati'),('Dış Ticaret Mevzuatı','disticaretmevzuati'),('Danıştay Kararları','danistaykararlari'),('Yargıtay Kararları','yargitaykararlari'),('Mortgage','mortgage'),('Basel II','basel'),('Ücretsiz Programlar','programlar'),('İnsan Kaynakları','insankaynaklari'),('Ticaret Sicil Gazetesi',MB+'ticaretsicilgazetesi.php'),('Dilekçematik',MB+'dilekcematik.php'),('SMMM Odaları','https://turmob.org.tr/Odalar/SMMM'),('Antalya SMMM Odası','http://www.asmo.org.tr'),('TÜRMOB','http://www.turmob.org.tr')]
END=[('İletişim','iletisim')]
KUR=[('Devlet Teşkilatı Veri Tabanı','devletteskilativeritabani'),('Mevzuat Bilgi Sistemi','mevzuatbilgisistemi'),('Resmi Gazete','resmigazete'),('E-Arşiv','earsiv'),('E-Genelge','egenelge'),('E-Kütüphane','ekutuphane')]
NEWS=[(5,'Şirketlerle ilgili özel vergi avantajları','sirketlerle-ilgili-ozel-vergi-avantajlari'),(4,'Vergi borcundan dolayı ücretin en çok üçte biri haczedilebilir','vergi-borcundan-dolayi-ucret-haczi'),(3,"İmha olunan malların girdi KDV'si ve sorumluları",'imha-olunan-mallarin-girdi-kdvsi')]
T=lambda l:''.join(i[-1] for i in l).strip()
def href(u,r): return e(u) if re.match('https?:|mailto:',u) else f'{r}{u}/index.html'
def a(n,u,r='',x=''): return f'<a href="{href(u,r)}"{x}>{e(n)}</a>'
def lis(L,r='',cur=None): return ''.join('<li>'+a(n,u,r,' aria-current="page"' if u==cur else '')+'</li>' for n,u in L)
def rich(l): return ''.join(e(i[1]) if i[0]=='t' else f' <a href="{e(i[1])}">{e(i[2])}</a> ' for i in l).strip()
LOGO=(O/'assets/favicon.svg').read_text().replace('<svg ','<svg aria-hidden="true" ')

def shell(slug,title,desc,main,depth=1,path=None):
    r='../'*depth; url='https://www.tanjutas.com.tr/'+(path if path is not None else slug+'/' if slug else '')
    full='Tanju Taş, SMMM | Antalya' if not slug else f'{title} | Tanju Taş, SMMM'
    home=r+'index.html'; sub=(slug or '').split('/')[0]
    h=f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="tr_TR"><meta name="theme-color" content="#14243c">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{r}assets/site.css"></head><body>
<a class="skip" href="#icerik">İçeriğe geç</a>
<header><div class="w"><a class="brand" href="{home}">{LOGO}<span><b>Tanju Taş</b>Serbest Muhasebeci Mali Müşavir</span></a>
<nav class="ana" aria-label="Ana menü"><ul class="top">{lis(MAIN,r,sub)}<li class="drop"><details><summary>Mevzuat</summary><ul>{lis(INFO,r,sub)}</ul></details></li>{lis(END,r,sub)}</ul></nav>
{TEL.format(' btn hd')}
<details id="menu"><summary>Menü</summary><div><ul><li><a href="{home}">Ana Sayfa</a></li>{lis(MAIN+END+INFO,r,sub)}</ul></div></details></div></header>
<main id="icerik">{main}</main>
<footer><div class="w f"><div><h2>Tanju Taş, SMMM</h2><p style="margin-top:16px">{ADR}</p><p>Tel: {TEL.format('')}</p><p>E-posta: {MAIL}</p></div>
<ul>{lis(MAIN+END,r)}</ul><ul>{lis([(n,MB+u+'.php') for n,u in KUR])}</ul></div>
<div class="w"><p class="note">Bu sitedeki bilgi ve hesaplamalar genel bilgilendirme içindir; mali müşavirlik görüşü yerine geçmez. Site, Haksız Rekabet ve Reklam Yasağı Yönetmeliği gözetilerek hazırlanmıştır.</p></div><div class="w end"><span>Her hakkı saklıdır. www.tanjutas.com.tr</span><span>Haber ve mevzuat kaynağı: <a href="http://www.muhasebetr.com">MuhasebeTR.com</a></span></div></footer>
<nav class="alt" aria-label="Hızlı işlem"><a class="btn bos" href="tel:+905553030698">Ara</a><a class="btn" href="{r}hesaplamalar/index.html">Hesapla</a></nav>
<script src="{r}assets/veri.js" defer></script><script src="{r}assets/hesap.js" defer></script><script src="{r}assets/app.js" defer></script><script src="{r}assets/site.js" defer></script></body></html>'''
    f=O/((path or (slug+'/' if slug else ''))+('' if path and path.endswith('.html') else 'index.html')); f.parent.mkdir(parents=True,exist_ok=True); f.write_text(h,'utf-8')
def page(slug,title,body,intro='',desc=None,**k):
    d=k.get('depth',1); up=k.pop('up',None); r='../'*d
    crumb=f'<p class="crumb"><a href="{r}index.html">Ana Sayfa</a>'+(f' / {up}' if up else '')+'</p>'
    shell(slug,title,f'{title}. Tanju Taş, Serbest Muhasebeci Mali Müşavir, Antalya.',f'<div class="head"><div class="w">{crumb}<h1>{e(title)}</h1>'+(f'<p>{e(intro)}</p>' if intro else '')+f'</div></div><section class="band"><div class="w">{body}</div></section>',**k)
def feed(L): return '<ul class="rows">'+''.join(f'<li><span class="d">{d}</span><a href="{e(u)}">{e(t)}</a><p>{e(x)}</p></li>' for t,d,x,u in L)+'</ul>'
dots=lambda x:re.sub(r'\.{3,}|…$','…',x.strip())
yaz=[]
for l in D['guncelyazilar']:
    x=T(l); m=re.match(r'(.*?) \((\d\d\.\d\d\.\d{4})\) ?(.*?) ?ayrıntılar için tıklayın',x)
    if m: yaz.append((m[1],m[2],dots(m[3]),l[0][1]))
    else: print('yazı atlandı:',x[:80])
mev=[]
for l in D['guncelmevzuat']:
    x=T(l)
    if l[0][0]=='a': mev.append([l[0][2],'','',l[0][1]])
    elif re.fullmatch(r'\(\d\d\.\d\d\.\d{4}\)',x): mev[-1][1]=x[1:-1]
    else: mev[-1][2]=dots(x)
hiz=[re.sub(r'^\* ?','',T(l)) for l in D['hizmetlerimiz']]
links=lambda k:[(i[2],i[1]) for l in D[k] for i in l if i[0]=='a']
# --- Araçlar (tüm tutar ve tarihler tutarlar.json dosyasından)
TK=uret(V['takvim']); trd=lambda d:'.'.join(d.split('-')[::-1]); Y=V['yil']; R=V['oran']; GUN=trd(V['guncelleme'])
def say(x,n=2): return f'{x:,.{n}f}'.replace(',','_').replace('.',',').replace('_','.')
tl=lambda x:say(x)+' TL'; yuz=lambda x:'%'+f'{x*100:.2f}'.rstrip('0').rstrip('.').replace('.',',')
kay=lambda *k:'; '.join(f'<a href="{e(V["kaynaklar"][x]["url"])}">{e(V["kaynaklar"][x]["ad"])}</a>' for x in k)
ETK={'tahmini':'<span class="etiket">Tahmini</span>','bekleniyor':'<span class="etiket">Bekleniyor</span>','resmi':''}
KT=V['kidemTavani']; kid=lambda y:max((k for k in KT if k['bas'][:4]==y),key=lambda k:k['bas'])
def huc(y,x):
    d=(trd(x['bas']),trd(x['bit'])) if 'bas' in x else (f'01.01.{y}',f'31.12.{y}')
    v=yuz(x['oran']) if 'oran' in x else tl(x['deger']) if x['deger'] else ''
    return f'<td data-l="{y}"><span>'+(f'<b>{v}</b>' if v else '')+ETK[x['durum']]+f'<small>{d[0]}–{d[1]}</small></span></td>'
PAR=''
for ad,al in [('Asgari ücret, brüt',lambda y:Y[y]['asgariBrut']),('Asgari ücret, net',lambda y:Y[y]['asgariNet']),('SGK prim tavanı',lambda y:Y[y]['sgkTavan']),('Kıdem tazminatı tavanı',kid),('Kurumlar vergisi, genel oran',lambda y:Y[y]['kurumlar'])]:
    PAR+=f'<tr><th scope="row">{ad}<small>Kaynak: {kay(*dict.fromkeys(al(y)["kaynak"] for y in Y))}</small></th>'+''.join(huc(y,al(y)) for y in Y)+'</tr>'
tk=lambda x:f'<li data-d="{x[0]}" data-t="{x[3]}"><time datetime="{x[0]}">{trd(x[0])}</time><span><strong>{x[1]}</strong></span><small>{x[2]}</small></li>'
nx=lambda x:f'<li data-d="{x[0]}"><time datetime="{x[0]}"><b>{int(x[0][8:])}</b><span>{AY[int(x[0][5:7])-1]} {x[0][:4]}</span></time><div><strong>{x[1]}</strong><small>{x[2]}</small><em></em></div></li>'
opt=lambda L:''.join(f'<option value="{v}">{n}</option>' for v,n in L)
def alan(ad,etiket,ic,on): return f'<div><label for="{on}{ad}">{etiket}</label>'+ic.replace('ID',f'id="{on}{ad}" name="{ad}"')+'</div>'
sec=lambda L:f'<select ID>{opt(L)}</select>'
para=lambda v:f'<input ID inputmode="decimal" autocomplete="off" value="{v}">'
YAZ='<button type="button" class="btn bos yaz" data-yazdir>Yazdır</button>'
def hesap(ad,alanlar,ek=''): return f'<div class="hesap"><div class="calc"><form data-hesap="{ad}">'+''.join(alan(*x,on=ad+'-') for x in alanlar)+f'</form><div class="out" aria-live="polite"></div></div>{ek}</div>'
def ara(id_etiket,ne): return f'<label for="ara">{id_etiket}</label><input class="search" id="ara" type="search" autocomplete="off"><div id="yok" class="yok" role="status" hidden><b>“<span></span>” için {ne} bulunamadı</b><p>Yazımı kontrol edin veya daha kısa bir kelime deneyin.</p><button type="button" class="btn">Aramayı temizle</button></div>'
UA=[('yil','Dönem',sec([(y,y+('' if d['tarife']['durum']=='resmi' else ' (vergi dilimleri tahmini)')) for y,d in Y.items()])),('yon','Girilen tutar',sec([('brut','Brüt ücret'),('net','Net ücret')])),('tutar','Aylık tutar (TL)',para('50.000')),('isv','İşveren SGK prim oranı',sec(R['isveren']))]
SEKME=[('ucret','Ücret',hesap('ucret',UA,YAZ+'<div class="dokum" data-tablo></div>')+'<p class="note">Tek işveren, tam ay çalışma. Engellilik indirimi, asgari ücret desteği, BES ve özel sigorta kesintileri dahil değildir.</p>'),
('kdv','KDV ve tevkifat',hesap('kdv',[('tutar','Tutar (TL)',para('10.000')),('dahil','KDV durumu',sec([(0,'KDV hariç'),(1,'KDV dahil')])),('oran','KDV oranı',sec([(x,yuz(x)) for x in R['kdv']])),('pay','Tevkifat oranı',sec([(0,'Tevkifat yok')]+[(i,f'{i}/10') for i in R['tevkifat']]))],YAZ)+'<p class="note">İşlemin tevkifata tabi olup olmadığı ve oranı KDV Genel Uygulama Tebliği’ne göre belirlenir.</p>'),
('tazminat','Kıdem ve ihbar',hesap('tazminat',[('giris','İşe giriş','<input ID type="date" value="2021-01-04">'),('cikis','Son çalışma günü','<input ID type="date">'),('brut','Aylık giydirilmiş brüt ücret (TL)',para('60.000')),('neden','Ayrılış nedeni',sec([('isveren','İşveren feshi (haklı neden yok)'),('hakli','Emeklilik, askerlik, evlilik veya işçinin haklı feshi'),('istifa','İstifa')])),('gv','İhbar için gelir vergisi dilimi',sec([(o,yuz(o)) for _,o in Y['2026']['tarife']['ucret']]))],YAZ)+'<p class="note">Giydirilmiş ücret; brüt ücrete düzenli yemek, yol ve ikramiye gibi ödemelerin eklenmesiyle bulunur. Kullanılmamış izin ve fazla mesai alacakları dahil değildir.</p>'),
('sirket','Şahıs / şirket',hesap('sirket',[('kar','Yıllık vergi öncesi kâr (TL)',para('1.500.000')),('dag','Dağıtılan kâr oranı: <output>%100</output>','<input ID type="range" min="0" max="100" step="10" value="100">')],YAZ)+f'<p class="note">{V["temettuSinir"]["yil"]} tarifesiyle, teşvik ve istisnasız karşılaştırmadır. Bağ-Kur, genç girişimci istisnası, asgari kurumlar vergisi, yedek akçe ve kuruluş giderleri dahil değildir. Kâr payının vergiye tabi yarısı {tl(V["temettuSinir"]["deger"])} tutarını aşarsa ortağın başka geliri olmadığı varsayımıyla beyan farkı hesaplanır.</p>')]
page('hesaplamalar','Hesaplamalar','<div class="tabs" role="tablist" aria-label="Hesaplama türü">'+''.join(f'<button type="button" role="tab" id="t-{a}" data-ad="{a}" aria-controls="p-{a}">{n}</button>' for a,n,_ in SEKME)+'</div>'+''.join(f'<div role="tabpanel" id="p-{a}" aria-labelledby="t-{a}">{h}</div>' for a,_,h in SEKME)+'<p class="note">Sonuçlar bilgilendirme amaçlıdır; bordro ve beyan işlemlerinden önce teyit edilmelidir. Girdiğiniz tutarlar tarayıcınızdan çıkmaz.</p>')
TY=V['takvim']['yil']
page('vergi-takvimi',f'{TY} Vergi Takvimi','<div class="ust"><div class="chips">'+''.join(f'<button type="button" data-t="{v}" aria-pressed="{"false" if v else "true"}">{n}</button>' for v,n in [('','Tümü'),('Vergi','Vergi'),('KDV','KDV'),('SGK','SGK')])+f'</div><button type="button" class="btn bos yaz" style="margin:0" data-yazdir>Yazdır</button></div><p class="note">Aylık beyan veren mükellefler için temel tarihler. Hafta sonu ve resmî tatile rastlayan günler izleyen ilk iş gününe kaydırıldı. Son kontrol: {GUN}. Süre uzatımları için <a href="https://www.gib.gov.tr">Gelir İdaresi Başkanlığı</a> duyurularını esas alın.</p><div class="cal">'+''.join(f'<section><h2>{AY[int(m[5:])-1]} {m[:4]}</h2><ul>'+''.join(tk(x) for x in TK if x[0][:7]==m)+'</ul></section>' for m in sorted({x[0][:7] for x in TK}))+'</div>')
k26=kid('2026'); k27=kid('2027'); t27=Y['2027']['tarife']; U=tl(t27['ucret'][0][0]); SE=V['sermaye']; TS=V['temettuSinir']
SSS=[('2027 asgari ücreti ne kadar?',f'Günlük brüt {tl(V["asgariGunluk2027"])} olarak belirlendi. Aylık karşılığı brüt {tl(Y["2027"]["asgariBrut"]["deger"])}, net {tl(Y["2027"]["asgariNet"]["deger"])}.','01.01.2027–31.12.2027',('au2027','au')),
('2027 gelir vergisi dilimleri açıklandı mı?',f'Evet. Ücretliler için ilk dilim sınırı {U}.' if t27['durum']=='resmi' else f'{GUN} itibarıyla resmî tarife yayımlanmadı. {yuz(R["yenidenDegerleme"])} yeniden değerleme oranıyla ücretliler için ilk dilim sınırı {U} {ETK["tahmini"]}. Kesin tutarlar Gelir Vergisi Genel Tebliği ile belli olur.','01.01.2027–31.12.2027',(t27['kaynak'],)),
('Kıdem tazminatı tavanı ne kadar?',f'{trd(k26["bas"])}–{trd(k26["bit"])} döneminde {tl(k26["deger"])}. {trd(k27["bas"])}–{trd(k27["bit"])} dönemi: '+(tl(k27['deger'])+'.' if k27['deger'] else ETK['bekleniyor']),f'{trd(k26["bas"])}–{trd(k27["bit"])}',('kidem',)),
('Kıdem tazminatı için ne kadar çalışmak gerekir?','Aynı işverene bağlı en az bir yıl çalışma ve iş sözleşmesinin kanunda sayılan nedenlerden biriyle sona ermesi gerekir. İstifada kural olarak kıdem tazminatı doğmaz.',f'{GUN} itibarıyla yürürlükte',('kidem',)),
('İhbar süreleri kaç haftadır?','Altı aydan az çalışmada 2, altı ay – bir buçuk yıl arasında 4, bir buçuk – üç yıl arasında 6, üç yıldan fazla çalışmada 8 haftadır.',f'{GUN} itibarıyla yürürlükte',('is',)),
('Şirketimin sermayesi asgari tutarın altında; son tarih nedir?',f'Süre {trd(SE["son"])} tarihine uzatıldı. Asgari sermaye limited şirketlerde {tl(SE["limited"])}, esas sermaye sistemindeki anonim şirketlerde {tl(SE["anonim"])}.',f'{trd(SE["son"])} tarihine kadar',('sermaye',)),
('Kurumlar vergisi oranı 2027’de değişiyor mu?',f'Genel oran {yuz(Y["2027"]["kurumlar"]["oran"])}. Sanayi sicil belgesi olan ve fiilen üretim yapan kurumların üretim kazançlarında 2027’den itibaren {yuz(R["uretimKurumlar"])} oranı uygulanır.','01.01.2027–31.12.2027',('kv',)),
('Ortağa dağıtılan kârdan ne kadar stopaj kesilir?',f'Gerçek kişi ortağa dağıtılan kâr payından {yuz(R["stopaj"])} stopaj kesilir. {TS["yil"]} yılında kâr payının vergiye tabi yarısı {tl(TS["deger"])} tutarını aşarsa ortak yıllık beyanname verir ve kesilen stopajın tamamını mahsup eder.',f'01.01.{TS["yil"]}–31.12.{TS["yil"]}',('kv','temettu')),
('Muhasebeye evrakları ne zaman teslim etmeliyim?','İzleyen ayın 10’una kadar. Evrak listesi <a href="../mukellef/index.html">Mükellef Bilgi Panosu</a> sayfasındadır.','',())]
page('sorular','Sık Sorulan Sorular',ara('Sorularda arayın','soru')+'<ul class="acc faq" data-list style="margin-top:26px">'+''.join(f'<li><details><summary>{a}</summary><p>{b}</p>'+(f'<p class="note">Geçerlilik: {d}. Kaynak: {kay(*k)}.</p>' if k else '')+'</details></li>' for a,b,d,k in SSS)+'</ul>')
AD=['Hesaplamalar','Sorgulamalar','Devlet kurumları','SGK','Bakanlıklar','Bankalar','YMM odaları','SMMM odaları','Gazeteler','Televizyonlar']
ILK=[('Asgari Ücret 2026','https://www.muhasebetr.com/asgari-ucret/'),('Vergi Dilimleri 2026','https://www.muhasebetr.com/gelir-vergisi-dilimleri/')]
AKOR=''.join(f'<details><summary>{n}</summary><ul class="cols">{lis([(t,u) for t,u in g[1:]])}</ul></details>' for n,g in zip(AD,D['linkler']))
ILKH=f'<ul class="ilk">{lis(ILK)}</ul>'
page('linkler','Faydalı Linkler',ILKH+ara('Kurum, banka veya hesaplama arayın','link')+'<div class="acc" data-list style="margin-top:24px">'+AKOR+'</div>')
nl=lambda r:''.join(f'<li><a href="{r}{s}.html">{e(t)}</a></li>' for _,t,s in NEWS)
FX=f'<h2>TCMB döviz kurları</h2><table class="fx satir" data-src="../doviz.php"><thead><tr><th scope="col">Döviz</th><th scope="col">Alış</th><th scope="col">Satış</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row">{n}</th><td data-l="Alış">{say(x,4)} TL</td><td data-l="Satış">{say(y,4)} TL</td></tr>' for n,x,y in V['kur']['satir'])+f'</tbody></table><p class="note" id="fxnote">Geçerlilik: {trd(V["kur"]["tarih"])}. Kaynak: {kay("tcmb")}.</p>'
def low(s): return s.replace('I','ı').replace('İ','i').lower()
docs=[low(x.strip('- ')) for x in (T(l) for l in D['haber2']) if x.startswith('-')]; docs=[(x[0].replace('i','İ') if x[0]=='i' else x[0].upper())+x[1:].replace(' z rapor',' Z rapor').replace(' pos ',' POS ') for x in docs]
# --- Ana sayfa
PRATIK=['Amortisman Sınırı','Vergiden Müstesna Yemek Bedeli','Emlak Vergisi Oranları','Fatura Düzenleme Sınırı','Değer Artış Kazançları İstisna Tutarları','Kıdem Tazminatı Tavanı','Usulsüzlük Cezalarına Ait Cetvel','Yıllık Ücretli İzinler']
G=[('Muhasebe',[0,1,2,3,4,15]),('Bordro, personel ve SGK',[5,6,7,8,9]),('Vergi',[10,11]),('Şirket ve şube işlemleri',[12,13]),('Genel danışmanlık',[14])]
OZ=[e(hiz[0])+'<br>'+e(hiz[1])]+[e(hiz[g[0]]) for _,g in G[1:]]
shell('','','Tanju Taş, Serbest Muhasebeci Mali Müşavir, Antalya.',f"""
<section class="hero koyu"><div class="w"><div><h1>Tanju Taş</h1><p class="role">Serbest Muhasebeci Mali Müşavir, Antalya</p><a class="no" href="tel:+905553030698">0555 303 06 98</a></div>
<div class="par"><h2>Güncel tutarlar</h2><table class="satir"><thead><tr><th scope="col"><span class="gor">Kalem</span></th>{''.join(f'<th scope="col">{y}</th>' for y in Y)}</tr></thead><tbody>{PAR}</tbody></table></div></div></section>
<div class="quick"><nav class="w" aria-label="Resmî bağlantılar"><ul>{lis(QUICK)}</ul></nav></div>
<section class="band"><div class="w"><div class="ust"><h2>Yaklaşan beyan ve ödemeler</h2><a class="more" href="vergi-takvimi/index.html">{TY} takviminin tamamı</a></div><ul class="next">{''.join(nx(x) for x in TK)}</ul><p id="takvim-bitti" hidden>Bu takvimdeki tarihler tamamlandı. Yeni yıl takvimi hazırlanıyor.</p></div></section>
<section class="band stone"><div class="w"><h2 style="margin-bottom:32px">Ücret hesaplama</h2>{hesap('ucret',UA)}<a class="more" style="margin-top:20px" href="hesaplamalar/index.html">Aylık döküm ve diğer hesaplamalar</a></div></section>
<section class="band"><div class="w hizmet"><div><h2>Hizmetlerimiz</h2><ul>{''.join(f'<li><h3>{n}</h3><p>{o}</p></li>' for (n,_),o in zip(G,OZ))}</ul><a class="more" href="hizmetlerimiz/index.html">Hizmetlerin tam listesi</a></div>
<div class="evrak"><h2>Muhasebeye verilecek evraklar</h2><ol>{''.join(f'<li>{e(x)}</li>' for x in docs)}</ol><p>İzleyen ayın 10’una kadar eksiksiz olarak hazırlanmasını rica ederiz.</p></div></div></section>
<section class="band stone"><div class="w split"><div><h2>Sitemize Hoşgeldiniz...</h2><p style="margin-top:20px"><strong>SİTEMİZ AÇILDI !...</strong><br>Site ziyaretçilerimize faydalı olması dileğiyle.</p><p style="margin-top:14px">TANJU TAŞ, SMMM<br>www.tanjutas.com.tr</p></div><div><h2>Duyurular / Yazılar</h2><ul class="rows">{nl("duyurular/")}</ul><a class="more" href="duyurular/index.html">Tümüne ulaşmak için tıklayın</a></div></div></section>
<section class="band"><div class="w two haber"><div><h2>Basından yazı, yorum ve haberler</h2>{feed(yaz[:8])}<a class="more" href="guncelyazilar/index.html">Tümüne ulaşmak için tıklayın</a></div><div><h2>Mevzuattaki Gelişmeler</h2>{feed(mev[:7])}<a class="more" href="guncelmevzuat/index.html">Tümüne ulaşmak için tıklayın</a></div></div></section>
<section class="band stone"><div class="w two"><div><h2>Pratik Bilgiler</h2><ul class="pratik">{''.join(f'<li>{x}</li>' for x in PRATIK)}</ul><a class="more" href="pratikbilgiler/index.html">Detaylı bilgi almak için tıklayın</a></div><div>{FX.replace('../doviz.php','doviz.php')}<h2 style="margin-top:56px">Muhasebe Standartları</h2><p>Ülke içinde kullanılan muhasebe standartlarını uluslararası standartlarla bütünleştirebilmek için 1995 yılından bu yana 43 uluslararası muhasebe standardı Türkiye’ye ...</p><a class="more" href="muhasebestandartlari/index.html">Detaylı bilgi almak için tıklayın</a></div></div></section>
<section class="band"><div class="w split"><div><h2>Faydalı Linkler</h2>{ILKH}</div><div class="acc">{AKOR}</div></div></section>""",depth=0)
# --- Kurumsal
hk=[T(l) for l in D['hakkimizda']]
page('hakkimizda','Hakkımızda',f'<div class="split"><p class="lead">{e(hk[0])}</p><div><p style="margin-bottom:24px"><strong>{e(hk[1])}</strong></p><ul class="tick">'+''.join(f'<li>{e(x.lstrip("- "))}</li>' for x in hk[2:])+'</ul></div></div>')
assert sorted(i for _,g in G for i in g)==list(range(len(hiz)))
page('hizmetlerimiz','Hizmetlerimiz',''.join(f'<div class="group split"><h2>{n}</h2><ul class="tick">'+''.join(f'<li>{e(hiz[i])}</li>' for i in g)+'</ul></div>' for n,g in G),)
KY=json.loads((K/'kunye.json').read_text('utf-8')); BOS=[k for k,v in KY.items() if not v]
def ky(k,v): return TEL.format('') if k=='Telefon' else MAIL if k=='E-posta' else e(v)
page('iletisim','İletişim','<div class="two"><div class="kunye"><h2 style="margin-bottom:20px">Künye</h2><dl>'+''.join(f'<dt>{k}</dt><dd>{ky(k,v)}</dd>' for k,v in KY.items() if v and k!='_not')+'</dl><a class="btn" style="margin-top:20px" href="https://www.google.com/maps/search/?api=1&amp;query=Kuzeyyaka+Mah.+2550+Sok.+No+43+Kepez+Antalya">Haritada aç</a></div><div><form class="msg" action="../gonder.php" method="post"><h2>Mesaj gönderin</h2><div><label for="ad">Ad soyad</label><input id="ad" name="ad" autocomplete="name" maxlength="100" required></div><div><label for="eposta">E-posta adresiniz</label><input id="eposta" name="eposta" type="email" autocomplete="email" maxlength="200" required></div><div><label for="konu">Konu</label><input id="konu" name="konu" maxlength="150" required></div><div><label for="mesaj">Mesaj</label><textarea id="mesaj" name="mesaj" rows="6" maxlength="4000" required></textarea></div><div class="tuzak" aria-hidden="true"><label for="web">Boş bırakın</label><input id="web" name="web" tabindex="-1" autocomplete="off"></div><p class="note" style="margin:0">Bilgileriniz 6698 sayılı KVKK kapsamında yalnızca talebinizi yanıtlamak için kullanılır; mesaj büronun e-posta adresine iletilir, sitede saklanmaz. T.C. kimlik numarası, şifre veya banka bilgisi yazmayın.</p><div><label class="onay" for="kvkk"><input id="kvkk" name="kvkk" type="checkbox" value="1" required><span>Bilgilendirmeyi okudum.</span></label></div><button class="btn" type="submit">Gönder</button></form><div class="durum" id="gonderildi" role="status" hidden><h2 tabindex="-1">Mesajınız gönderildi</h2><p>Yanıt, yazdığınız e-posta adresine gelecek. Acil konular için 0555 303 06 98 numarasını arayabilirsiniz.</p><div class="act"><button type="button" class="btn bos" data-form>Yeni mesaj yaz</button></div></div><div class="durum kotu" id="gonderilemedi" role="alert" hidden><h2 tabindex="-1">Mesajınız gönderilemedi</h2><p>Yazdıklarınız silinmedi. Yeniden deneyebilir, mesajı kendi e-posta uygulamanızda açabilir veya telefonla arayabilirsiniz.</p><div class="act"><button type="button" class="btn" data-form>Mesaja dön</button><a class="btn bos" id="eposta-ac" href="mailto:info@tanjutas.com.tr">E-posta uygulamasında aç</a><a class="btn bos" href="tel:+905553030698">Ara</a></div></div></div></div>')
ik=[T(l) for l in D['insankaynaklari']]
page('insankaynaklari','İnsan Kaynakları','<div class="prose">'+''.join(f'<p class="lead">{e(x)}</p>' for x in ik if 'aşvur' in x or 'özgeçmiş' in x)+f'<a class="btn" href="mailto:info@tanjutas.com.tr">info@tanjutas.com.tr</a></div>')
page('mukellef','Mükellef Bilgi Panosu','<div class="split"><div><h2>Muhasebeye verilecek evraklar</h2><p>İzleyen ayın 10’una kadar eksiksiz olarak hazırlanmasını rica eder, iyi çalışmalar dileriz.</p></div><ul class="tick">'+''.join(f'<li><strong>{e(x)}</strong></li>' for x in docs)+'</ul></div>')
page('duyurular','Duyurular ve yazılar',f'<ul class="rows">{nl("")}</ul>')
for i,t,s in NEWS:
    L=[l for l in D[f'haber{i}']]
    if low(T(L[0]))==low(t): L=L[1:]
    out=''
    for l in L:
        x=T(l); hd=len(x)<70 and (x.isupper() or re.match(r'\d\. .*:$',x) or x.startswith('Kıdem tazminatının tavan'))
        out+=f'<h2>{e(x)}</h2>' if hd and not x[0].isdigit() else f'<h3>{e(x)}</h3>' if hd else f'<p>{rich(l)}</p>'
    out=re.sub(r'<p>(Soru|Cevap):',r'<p><strong>\1:</strong>',out)
    page('duyurular',t,f'<div class="prose">{out}<p><a href="index.html">Tüm duyurular</a></p></div>',path=f'duyurular/{s}.html',up='<a href="index.html">Duyurular</a>')
# --- Kaynak sayfaları
page('guncelmevzuat','Güncel Mevzuat',feed(mev)); page('guncelyazilar','Basından Yazılar',feed(yaz))
for s,t in [('pratikbilgiler','Pratik Bilgiler'),('muhasebestandartlari','Muhasebe Standartları'),('kosgebmevzuati','KOSGEB Mevzuatı'),('disticaretmevzuati','Dış Ticaret Mevzuatı')]:
    page(s,t,f'<ul class="rows two" style="gap:0 clamp(32px,5vw,80px)">{lis(links(s))}</ul>'+(f'<div style="margin-top:72px;max-width:640px">{FX}</div>' if s=='pratikbilgiler' else ''))
page('danistaykararlari','Danıştay Kararları','<a class="btn" href="https://karararama.danistay.gov.tr/">Danıştay kararlarında detaylı arama yapın</a>')
page('yargitaykararlari','Yargıtay Kararları','<a class="btn" href="http://www.yargitay.gov.tr">Yargıtay kararlarına ulaşın</a>')
page('ekonomihaberleri','Ekonomi Haberleri','<iframe height="620" loading="lazy" title="Anadolu Ajansı ekonomi haberleri" src="https://www.aa.com.tr/tr/isdunyasi/aase/sitenekle/?cat=171&amp;count=5&amp;design=A%C3%A7%C4%B1k&amp;img=1&amp;title=1"></iframe>')
CAT={'VİRÜS','SIKIŞTIRMA','GÖRÜNTÜ','İŞLETİM SİSTEMİ','KELİME İŞLEMCİ','e-POSTA','MESAJLAŞMA','DİSK TEMİZLEYİCİLER','BÜRO','MASAÜSTÜ','İNTERNET','DİĞER'}
out='';buf=[]
for l in D['programlar']:
    x=T(l); u=[i for i in l if i[0]=='a']
    if x in CAT: out+=('</ul></div>' if out else '')+f'<div class="group split"><h2>{e("E-posta" if x=="e-POSTA" else x[0]+low(x[1:]))}</h2><ul class="rows">'; continue
    tx=''.join(i[1] for i in l if i[0]=='t').strip()
    if tx: buf.append(tx)
    if u: out+=f'<li><a href="{e(u[0][1])}">{e(buf[0])}</a>'+''.join(f'<p>{e(b)}</p>' for b in buf[1:])+'</li>'; buf=[]
page('programlar','Ücretsiz Programlar',out+'</ul></div>')
out='';ul=False
for l in D['basel']:
    x=T(l); isl=any(i[0]=='a' for i in l)
    if isl!=ul: out+='<ul class="rows">' if isl else '</ul>'; ul=isl
    if isl:
        p=''.join(i[1] for i in l if i[0]=='t').strip(' ().'); k=[i for i in l if i[0]=='a']
        out+='<li>'+(f'<span class="d">{e(p)}</span>' if re.search(r'\d{4}|Soru',p) else '')+''.join(f'<a href="{e(i[1])}">{e(i[2])}</a>' for i in k)+'</li>'
    elif x=='BASEL': pass
    elif len(x)<90: out+=f'<{"h2" if x.startswith("Basel") else "h3"}>{e(x)}</{"h2" if x.startswith("Basel") else "h3"}>'
    else: out+=f'<p>{e(x)}</p>'
page('basel','Basel II',f'<div class="prose" style="max-width:54em">{out}{"</ul>" if ul else ""}</div>')
M=[T(l) for l in D['mortgage']]
page('mortgage','Mortgage','<div class="prose"><h2>'+e(M[0]+' '+M[1])+'</h2>'+''.join('<p>'+re.sub(r'^((GEÇİCİ )?MADDE \d+(/\w)?)',r'<strong>\1</strong>',e(x))+'</p>' for x in M[2:])+'</div>')
P=[T(l) for l in D['tekduzenhesapplani']]; P=P[P.index('HESAP PLANI')+1:]
out='';n=0
for x in P:
    m=re.match(r'(\d+)\.? *(.*)$',x)
    if m and not m[2]: continue
    if not m:
        out+=f'<li class="l2"><span></span><span>{e(x)}</span></li>' if '7/' in x else ''; continue
    n+=1; out+=f'<li class="l{len(m[1])}"><span class="no">{m[1]}</span><span>{e(m[2])}</span></li>'
page('tekduzenhesapplani','Tek Düzen Hesap Planı',ara('Hesap kodu veya adı arayın','hesap')+f'<ul class="plan" data-list>{out}</ul>')
# --- Eski adresler ve site haritası
(O/'.htaccess').write_text('DirectoryIndex index.html\nRewriteEngine On\n'+''.join(f'RewriteCond %{{QUERY_STRING}} (^|&)haber_id={i}(&|$)\nRewriteRule ^duyurular/haber_oku\\.php$ /duyurular/{s}.html? [R=301,L]\n' for i,_,s in NEWS)+'RewriteRule ^mukellef/haber_oku\\.php$ /mukellef/? [R=301,L]\n')
urls=sorted('' if str(p.parent)==str(O) else str(p.relative_to(O)).replace('index.html','') for p in O.rglob('*.html'))
(O/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://www.tanjutas.com.tr/{u}</loc></url>' for u in urls)+'</urlset>')
(O/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://www.tanjutas.com.tr/sitemap.xml\n')
print(len(urls),'sayfa;',len(mev),'mevzuat,',len(yaz),'yazı,',n,'hesap,',len(docs),'evrak'); print('Künyede eksik:',', '.join(BOS) or 'yok')
