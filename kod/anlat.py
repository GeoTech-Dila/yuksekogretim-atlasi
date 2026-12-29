from PIL import Image,ImageDraw,ImageFont
import shapely as s,geopandas as g, math,sys,subprocess,functools
from pathlib import Path
P=Path('Anlatimli')
crs='+proj=laea +lat_0=39 +lon_0=35 +ellps=WGS84 +units=m'
a=g.read_file('iller.geojson').to_crs(crs).set_index('name')
o=g.read_file('osm.geojson').to_crs(crs)
bg='#F7F3FF'; ink='#231837';mut='#55496D';teal='#00796E';orange='#BC500A';purple='#6642AB';pink='#BE3178';gray='#727287'
colors=['#E1D8F8','#CBBAF3','#AD91E1','#8F6DCE','#6B48B5','#45257F']
cities=['İstanbul','Ankara','İzmir']
scenes=[
('Kurumlar','Üniversitelerin merkezleri nerede?','Her kurum, merkezinin bulunduğu ilde bir kez sayılır. İstanbul 58 kurumla ilk sırada.','kurum','Koyu mor, daha fazla kurum merkezi demek. Pasta büyüdükçe kurum sayısı artar.','İstanbul’da 58 kurum nasıl sayıldı?','11 devlet + 44 vakıf + 3 bağımsız vakıf MYO = 58 kurum','Bir üniversitenin başka illerdeki kampüsleri merkez sayısını artırmaz. MYO, meslek yüksekokulu demektir.','UniTürkiye  •  206 kurumluk envanter  /  204 ad YÖK Atlas ile eşleşti.'),
('Konumlar','Bir üniversite, birden fazla nokta','868 noktanın her biri OpenStreetMap’teki (OSM) bir üniversite kaydını gösteriyor.','osm','Mor koyulaştıkça kayıt sayısı artar. Her nokta bir kaydın haritadaki konumudur.','Ankara’da neden 101 nokta var?','22 kurum merkezi  •  101 ayrı harita kaydı','Kampüs, fakülte ve binalar ayrı kaydedilebilir. İl sınırı içinde kalan her nokta bir kez sayılır. 9 noktaya il atanamadı.','OpenStreetMap  •  28 Aralık 2026  /  Kırıkkale kampüsü 29 Aralık’ta eklendi  /  Yakın noktalar üst üste gelebilir.'),
None,
('Arazi','Kampüsler ne kadar yer kaplıyor?','Türkiye’de haritalanan arazi 239,07 km². Harita, binaların kat alanını göstermez.','km2','Koyu mor daha geniş araziyi gösterir. Kırıkkale’de haritalanan arazi 2,05 km².','Aynı araziyi iki kez saymamak için','Örnek: 6 + 4 − 2 = 8 km²','İki alanın 2 km²’si ortaksa bu kısım bir kez sayılır. İl sınırlarında kesilen alanlar birleştirilir. 1 km² = 1.000.000 m².','OSM 2026  /  Bina, yurt ve alt birim filtreleri uygulandı. Eksik çizimler sonucu etkiler.'),
('Yerleştirme','Kontenjanların ne kadarı doldu?','2025’te incelenen programların 661.681 genel kontenjanına 625.620 aday yerleşti.','merkez_genel','Koyu mor daha fazla genel kontenjanı gösterir. Sayılar kurumun merkez iline göre toplandı.','Ankara’da doluluk nasıl hesaplandı?','50.411 yerleşen ÷ 53.812 kontenjan × 100 = %93,68','Yerleşen sayısı, kesin kayıt yaptıran öğrenci sayısından farklı olabilir. Programın eğitim yeri başka bir ilde olabilir.','ÖSYM 2025  •  Tablo 3 ve 4  /  Genel kontenjanlar. Açık, uzaktan ve yurt dışı etiketleri filtrelendi.'),
('Karşılaştırma','Daha çok kurum, daha geniş arazi mi?','Üç büyükşehir arasında en fazla kurum merkezi İstanbul’da, en geniş haritalanmış arazi Ankara’da.','km2','Mor koyulaştıkça ölçülen arazi artar. Daire büyüklüğü merkez sayısını gösterir.','Üç büyükşehrin toplamı','58 + 22 + 10 = 90 merkez   •   12,91 + 31,65 + 7,21 ≈ 51,77 km²','Merkezler kayıtlı oldukları ilde, araziler ise bulundukları ilde sayılır. Aynı kurumun farklı illerde yerleşkeleri olabilir.','UniTürkiye × OSM 2026  /  Karşılaştırma İstanbul, Ankara ve İzmir’i kapsar.'),
('Nüfus','18–24 yaş grubunda kaç kişi var?','Türkiye’de 8.863.141 kişi bu yaş grubunda. Yaklaşık her beş gençten biri İstanbul’da yaşıyor.','n18_24','Mor koyulaştıkça ilde yaşayan 18–24 yaş grubundaki kişi sayısı artar.','Ankara’da 18–24 yaş grubunu bulalım','861.983 kişi (15–24 yaş) − 245.609 kişi (15–17 yaş) = 616.374 kişi','Bu grup üniversiteye gidebilecek genç nüfus hakkında fikir verir. Her gencin üniversiteye başvurduğu varsayılmaz.','TÜİK 2025  •  İstatistiklerle Çocuk, Tablo 1.1.11  /  İstatistiklerle Gençlik, Tablo 1.4'),
('Kişi başına alan','Bir gence kaç m² arazi düşüyor?','Türkiye genelinde haritalanan araziyi 18–24 yaş nüfusuna böldüğümüzde kişi başına 26,97 m² düşüyor.','m2_genc','Koyu mor, genç başına daha fazla arazi demek. Kırıkkale’de genç başına 61,91 m² düşüyor.','Ankara’da kilometrekareden metrekareye','31,651148 km² × 1.000.000 ÷ 616.374 genç ≈ 51,35 m² / genç','Paydada ildeki tüm gençler var. Bu oran bir üniversite öğrencisinin fiilen kullandığı alanı ölçmez.','OSM 2026 × TÜİK 2025  /  Türkiye oranı = 239.071.196 m² ÷ 8.863.141 genç'),
('Genç nüfus','Arazi payı ile genç nüfus payı dengeli mi?','Endeks 1 olduğunda ilin haritalanan kampüs arazisindeki payı ile genç nüfustaki payı eşittir.','endeks','Turuncu ulusal oranın altını, turkuaz üstünü gösterir. Kırıkkale’nin endeksi 2,30.','Ankara’nın endeksi neden 1,90?','51,35 m² / genç ÷ 26,97 m² / genç ≈ 1,90','Ankara’da genç başına haritalanan arazi ulusal oranın yaklaşık %90 üzerinde. Bu değer eğitim kalitesini ölçmez.','OSM 2026 × TÜİK 2025  /  Aynı sonuç, ilin arazi payı genç nüfus payına bölünerek de bulunur.'),
('Yetişkin nüfus','18 yaş ve üzerini sayarsak ne değişir?','Türkiye’de 86.092.168 kişiden 21.375.930 çocuk çıkarıldığında 64.716.238 yetişkin kalır.','endeks18','Turuncu 1’in altını, turkuaz 1’in üstünü gösterir. Kırıkkale’nin endeksi 2,46.','Ankara’da nüfus grubu değişince','31.651.148 m² ÷ 4.610.497 yetişkin ≈ 6,87 m²   •   6,865 ÷ 3,694 ≈ 1,86','Aynı arazi bu kez 18 yaş ve üzeri nüfusa bölünür. İl oranı Türkiye oranıyla karşılaştırılır. Hesapta yuvarlanmamış değerler kullanılır.','OSM 2026 × TÜİK 2025  /  Endeks 1 ulusal ortalamayı gösterir.'),
('Öğrenci kayıtları','Öğrenciler hangi illerde kayıtlı?','2025–26 döneminde toplam 6.301.434 öğrenci kaydı var. Açık öğretim kayıtları da bu sayıya dahil.','kayitli','Koyu mor daha fazla kayıtlı öğrenci demek. Açık öğretim kayıtları merkez ilde sayılır.','Kayıtlı öğrenci ile kampüs kullanımı neden farklı?','Kırıkkale Üniversitesi ildeki tek devlet üniversitesi. İlde 30.555 öğrenci kaydı var.','Ön lisans, lisans, yüksek lisans ve doktora kayıtları toplanır. Uzaktan okuyanlar da sayıldığı için bu toplamla kampüs kullanımı ölçülemez.','YÖK 2025–26  •  Ünistatistik il dağılımı  /  Ulusal toplam YÖK öğrenim düzeyleriyle kontrol edildi.')]
@functools.lru_cache(None)
def font(z,b):return ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',z)
def txt(x,y,v,z=26,c=ink,b=False,w=1800,anchor='lt'):
 while font(z,b).getlength(v)>w:z-=1
 D.text((x,y),v,font=font(z,b),fill=c,anchor=anchor)
def box(x,y,w,h,c,r=20):D.rounded_rectangle((x,y,x+w,y+h),r,c)
def ease(v):
 v=min(1,max(0,v));return v*v*(3-2*v)
def fmt(v,n=0):return f'{v:,.{n}f}'.translate(str.maketrans(',.','.,'))
x0,y0,x1,y1=a.total_bounds
sc=1110/(x1-x0)
def xy(x,y):return round((x-x0)*sc+20),round(((y0+y1)/2-y)*sc+254)
polys={k:[[xy(*z) for z in p.exterior.coords] for p in s.get_parts(gm.simplify(600)) if p.geom_type=='Polygon'] for k,gm in a.geometry.items()}
pts={k:xy(*s.maximum_inscribed_circle(gm,tolerance=1200).coords[0]) for k,gm in a.geometry.items()}
dots=sorted([(*xy(p.x,p.y),teal if t=='DEVLET' else orange if t.startswith('VAKIF') else gray) for p,t in zip(o.representative_point(),o.tur)])
def mapimg(j,key):
 im=Image.new('RGB',(1150,510),bg);d=ImageDraw.Draw(im)
 for k,parts in polys.items():
  val=a.loc[k,key]
  if math.isnan(val) or (key=='km2' and not a.loc[k,'osm']):c=gray
  elif j in [9,10]:c=['#A24420','#EDAC70','#E1D8F8','#51BBAF','#00695F'][sum(val>=v for v in [.5,1,1.000001,2])]
  else:c=colors[round(5*(val/a[key].max())**.46)]
  for poly in parts:d.polygon(poly,c,'white')
 return im
def init(j):
 global D,base,mp,key,sx,mx,front
 if j==3:
  base=Image.open('Lila/Sayfa_03.png').convert('RGB');return
 chapter,title,sub,key,leg,example,formula,note,source=scenes[j-1]
 base=Image.new('RGB',(1920,1080),bg);D=ImageDraw.Draw(base)
 mx,sx=(706,55) if j in [2,5,7,10] else (50,1235)
 mp=mapimg(j,key)
 txt(58,38,'TÜRKİYE   /   YÜKSEKÖĞRETİM MEKÂNSAL ATLASI',21,teal,True)
 txt(1860,38,chapter+'     '+f'{j:02} / 11',23,purple,True,600,'rt')
 txt(55,87,title,54,ink,True);txt(58,167,sub,29,mut)
 for i in range(11):box(58+i*164,224,155,5,teal if i<j else '#DAD0EF',2)
 box(sx,258,623,508,'#EDE6FB',30)
 txt(mx+10,250,'↑ K',20,mut,True);D.line((mx+20,718,mx+20+200000*sc,718),ink,3);txt(mx+20,727,'≈ 200 km',17)
 txt(60,785,leg,24,mut,True,1790)
 box(55,834,1806,166,'#E1F2F0')
 txt(82,854,example,24,teal,True)
 txt(82,897,formula,33,ink,True,1740)
 txt(82,953,note,25,mut,False,1730)
 txt(60,1027,source,20,mut,False,1390);txt(1860,1027,'© OpenStreetMap katkıcıları',19,mut,False,400,'rt')
def frame(j,t):
 global D
 im=base.copy();D=ImageDraw.Draw(im)
 if j==3:
  if t<2:
   for x,y,c in dots:
    if x>1150*ease(t/2):continue
    X=60+x*.78;Y=350+y*.78
    if abs(x-1150*ease(t/2))<60:D.ellipse((X-4,Y-4,X+4,Y+4),outline=teal)
  return im
 v=ease(t/1.65);w=round(1150*v)
 if w:
  x=1150-w if j%2==0 else 0
  im.paste(mp.crop((x,0,x+w,510)),(mx+x,252))
  if v<1:D.line((mx+(x if x else w),267,mx+(x if x else w),731),teal,3)
 D.line((mx+20,718,mx+20+200000*sc,718),ink,3);txt(mx+20,727,'≈ 200 km',17);txt(mx+10,250,'↑ K',20,mut,True)
 if j==2:
  for x,y,c in dots[:int(len(dots)*ease((t-1)/3))]:
   X=mx+x;Y=y+252;D.ellipse((X-4,Y-4,X+4,Y+4),c,'white')
 elif j==1:
  for k,(x,y) in pts.items():
   r=a.loc[k];rad=round(4.5*math.sqrt(r.kurum)*ease((t-1-x/900)/1.2))
   if rad<1:continue
   X=mx+x;Y=y+252;start=-90
   for val,c in zip([r.devlet,r.vakif,r.myo],[teal,orange,pink]):
    if val:D.pieslice((X-rad,Y-rad,X+rad,Y+rad),start,start+360*val/r.kurum,c);start+=360*val/r.kurum
 else:
  for h,k in enumerate(cities if j in [6,9,10] else ['Kırıkkale'] if j==11 else ['Ankara']):
   f=ease((t-1.5-h*.45)/.85)
   if f==0:continue
   x,y=pts[k];x+=mx;y+=252;radius=(math.sqrt(a.loc[k,'kurum'])*4 if j==6 else 10)
   R=radius+40*(1-f);D.ellipse((x-R,y-R,x+R,y+R),outline='white',width=4)
   end=x+radius+28;D.line((x+radius,y,end,y-25*f),ink,2)
   if f>.8:
    lab=k+('  '+fmt(a.loc[k,key],2) if j in [9,10] else '')
    width=font(21,True).getlength(lab)+25
    box(end-3,y-45,width,37,ink,10);txt(end+9,y-38,lab,21,'white',True)
 X=sx+32
 def header(tit,number):
  txt(X,290,tit,22,teal,True,552);txt(X,338,number,48,ink,True,553)
 def bars(labels,values,cl,n=0,unit='',y=426,step=89):
  for h,(lab,val) in enumerate(zip(labels,values)):
   f=ease((t-1.3-h*.48)/1.45);Y=y+h*step
   txt(X,Y,lab,25,ink,True,305);txt(X+552,Y,fmt(val*f,n)+unit,26,ink,True,240,'rt')
   box(X,Y+40,550,12,'#D7CCEE',6)
   if f:box(X,Y+40,max(2,550*f*val/max(values)),12,cl[h],6)
 num=ease(t/2)
 if j==1:
  header('TÜRKİYE GENELİ',fmt(206*num)+' kurum')
  bars(['Devlet','Vakıf','Bağımsız vakıf MYO'],[127,75,4],[teal,orange,pink])
  txt(X,708,'Pasta dilimleri kurum türlerinin payını gösterir.',22,mut,False,552)
 if j==2:
  header('HARİTADAKİ NOKTALAR',fmt(868*ease((t-1)/3))+' kayıt')
  for h,(c,l) in enumerate([(teal,'Devlet üniversitesi'),(orange,'Vakıf üniversitesi veya vakıf MYO'),(gray,'Kurum atanmamış')]):
   y=436+62*h;D.ellipse((X,y,X+25,y+25),c);txt(X+44,y,l,25,ink,True)
  txt(X,640,'Bir kurum için üç ayrı kayıt örneği',23,mut)
  txt(X,691,'Kampüs   +   Fakülte   +   Ek bina',29,purple,True)
 if j==4:
  header('ÇAKIŞAN ARAZİLER  /  TEMSİLÎ','6 km²  +  4 km²')
  f=ease((t-1)/2.5);x=X+300-100*f
  box(X+20,438,280,156,'#A68AD8',18);box(x,438,188,156,'#63C5B4',18)
  if f>.05:box(x,438,100*f,156,'#492978',6)
  txt(X+62,499,'A',32,'white',True);txt(x+133,499,'B',32,ink,True)
  if f>.9:txt(x+17,500,'2 km²',23,'white',True)
  txt(X,632,'Koyu mor kesişim yalnız bir kez eklenir.',25,mut,False,550)
  txt(X,690,'Birleşim alanı   '+fmt(10-2*f,1)+' km²',31,teal,True)
 if j==5:
  header('TÜRKİYE  /  GENEL KONTENJAN','Doluluk  %'+fmt(94.55*num,2))
  cx=X+122;cy=543;rect=(cx-105,cy-105,cx+105,cy+105)
  D.ellipse(rect,outline='#D5C8F0',width=24);D.arc(rect,-90,-90+340.38*ease((t-.7)/2.8),teal,width=24)
  txt(cx,cy-15,'%'+fmt(94.55*ease((t-.7)/2.8),2),29,ink,True,180,'mt')
  for h,(label,vv) in enumerate([('Kontenjan','661.681'),('Yerleşen','625.620')]):
   txt(X+275,458+h*98,label,23,mut);txt(X+275,493+h*98,vv,32,teal,True)
  txt(X,704,'Yerleşen ÷ kontenjan × 100',25,ink,True)
 if j==6:
  txt(X,292,'MERKEZ SAYISI',22,purple,True);bars(cities,[58,22,10],[purple]*3,y=334,step=59)
  txt(X,528,'HARİTALANAN ARAZİ',22,teal,True);bars(cities,[12.91,31.65,7.21],[teal]*3,2,' km²',571,58)
 if j==7:
  header('ANKARA  /  YAŞ GRUPLARI','15–24 yaş  •  861.983')
  f=ease((t-1)/2);box(X,447,550,65,teal,10);box(X,447+44*f,157,65,orange,10)
  txt(X+27,469+44*f,'15–17',23,'white',True);txt(X+310,469,'18–24',23,'white',True)
  txt(X,596,'Çıkarılan yaş grubu   −245.609',26,orange,True)
  txt(X,667,fmt(861983-245609*f)+' genç kalır',34,teal,True)
 if j==8:
  header('TÜRKİYE ORTALAMASI',fmt(26.97*num,2)+' m² / genç')
  bars(cities,[7.76,51.35,17.77],[purple,teal,purple],2,' m²')
  txt(X,711,'En uzun çubuk Ankara’ya ait.',22,mut)
 if j in [9,10]:
  header('TÜRKİYE ORANI  =  1','18–24 yaş' if j==9 else '18 yaş ve üzeri')
  mid=X+272
  for h,k in enumerate(cities):
   val=a.loc[k,key];Y=425+h*82;f=ease((t-1.2-h*.4)/1.65)
   txt(X,Y,k,23,ink,True);txt(X+545,Y,fmt(val,2),24,ink,True,130,'rt')
   end=mid+(val-1)*253*f
   D.line((X,Y+44,X+544,Y+44),'#D8CDEB',4);D.line((mid,Y+44,end,Y+44),teal if val>1 else orange,13)
   D.line((mid,Y+29,mid,Y+58),ink,3)
  txt(X,689,'1’in altında',22,orange,True);txt(mid,688,'1',23,ink,True,45,'mt');txt(X+545,689,'1’in üzerinde',22,teal,True,180,'rt')
  txt(X,729,'Daha koyu ton, 1’den daha fazla uzaklık demek.',19,mut,False,550)
 if j==11:
  header('TÜRKİYE TOPLAMI  /  İLK ÜÇ İL AŞAĞIDA',fmt(6301434*num)+' kayıt')
  bars(['Eskişehir','İstanbul','Erzurum'],[1414508,1399508,497246],[purple]*3)
  txt(X,707,'Türkiye toplamı tüm illeri kapsar.',21,mut)
 if t<5.6:
  x=round(55+1807*ease((t-3.45)/2.15));D.rectangle((x,832,1864,1003),bg)
  if x>55:D.line((x,850,x,985),teal,4)
 return im
if __name__=='__main__':
 for j in range(1,12):
  init(j);frame(j,6).save(P/f'{j:02}.png')
 grid=Image.new('RGB',(1200,1350),bg)
 for j in range(1,12):grid.paste(Image.open(P/f'{j:02}.png').resize((400,225)),(((j-1)%3)*400,((j-1)//3)*225))
 grid.crop((0,0,1200,900)).save(P/'Kontrol.jpg',quality=92)


