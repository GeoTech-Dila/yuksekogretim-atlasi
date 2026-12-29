n=pd.read_csv(R/'nufus.csv')
assert len(n)==82 and n.il.is_unique and (n.iloc[1:,1:].sum()==n.iloc[0,1:]).all()
n=n.iloc[1:].set_index('il')
st=pd.read_csv(R/'ogrenci.csv').set_index('il').kayitli.to_dict()
print('Fark',set(il.name)-set(st),set(il.name)-set(n.index))
assert len(st)==81 and sum(st.values())==2532769+3348536+330464+89665
il['kayitli']=il.name.map(st)
for k in n.columns:il[k]=il.name.map(n[k])
il['n18plus']=il.toplam-il.cocuk
il['n18_24']=il.n15_24-il.n15_17
assert il.n18plus.sum()==64716238 and il.n18_24.sum()==8863141 and il.kayitli.notna().all()
il['kapsam']=il.osm.map(lambda x:'OSM var' if x else 'OSM yok')
for k,unit,E in [('n18_24','m2_genc','endeks'),('n18plus','m2_yetiskin','endeks18')]:
 il[unit]=il.alan_m2/il[k].where(il[k]>0)
 il[E]=il[unit]/(il.alan_m2.sum()/il[k].sum())
 assert abs((il[E]*il[k]).sum()/il[k].sum()-1)<1e-8
 il.loc[il.osm==0,[unit,E]]=float('nan')
print(il.nlargest(3,'kurum')[['name','n18_24','n18plus','m2_genc','endeks','endeks18']])
print(il.nlargest(3,'endeks')[['name','endeks']],il.alan_m2.sum()/8863141)
csv(pd.DataFrame([['TYT başvuru',2560649],['Yerleştirme puanı hesaplanan',2310599],['Yerleştirmeye başvuran',1412734],['Devlet ve vakıf örgün kontenjanı',694811],['Devlet ve vakıf örgün yerleşen',647334]],columns=['ÖSYM 2025 Türkiye','sayi']),'ulusal')

