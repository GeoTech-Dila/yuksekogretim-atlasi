"""Yalnızca analiz paftaları için Kırıkkale kapsam açıklaması."""
import anlat as m
from PIL import Image, ImageDraw
from pathlib import Path
from shutil import copyfile

def kutu(im,j):
    d=ImageDraw.Draw(im)
    if j==11:
        d.rectangle((78,887,1829,945),fill='#E1F2F0')
        d.text((82,897),'Kırıkkale Üniversitesi ildeki tek devlet üniversitesi. İlde 30.555 öğrenci kaydı var.',font=m.font(32,True),fill=m.ink,anchor='lt')
    else:
        d.rectangle((50,772,1890,828),fill=m.bg)
        text=m.scenes[j-1][4].split(' Gri')[0].split(', gri')[0].rstrip('.')
        if j==4:text='Koyu mor daha geniş araziyi gösterir'
        if j==6:text='Koyu mor geniş araziyi, büyük daire daha çok merkezi gösterir'
        if j==2:text='Koyu mor daha çok kayıt demek. Kırıkkale Üniversitesi var. Kullandığımız OSM sorgusunda il için kayıt çıkmadı'
        else:text+='.'+'  Gri: Kırıkkale Üniversitesi var. OSM verisinde kampüs alanı ölçülemedi'
        d.text((60,785),text+'.',font=m.font(23,True),fill=m.mut,anchor='lt')
    return im

def ek():
    r=m.a.loc['Kırıkkale']
    assert r.osm==0 and r.devlet==1 and r.kayitli==30555
    im=Image.new('RGB',(1920,1080),m.bg)
    m.D=d=ImageDraw.Draw(im)
    t=m.txt
    t(64,48,'TÜRKİYE    /    YÜKSEKÖĞRETİM MEKÂNSAL ATLASI',22,m.teal,True)
    t(1850,48,'VERİ KAPSAMI    /    KIRIKKALE',22,m.purple,True,500,'rt')
    t(60,111,'Kırıkkale’de üniversite var. Peki il neden gri?',60,m.ink,True)
    t(63,202,'Kırıkkale Üniversitesi kurum listesinde yer alıyor. Ancak kullandığımız OpenStreetMap sorgusu il için kayıt döndürmedi.',28,m.mut)
    d.line((62,266,1858,266),'#D4C7ED',2)
    for k,parts in m.polys.items():
        for p in parts:d.polygon([(x+49,y+302) for x,y in p],fill=m.gray if k=='Kırıkkale' else '#CBBBEA',outline='white',width=2)
    x,y=m.pts['Kırıkkale'];x+=49;y+=302
    d.ellipse((x-22,y-22,x+22,y+22),outline=m.ink,width=3)
    d.line([(x,y-22),(x,y-96),(x+65,y-96)],m.ink,3)
    m.box(x+64,y-124,173,56,m.ink,15)
    t(x+83,y-111,'Kırıkkale',30,'white',True)
    t(72,310,'↑ K',22,m.mut,True)
    d.line((76,745,76+200000*m.sc,745),m.ink,3);t(76,757,'≈ 200 km',18)
    t(75,812,'Mor: OSM sorgusunda kayıt bulunan 80 il',22,m.purple,True)
    t(600,812,'Gri: Sorguda kayıt bulunmayan tek il',22,m.mut,True)
    m.box(1230,310,624,526,'#EBE3FA',30)
    t(1266,351,'KIRIKKALE ÜNİVERSİTESİ',25,m.teal,True)
    t(1265,403,'1 devlet üniversitesi',43,m.ink,True)
    t(1266,470,'Kurum envanteri ve YÖK Atlas',25,m.mut)
    d.line((1266,528,1818,528),'#CDBFE4',2)
    t(1265,562,'30.555',52,m.purple,True)
    t(1266,637,'2025–26 döneminde ilde kayıtlı öğrenci',24,m.mut)
    t(1266,717,'Kampüs arazisi',25,m.ink,True)
    t(1266,764,'Ölçülemedi',30,m.teal,True)
    m.box(60,876,1795,124,'#E1F2F0')
    t(87,898,'Alan verisi eksik olduğu için Kırıkkale’nin genç ve yetişkin nüfus endekslerini hesaplamadık.',29,m.ink,True)
    t(87,953,'Haritadaki gri renk, kampüsün bulunmadığı ya da alanının sıfır olduğu anlamına gelmez.',25,m.mut)
    t(62,1025,'Kaynaklar: YÖK Atlas, UniTürkiye, Ünistatistik 2025–26, © OpenStreetMap katkıcıları  •  28 Aralık 2026  /  amenity=university',20,m.mut)
    return im
for j in [2,4,6,8,9,10,11]:
    m.init(j)
    kutu(m.frame(j,6),j).save(m.P/f'{j:02}.png')
ek().save(m.P/'kirikkale.png')

