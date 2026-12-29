orig=pd.read_csv(R/'baslangic.csv').query("kod.isna()",engine="python").osm.tolist()
assert len(orig)==334 and set(orig)==set(o[o.kod.isna()].osm)
refs={v.replace('-universitesi',''):v for v in types}
manual={}
for line in """istanbul-cerrahpasa 5 50 133 135 259 260 317
giresun 7 8 9 134 163 181 185
bahcesehir 23 97
artvin-coruh 24 25 285
pamukkale 29 96
ondokuz-mayis 43 146 191 204 224
istanbul-medipol 45 189 228
bezm-i-alem-vakif 47
istanbul 48 49 119 123 173
istanbul-topkapi 51
istanbul-nisantasi 63
ihsan-dogramaci-bilkent 65 66
bursa-uludag 67 186 190 192 195 294 301
hacettepe 68
zonguldak-bulent-ecevit 73 223 292 293
kutahya-dumlupinar 38 80 82 142 166 183 288 302 332
kirklareli 86 87
bolu-abant-izzet-baysal 91 126 141 290 298
bandirma-onyedi-eylul 92 196
nevsehir-haci-bektas-veli 101
aydin-adnan-menderes 120 127 140 143 144 145 221 230 242 318 333
mugla-sitki-kocman 121 281
van-yuzuncu-yil 122
burdur-mehmet-akif-ersoy 124 125 310
tekirdag-namik-kemal 128 175 212 240 315
istanbul-okan 129 149
istanbul-bilgi 130
istanbul-beykent 131 132 248 249 250 280
erzincan-binali-yildirim 136
mardin-artuklu 139
afyon-kocatepe 148 176
adiyaman 150 157
acibadem-mehmet-ali-aydinlar 151
ankara-haci-bayram-veli 154
necmettin-erbakan 74 156
turk-hava-kurumu 162
nigde-omer-halisdemir 167 168
istanbul-medeniyet 172
mersin 174
hatay-mustafa-kemal 188
ankara-muzik-ve-guzel-sanatlar 197
canakkale-onsekiz-mart 42 198 235 278
karadeniz-teknik 200 209 261
manisa-celal-bayar 201 244 246
adana-alparslan-turkes-bilim-ve-teknoloji 211
afyonkarahisar-saglik-bilimleri 217
karabuk 218
amasya 219
kilis-7-aralik 226
cankiri-karatekin 227
tokat-gaziosmanpasa 231 254 330
osmaniye-korkut-ata 233
istanbul-gedik 234 239
agri-ibrahim-cecen 241 268
ibn-haldun 245
yalova 251
hitit 256 313
istanbul-29-mayis 257
istanbul-gelisim 258
istanbul-sabahattin-zaim 262
kahramanmaras-istiklal 263
cukurova 266
eskisehir-osmangazi 269
izmir-bakircay 274
akdeniz 279 321
balikesir 287 300 303 304
selcuk 289
sivas-cumhuriyet 305
sakarya-uygulamali-bilimler 306 319
usak 307
bilecik-seyh-edebali 309
isparta-uygulamali-bilimler 320 322 323 325
kocaeli 324
ankara-yildirim-beyazit 326 329
kastamonu 327
izmir-tinaztepe 328
kapadokya 331""".splitlines():
 k,*ns=line.split()
 for ix in ns:manual[int(ix)]=refs[k]
programs=defaultdict(set)
for row in p.itertuples():
 if row.kapsam=='örgün aday':programs[norm(row.birim)].add(row.ad.split(' (')[0])
camp=o[o.kod.notna() & ~o.alt_birim & (o.area>10000)].copy()
o['inceleme']='ilk eşleşme'
o['no']=-1
o['cevre']=''
o['mesafe_m']=float('nan')
o['birim_kaniti']=''
for h,idx in enumerate(o.index[o.kod.isna()]):
 r=o.loc[idx];assert orig[h]==r.osm
 label=norm(r.ad); key=label.replace('yuksek okulu','yuksekokulu').replace('m y o','meslek yuksekokulu').replace('myo','meslek yuksekokulu')
 proof=programs.get(key,set())
 dst=camp.distance(r.pt);nearest=camp.loc[dst.idxmin()]
 inside=set(camp[dst==0].kod)
 o.loc[idx,['no','cevre','mesafe_m','birim_kaniti']]=[h,nearest.kod,round(dst.min(),1),' | '.join(sorted(proof))]
 k=None;why='yetersiz kanıt';conf='açık'
 if re.search('polis|milli savunma|turk japon|turkiye uluslararasi islam|ruhban|international academy',label):
  why='envanter dışı kurum';conf='ayrı'
 elif re.search('kyk|yurtlar kurumu|yurdu|koleji|kuran kursu|genclik merkezi|konukevi',label):
  why='kampüs dışı kullanım';conf='ayrı'
 elif h in (187,210,245):
  k=refs[{187:'alanya-alaaddin-keykubat',210:'balikesir',245:'ibn-haldun'}[h]];conf='yüksek';why={187:'https://gazipasamyo.alanya.edu.tr/ogrenci/aday-ogrenci/',210:'https://bubfa.balikesir.edu.tr/genel-bilgiler',245:'https://dilkoyu.ihu.edu.tr/tr/iletisim'}[h]
 elif h in manual:
  k=manual[h];why='ad/kısaltma incelemesi';conf='orta'
  if u.set_index('code').loc[k,'name'] in proof:why='ÖSYM birim adı ve kayıt incelemesi';conf='yüksek'
  elif k in inside:why='ad ve kampüs içinde';conf='yüksek'
  elif k==nearest.kod and dst.min()<300:why='ad ve yakın konum'
  elif r.kampus_il!=u.set_index('code').loc[k,'merkez'] and pd.notna(r.kampus_il):conf='aday';k=None;why='il ayrışması'
 elif h==267:why='kampüs dışı kullanım';conf='ayrı'
 elif len(inside)==1:
  k=next(iter(inside));why='tek kampüs içinde';conf='orta'
 elif len(proof)==1 and len(key.split())>=3:
  a=names.get(norm(next(iter(proof))))
  if a and u.set_index('code').loc[a,'merkez']==r.kampus_il:k=a;why='ÖSYM tek birim ve aynı il';conf='orta'
 o.loc[idx,['inceleme','gerekce','guven']]=[why,why,conf]
 if k:o.loc[idx,'kod']=k
o['kaynak_url']='https://www.openstreetmap.org/'+o.osm
o['alt_birim'] |= o.inceleme.isin(['envanter dışı kurum','kampüs dışı kullanım'])
o['alt_birim'] |= o.ad.fillna('').map(lambda x:bool(re.search(r'\byurt|\bkyk|konukevi|fakulte|bolumu|yemekhane|genclik merkezi|kuran kursu|koleji|polis|rektorluk|hiz binasi|toren alani',norm(x))))
o['tur']=o.kod.map(types).fillna('Belirsiz')
o['merkez']=o.kod.map(dict(zip(u.code,u.merkez)))
o['alan_adayi']=(o.area>0)&~o.alt_birim
csv(o.loc[o.no>=0].drop(columns=['pt','geometry']),'inceleme334')
print(o.inceleme.value_counts())
print(' '.join(str(x.no)+':'+x.cevre[:6]+':'+str(int(x.mesafe_m)) for x in o[o.inceleme=='yetersiz kanıt'].itertuples()))

