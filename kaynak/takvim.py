"""Takvimi tutarlar.json kurallarından üretir; tatile rastlayan gün ilk iş gününe kayar (VUK md. 18)."""
from datetime import date,timedelta
import calendar
AY='Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split()
def uret(t):
    y=t['yil']; tatil={f'{y}-{x}' for x in t['tatil']}
    def kay(d):
        while d.weekday()>4 or d.isoformat() in tatil: d+=timedelta(1)
        return d.isoformat()
    L=[tuple(x) for x in t['ek']]
    for m in range(1,13):
        donem=f'{AY[m-2]} {y-1 if m==1 else y} dönemi'
        for g,ad,tur in t['aylik']: L.append((kay(date(y,m,min(g,calendar.monthrange(y,m)[1]))),ad,donem,tur))
    for g,ad,donem,tur in t['tekil']: L.append((kay(date.fromisoformat(f'{y}-{g}')),ad,donem,tur))
    return sorted(L)
