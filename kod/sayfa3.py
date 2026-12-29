from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess
root=Path('Lila')
old=Image.open(root/'pafta3.png')
im=Image.new('RGB',old.size,'#F7F3FF')
im.paste(old.crop((0,0,1920,166)))
d=ImageDraw.Draw(im)
ink='#251C40';purple='#54436D';teal='#007E76'
def txt(x,y,v,z=28,b=False,c=ink,right=None):
 f=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib' if b else 'segoeui')+'.ttf',z)
 assert x+d.textlength(v,font=f)<=(right or 1880),v
 d.text((x,y),v,font=f,fill=c,anchor='lt')
txt(60,185,'Örneğin tek bir üniversitenin merkez kampüsü, tıp fakültesi, mühendislik fakültesi ve farklı ilçelerdeki meslek',32)
txt(60,230,'yüksekokulları haritada ayrı ayrı kayıtlı olabiliyor.',32)
txt(60,292,'Türkiye genelinde OpenStreetMap üzerinden 868 kayıt elde ettik.',32,True,teal)
im.paste(old.crop((40,250,1410,840)).resize((920,396),Image.Resampling.LANCZOS),(48,351))
# Altlık görselinde olmayan Kırıkkale Üniversitesi kampüsü (way/258632182)
d.ellipse((413,504,421,512),fill='#007E76',outline='white')
d.rounded_rectangle((990,352,1860,741),24,'#EDE5FC')
for i,(a,b) in enumerate([('İnceleme sonucu','Kayıt sayısı'),('İlk aşamada eşleştirilen','534'),('İkinci incelemede eşleşme önerilen','256'),('Hangi kuruma ait olduğu belirlenemeyen','48'),('Kapsam dışında kalan','30'),('Toplam','868')]):
 y=376+64*i
 txt(1015,y,a,28,i in [0,5],teal if i in [0,5] else ink,1660)
 txt(1670 if not i else 1740,y,b,28,True,teal if i in [0,5] else ink)
 if i<5:d.line((1016,y+43,1830,y+43),'#D2C3E9',2)
txt(60,763,'Haritadaki renkler ise şöyle:',27,True)
for x,y,col,a,v in [(60,818,'#007E76','Turkuaz:','Devlet üniversitelerine ait olduğu değerlendirilen yerler.'),(60,872,'#CB570C','Turuncu:',"Vakıf üniversiteleri ve vakıf MYO'ları."),(990,818,'#636579','Gri:','Eşleştirilemeyen veya kapsam dışı yerler.'),(990,872,'#9277D1','Mor tonları:','İldeki OSM kayıt sayısının yoğunluğu.')]:
 d.ellipse((x,y,x+23,y+23),col)
 txt(x+36,y,a,26,True)
 txt(x+46+int(d.textlength(a,font=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',26))),y,v,26,right=980 if x==60 else 1860)
d.rounded_rectangle((55,925,1860,1005),18,'#E3F3F2')
txt(76,949,'790 üniversite olduğu anlamına gelmiyor.',28,True,teal,650)
txt(650,949,'790 mekânsal kaydın bir yükseköğretim kurumuyla ilişkilendirildiği anlamına geliyor.',28)
txt(60,1030,'OSM × UniTürkiye   /   Otomatik eşleşmeler saha teyidi içermez',20,False,purple)
txt(1540,1030,'© OpenStreetMap katkıcıları',20,False,purple)
im.save(root/'Sayfa_03.png')
im.resize((960,540)).save(root/'kontrol3.png')

