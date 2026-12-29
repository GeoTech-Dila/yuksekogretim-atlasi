from pathlib import Path
import json,hashlib,re,unicodedata,sys
import pandas as pd, geopandas as g, shapely as s
from rapidfuzz import process,fuzz
from collections import defaultdict
R=Path("raw")
def read(n):return json.loads((R/n).read_bytes())
def norm(a):
 return ' '.join(re.findall('[a-z0-9]+',unicodedata.normalize('NFKD',str(a).lower().replace('ı','i')).encode('ascii','ignore').decode()))
def csv(a,n):a.to_csv(n+'.csv',index=False,encoding='utf-8-sig',na_rep='NA')
crs='+proj=laea +lat_0=39 +lon_0=35 +ellps=WGS84 +units=m'
il=g.read_file(R/'il.json')
print(il.crs,il.is_valid.sum())
assert il.crs.to_epsg()==4326 and il.name.nunique()==len(il)==81
il['name']=il.name.replace('Afyon','Afyonkarahisar')
il=il.to_crs(crs)
il.geometry=il.make_valid()
cities={norm(x):x for x in il.name}
u=pd.DataFrame(read('university.json').values())
y={x['universiteAdi'].split(' (')[0]:x for x in read('list.json')}
u['yok_id']=u.name.map(lambda x:y.get(x,{}).get('universiteId')).astype('Int64')
u['durum']=u.yok_id.map(lambda x:'ad eşleşti' if pd.notna(x) else 'incele')
u['merkez']=u.city.map(lambda x:cities.get(norm(x)))
u.loc[u.code.str.startswith(('baskent-univ','ankara-sosyal')),'merkez']='Ankara'
u.loc[u.code=='saglik-bilimleri-universitesi','merkez']='İstanbul'
u['type']=u.type.str.split().str.join(' ')
aliases={'orta-dogu-teknik-universitesi':'ODTÜ','istanbul-teknik-universitesi':'İTÜ','yildiz-teknik-universitesi':'YTÜ','bogazici-universitesi':'Boğaziçi University'}
u['alias']=u.code.map(aliases)
u['kaynak']='UniTürkiye'
assert u.code.is_unique and u.merkez.notna().all()
csv(u,'kurum')
csv(pd.DataFrame([v for k,v in y.items() if k not in set(u.name)]),'yok_fark')
for t,k in zip(['DEVLET','VAKIF','VAKIF MYO'],['devlet','vakif','myo']):
 il[k]=il.name.map(u[u.type==t].merkez.value_counts()).fillna(0).astype(int)
il['kurum']=il.devlet+il.vakif+il.myo
assert il.kurum.sum()==len(u)
names={norm(r['name']):r.code for _,r in u.iterrows()}
names.update({norm(v):k for k,v in aliases.items() if k in set(u.code)})
types=dict(zip(u.code,u.type))
src='tr.json' if (R/'tr.json').exists() and (R/'tr.json').stat().st_size>500000 else 'overpass.kumi.systems.json'
osm=read(src)
assert 'remark' not in osm
# Kırıkkale Üniversitesi kampüsü OSM'de amenity=college etiketli. university sorgusu bu yüzden getirmedi, kayıt ayrı eklenir.
ek=read('kirikkale.json')['elements']
assert not {(a['type'],a['id']) for a in ek}&{(a['type'],a['id']) for a in osm['elements']}
osm['elements']+=ek
# Sadeleştirilmiş il sınırı kampüsü Ankara'ya düşürüyor. İli kaynak dosyadaki adresten alınır.
sabit={a['type']+'/'+str(a['id']):a['il'] for a in ek}
assert set(sabit.values())<=set(il.name)
def xy(a):return [(p['lon'],p['lat']) for p in a['geometry']]
def geom(a):
 if a['type']=='node':return s.Point(a['lon'],a['lat'])
 if a['type']=='way':
  p=xy(a)
  return s.Polygon(p) if p[0]==p[-1] else s.LineString(p)
 def rings(inner):return s.build_area(s.union_all([s.LineString(xy(m)) for m in a['members'] if 'geometry' in m and (m['role']=='inner')==inner]))
 return rings(False).difference(rings(True))
rows=[]
for a in osm['elements']:
 t=a['tags']; z=geom(a)
 if z.is_empty:continue
 label=' | '.join(t.get(k,'') for k in ['name','name:tr','alt_name','operator','short_name','brand'])
 h=' '+norm(label)+' '
 matches={v for k,v in names.items() if ' '+k+' ' in h}
 code=next(iter(matches)) if len(matches)==1 else None
 near=process.extractOne(norm(t.get('name','')),names.keys(),scorer=fuzz.ratio) if t.get('name') else None
 sub=bool(t.get('building') or re.search('fakulte|yurdu|rektorluk|yurt binasi|hastane|enstitu|bolumu',norm(t.get('name',''))))
 rows.append(dict(osm=a['type']+'/'+str(a['id']),ad=t.get('name'),operator=t.get('operator'),wiki=t.get('wikidata'),kod=code,aday=names[near[0]] if near else None,puan=round(near[1],1) if near else None,gerekce='tek ad veya alias' if code else 'çoklu' if matches else 'kesin ad yok',alt_birim=sub,gecerli=z.is_valid,geometry=z))
o=g.GeoDataFrame(rows,crs=4326).to_crs(crs)
o.geometry=o.make_valid()
o['pt']=o.representative_point()
o['kampus_il']=o.pt.map(lambda p:next(iter(il.name.iloc[il.sindex.query(p,predicate='intersects')]),None))
o['kampus_il']=o.osm.map(sabit).fillna(o.kampus_il)
print(src,len(o),o.kampus_il.isna().sum())
if src!='tr.json':o=o[o.kampus_il.notna()].copy()
wk=o.dropna(subset=['wiki','kod']).groupby('wiki').kod.agg(set)
for i,r in o[o.kod.isna() & o.wiki.isin(wk.index)].iterrows():
 if len(wk[r.wiki])==1:o.loc[i,['kod','gerekce']]=[next(iter(wk[r.wiki])),'aynı Wikidata']
o['tur']=o.kod.map(types).fillna('Belirsiz')
o['merkez']=o.kod.map(dict(zip(u.code,u.merkez)))
o['guven']=o.kod.map(lambda x:'yüksek' if pd.notna(x) else 'incele')
o['alan_adayi']=(o.area>0)&~o.alt_birim
o['ham_m2']=o.area
exec(Path('yks.py').read_text(encoding='utf8'))
exec(Path('incele.py').read_text(encoding='utf8'))
assert o.osm.is_unique
csv(o.drop(columns=['pt','geometry']),'osm')
o.drop(columns='pt').to_crs(4326).to_file('osm.geojson',driver='GeoJSON')
il['osm']=il.name.map(o.kampus_il.value_counts()).fillna(0).astype(int)
b=o[o.alan_adayi]
for i,r in il.iterrows():
 f=b.iloc[b.sindex.query(r.geometry,predicate='intersects')]
 f=f[~f.osm.isin(sabit)]
 e=b[b.osm.map(sabit)==r['name']]
 d,v,unknown=[s.union_all(f.geometry[mask]).intersection(r.geometry) for mask in [f.tur=='DEVLET',f.tur.str.startswith('VAKIF'),f.tur=='Belirsiz']]
 if len(e):
  d,v,unknown=[z.union(s.union_all(e.geometry[mask])) for z,mask in [(d,e.tur=='DEVLET'),(v,e.tur.str.startswith('VAKIF')),(unknown,e.tur=='Belirsiz')]]
 allz=d.union(v).union(unknown)
 for k,z in zip(['dev_m2','vak_m2','bel_m2','ortak_m2','alan_m2'],[d-v,v-d,unknown-d-v,d.intersection(v),allz]):il.loc[i,k]=z.area
 il.loc[i,'tekrar_m2']=max(0,f.geometry.intersection(r.geometry).area.sum()+e.area.sum()-allz.area)
il['km2']=il.alan_m2/1e6
assert (il.alan_m2-il[['dev_m2','vak_m2','bel_m2','ortak_m2']].sum(axis=1)).abs().max()<.1
assert abs(il.km2.sum()*1e6-il.alan_m2.sum())<.01
for k in 'n18plus n18_24 kontenjan yerlesen doluluk kayitli yks_basvuru tercih m2_genc m2_ogrenci endeks'.split():il[k]=float('nan')

if Path('oran.py').exists():exec(Path('oran.py').read_text(encoding='utf8'))
csv(il.drop(columns='geometry'),'iller')
il.to_crs(4326).to_file('iller.geojson',driver='GeoJSON')
print(il.nlargest(4,'kurum')[['name','kurum','osm','km2']],il.km2.sum(),o.kod.count(),len(b))
for n,f in [('kurum',u),('osm',o),('iller',il)]:
 csv(pd.DataFrame(dict(alan=f.columns,tip=f.dtypes.astype(str),eksik=f.isna().sum())),'qa_'+n)
Path('QA.txt').write_text(f"""81 il • EPSG:4326 → {crs}
UniTürkiye {len(u)} • YÖK ad karşılığı {u.yok_id.count()} • kod tekrarları {u.code.duplicated().sum()}
OSM {src} {osm['osm3s']['timestamp_osm_base']} • gelen {len(osm['elements'])} • kullanılan {len(o)} • ilk geometrisi geçersiz {(~o.gecerli).sum()} • il atanamayan {o.kampus_il.isna().sum()}
Kurum bağlantısı {o.kod.count()} • atanmayan {o.kod.isna().sum()} • alan adayı {len(b)}
Kırpılmış birleşim {il.km2.sum():.3f} km² • mükerrer {il.tekrar_m2.sum():.1f} m² • devlet/vakıf kesişimi {il.ortak_m2.sum():.1f} m²
Kurum toplamı, benzersiz kodlar, alan bileşenleri ve m²/km² kontrolleri geçti.""",encoding='utf8')
