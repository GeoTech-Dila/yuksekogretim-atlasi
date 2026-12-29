import openpyxl
records=[]
for j in range(2):
 a=openpyxl.load_workbook(R/f'tab{j}.xlsx',read_only=True).active
 for x in a.iter_rows(min_row=4,values_only=True):
  if not x[0]:continue
  t=norm(' '.join(map(str,x[2:5])))
  scope='örgün aday'
  if x[1] not in ['VAKIF','DEVLET'] or re.search('kktc|kibris|bak[uü]|tas[k]ent|saraybosna|prizren|hama |halep',t):scope='yurt dışı'
  elif 'acikogretim' in t or 'acik ogretim' in t or 'uzaktan' in t:scope='açık/uzaktan'
  records.append([j+3,*x[:5],scope,*[pd.to_numeric(i,errors='coerce') for i in x[6:8]]])
p=pd.DataFrame(records,columns='tablo program tur ad birim bolum kapsam genel yerlesen'.split())
p['merkez']=p.ad.map(lambda a:dict(zip(u.name,u.merkez)).get(a.split(' (')[0]))
p['program_ili']=None
csv(p,'yks_2025')
q=p[p.kapsam=='örgün aday']
print(q[q.merkez.isna()].ad.unique()[:10],q[['genel','yerlesen']].isna().sum(),q.program.duplicated().sum())
q=q.dropna(subset=['genel','yerlesen'])
stats=q.groupby('merkez')[['genel','yerlesen']].sum()
il['merkez_genel']=il.name.map(stats.genel)
il['merkez_yerlesen']=il.name.map(stats.yerlesen)
il['merkez_doluluk']=il.merkez_yerlesen/il.merkez_genel.where(il.merkez_genel>0)
print(q[['genel','yerlesen']].sum(),len(q))

