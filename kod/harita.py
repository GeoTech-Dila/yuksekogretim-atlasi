from pathlib import Path
import geopandas as g
import json,html
a=g.read_file('iller.geojson').to_crs('+proj=laea +lat_0=39 +lon_0=35 +ellps=WGS84 +units=m')
x,y,X,Y=a.total_bounds
f=1160/(X-x)
paths=''
for i,r in a.iterrows():
 d=''.join('M'+'L'.join(f'{20+(u-x)*f:.1f},{20+(Y-v)*f:.1f}' for u,v in poly.exterior.coords)+'Z' for poly in r.geometry.simplify(650).geoms if hasattr(poly,'exterior')) if hasattr(r.geometry.simplify(650),'geoms') else 'M'+'L'.join(f'{20+(u-x)*f:.1f},{20+(Y-v)*f:.1f}' for u,v in r.geometry.simplify(650).exterior.coords)+'Z'
 paths+=f'<path d="{d}" data-i="{i}" tabindex="0" aria-label="{html.escape(r["name"])}"/>'
data=a.drop(columns='geometry').to_json(orient='records',force_ascii=False)
Path('Harita.html').write_text("""<!doctype html><html lang=tr><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Türkiye • Arazi ve nüfus</title>
<style>body{background:#0a1024;color:#eff5ff;font:16px Segoe UI,sans-serif;margin:3vw auto;width:94vw;max-width:1480px}small{color:#56ded3;letter-spacing:2px}h1{font-size:clamp(23px,3vw,46px);margin:10px 0 22px}select{font:inherit;background:#1a2949;color:white;padding:10px;border-radius:8px;border:1px solid #536486;margin:4px}main{display:grid;grid-template-columns:4fr 1fr;align-items:center}svg{width:100%}path{stroke:#acc2da;stroke-width:.65;cursor:pointer}path.sel,path:focus{stroke:white;stroke-width:3;outline:none}article{background:#161f3c;border-radius:20px;padding:20px}b{color:#60e7d5;float:right}h2{margin:0 0 20px}p{line-height:1.6;color:#bdcbe1}i{display:inline-block;width:18px;height:13px;margin:0 6px 0 16px}@media(max-width:850px){main{display:block}}</style>
<small>YÜKSEKÖĞRETİM  /  81 İL</small><h1>Arazi ve nüfus dağılımı</h1>
<select id=k aria-label=Gösterge></select><select id=c aria-label=İl></select>
<main><svg viewBox="0 0 1200 560">"""+paths+"""</svg><article></article></main><div id=l></div>
<p><a style="color:#56ded3" href="https://geotech-dila.github.io/yuksekogretim-atlasi/haritalar/kirikkale.png">Kırıkkale neden gri? Açıklama paftası ↗</a></p><p id=note></p><p>© OpenStreetMap katkıcıları 2026 · TÜİK 2025 · YÖK / Ünistatistik 2025–26 · UniTürkiye<br>Genelleştirilmiş sınırlar. Alanlar kampüs adayı poligonların birleşimidir. Açık öğretim merkez ilde sayılır.</p>
<script>const a="""+data+""", opt={endeks:'18–24 pay endeksi',endeks18:'18+ pay endeksi',m2_genc:'m² / genç',m2_yetiskin:'m² / yetişkin',n18_24:'18–24 nüfusu',n18plus:'18+ nüfusu',kayitli:'Kayıtlı öğrenci',km2:'Arazi (km²)',kurum:'Kurum merkezi'},paths=[...document.querySelectorAll('path')],k=document.querySelector('#k'),c=document.querySelector('#c'),fmt=n=>n==null?'—':n.toLocaleString('tr-TR',{maximumFractionDigits:2});
for(let t in opt)k.add(new Option(opt[t],t));a.forEach((r,i)=>{c.add(new Option(r.name,i));paths[i].onclick=paths[i].onfocus=paths[i].onmouseenter=()=>{c.value=i;show()}});c.value=a.findIndex(r=>r.name=='Ankara');
function show(){let r=a[c.value];paths.forEach((p,i)=>p.classList.toggle('sel',i==c.value));document.querySelector('article').innerHTML='<h2>'+r.name+'</h2>'+(r.name==='Kırıkkale'?'<p><strong>Kırıkkale Üniversitesi</strong> ildeki devlet üniversitesidir. OSM sorgusunda kayıt bulunamadığı için alan ve endeksler hesaplanamadı.</p>':'')+Object.keys(opt).map(t=>'<p>'+opt[t]+' <b>'+fmt(t=='km2'&&!r.osm?null:r[t])+'</b></p>').join('')}
function paint(){let t=k.value,e=t.startsWith('endeks'),m=Math.max(...a.map(r=>r[t])),cols=e?['#ac5250','#e69462','#635999','#258889','#4ce3ce']:['#26335b','#424c83','#6158ad','#8374d2','#baabff'],labels=e?['< 0,5','0,5 – < 1','1','> 1 – < 2','≥ 2']:cols.map((_,i)=>'≥ '+fmt(m*(i/5)**2));paths.forEach((p,i)=>{let v=a[i][t];p.style.fill=v==null||t=='km2'&&!a[i].osm?'#707682':cols[e?(v<.5?0:v<1?1:v==1?2:v<2?3:4):Math.min(4,Math.floor(5*Math.sqrt(v/m)))]});document.querySelector('#l').innerHTML=labels.concat('Veri yok').map((x,i)=>'<i style="background:'+(cols[i]||'#707682')+'"></i>'+x).join('');document.querySelector('#note').textContent=e?'1 = ulusal oran. Arazi payı ilgili nüfus payına bölünür. Endeks yeterlilik ölçütü değildir.':'Kırıkkale Üniversitesi var. Kullandığımız OSM sorgusunda il için kayıt bulunmadığından arazi ve oranlar gösterilmez.';show()}c.onchange=show;k.onchange=paint;paint()</script></html>""",encoding='utf8')

