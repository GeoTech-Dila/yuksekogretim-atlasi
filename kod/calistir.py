"""Atlası kaynak dosyalarına dokunmadan uretim/ altında yeniden üretir."""
from pathlib import Path
import csv, hashlib, shutil, subprocess, sys
root=Path(__file__).resolve().parent.parent
out=root/'uretim'
for name in ['raw','Lila','Anlatimli']:
    (out/name).mkdir(parents=True,exist_ok=True)
with (root/'veri/manifest.csv').open(encoding='utf-8-sig') as f:
    for row in csv.DictReader(f):
        file=root/'veri/girdiler'/row['dosya']
        if hashlib.sha256(file.read_bytes()).hexdigest()!=row['sha256']:
            raise ValueError(f'Girdi değişmiş: {file.name}')
        shutil.copyfile(file,out/'raw'/file.name)
for p in (root/'kod').glob('*.py'):
    shutil.copyfile(p,out/p.name)
def run(name):
    subprocess.run([sys.executable,'-X','utf8',name],cwd=out,check=True)
run('atlas.py')
run('harita.py')
if '--pafta' in sys.argv or '--video' in sys.argv:
    shutil.copyfile(out/'raw/sayfa3_taban.png',out/'Lila/pafta3.png')
    run('sayfa3.py')
    run('anlat.py')
    run('kirikkale.py')
if '--video' in sys.argv:
    run('uret.py')
print('Çıktı klasörü:',out)

