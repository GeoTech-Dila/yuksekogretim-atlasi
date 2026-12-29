"""Kırıkkale'nin haritaya nasıl eklendiğini anlatan ek pafta."""
import anlat as m
from PIL import Image, ImageDraw

def ek():
    r=m.a.loc['Kırıkkale']
    assert r.osm==1 and r.devlet==1 and r.kayitli==30555
    im=Image.new('RGB',(1920,1080),m.bg)
    m.D=d=ImageDraw.Draw(im)
    t=m.txt
    t(64,48,'TÜRKİYE    /    YÜKSEKÖĞRETİM MEKÂNSAL ATLASI',22,m.teal,True)
    t(1850,48,'VERİ KAPSAMI    /    KIRIKKALE',22,m.purple,True,500,'rt')
    t(60,111,'Kırıkkale haritaya nasıl eklendi?',60,m.ink,True)
    t(63,202,'Kampüs, OpenStreetMap’te “university” yerine “college” etiketiyle kayıtlı. İlk sorgu bu yüzden onu getirmemişti.',28,m.mut)
    d.line((62,266,1858,266),'#D4C7ED',2)
    for k,parts in m.polys.items():
        for p in parts:d.polygon([(x+49,y+302) for x,y in p],fill='#6B48B5' if k=='Kırıkkale' else '#CBBBEA',outline='white',width=2)
    x,y=m.pts['Kırıkkale'];x+=49;y+=302
    d.ellipse((x-22,y-22,x+22,y+22),outline=m.ink,width=3)
    d.line([(x,y-22),(x,y-96),(x+65,y-96)],m.ink,3)
    m.box(x+64,y-124,173,56,m.ink,15)
    t(x+83,y-111,'Kırıkkale',30,'white',True)
    t(72,310,'↑ K',22,m.mut,True)
    d.line((76,745,76+200000*m.sc,745),m.ink,3);t(76,757,'≈ 200 km',18)
    t(75,812,'Açık mor: İlk sorguda kaydı bulunan 80 il',22,m.mut,True)
    t(600,812,'Koyu mor: Sonradan eklenen Kırıkkale',22,m.purple,True)
    m.box(1230,310,624,526,'#EBE3FA',30)
    t(1266,351,'KIRIKKALE ÜNİVERSİTESİ',25,m.teal,True)
    t(1265,403,'1 devlet üniversitesi',43,m.ink,True)
    t(1266,470,'Kurum envanteri ve YÖK Atlas',25,m.mut)
    d.line((1266,528,1818,528),'#CDBFE4',2)
    t(1265,562,'30.555',52,m.purple,True)
    t(1266,637,'2025–26 döneminde ilde kayıtlı öğrenci',24,m.mut)
    t(1266,717,'Kampüs arazisi',25,m.ink,True)
    t(1266,764,m.fmt(r.km2,2)+' km²',30,m.teal,True)
    m.box(60,876,1795,124,'#E1F2F0')
    t(87,898,f'Genç başına {m.fmt(r.m2_genc,2)} m², endeks {m.fmt(r.endeks,2)}   •   Yetişkin başına {m.fmt(r.m2_yetiskin,2)} m², endeks {m.fmt(r.endeks18,2)}',29,m.ink,True)
    t(87,953,'Sadeleştirilmiş il sınırı kampüsü Ankara tarafında bıraktığı için il bilgisi OSM adresinden alındı: Yahşihan, Kırıkkale.',25,m.mut)
    t(62,1025,'Kaynaklar: YÖK Atlas, UniTürkiye, Ünistatistik 2025–26, © OpenStreetMap katkıcıları  •  28–29 Aralık 2026  /  way/258632182, amenity=college',20,m.mut)
    return im
ek().save(m.P/'kirikkale.png')

