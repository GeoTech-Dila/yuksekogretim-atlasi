# Türkiye Yükseköğretim Mekânsal Atlası

[**Videoyu izle ve atlası incele**](https://geotech-dila.github.io/yuksekogretim-atlasi/) · [Orijinal videoyu indir](https://github.com/GeoTech-Dila/yuksekogretim-atlasi/releases/download/v1.0/atlas-orijinal.mp4) · [Portföy](https://geotech-dila.github.io/)

[![Türkiye Yükseköğretim Mekânsal Atlası](kapak.jpg)](https://geotech-dila.github.io/yuksekogretim-atlasi/)

81 ilde kurumların merkezleri, haritalanmış kampüs arazileri ve genç nüfus arasındaki ilişkiyi inceledim. Sayfada veri kaynakları, yöntem, 81 il için nüfus hesaplayıcısı ve indirilebilir CSV bulunuyor. Arazi ve endeks hesapları İstanbul, Ankara, İzmir ve Türkiye örnekleriyle açıklanıyor.

## Kodlar, veriler ve haritalar

[İl seçerek haritayı incele](https://geotech-dila.github.io/yuksekogretim-atlasi/haritalar/) · [11 pafta](haritalar/) · [Veri sözlüğü](veri/README.md)

[![Genç nüfus endeksi](haritalar/09.png)](haritalar/09.png)

| Dizin | İçerik |
| --- | --- |
| [kod](kod/) | Python ile mekânsal analiz, kurum eşleştirme, nüfus, yerleştirme ve harita üretimi |
| [veri/girdiler](veri/girdiler/) | İl sınırları, OSM kesiti, kurum listeleri, ÖSYM tabloları, nüfus ve öğrenci sayıları |
| [veri/sonuclar](veri/sonuclar/) | [81 il](veri/sonuclar/iller.csv), [334 kayıt incelemesi](veri/sonuclar/inceleme334.csv), kurum ve program tabloları, GeoJSON katmanları |
| [denetim](denetim/) | Geometri, toplam ve eksik değer kontrolleri |
| [haritalar](haritalar/) | Etkileşimli harita ve 11 açıklamalı PNG |

## Yeniden üretim

Python 3.11 ile depo kökünde çalıştırın. Girdi bütünlüğü [manifestodaki](veri/manifest.csv) SHA-256 değerleriyle kontrol edilir. Sonuçlar ayrı bir `uretim/` dizinine yazılır.

```sh
python -m pip install -r kod/requirements.txt
python kod/calistir.py
```

Windows ve Segoe UI yazı tipleriyle 11 paftayı da üretmek için `python kod/calistir.py --pafta` komutunu kullanın. Üçüncü sayfa için önceki harita altlığı girdilere dahildir. İsteğe bağlı `--video` seçeneği PATH üzerinde ffmpeg.exe ve ffprobe.exe gerektirir. Bu seçenek analiz paftalarından sessiz animasyon üretir. Web sitesindeki sesli video ayrıca sağlanmıştır.

## Dosyalar

- `index.html` • Etkileşimli analiz sayfası. Depoyu indirip bu dosyayı tarayıcıda açabilirsiniz.
- `atlas.mp4` • Sesli 1080p video. Kırıkkale düzeltmesini içerir.
- `kapak.jpg` • Videodan alınan önizleme.

## Kaynaklar ve kapsam

[UniTürkiye](https://github.com/tuncaydamlar/uniturkiye), [YÖK Atlas](https://yokatlas.yok.gov.tr/), [ÖSYM](https://www.osym.gov.tr/), [TÜİK](https://veriportali.tuik.gov.tr/), [Ünistatistik](https://www.unistatistik.bid/listeler/illere-gore-ogrenci-sayisi), [il geometrileri](https://github.com/cihadturhan/tr-geojson) ve © [OpenStreetMap katkıcıları, ODbL](https://www.openstreetmap.org/copyright).

2025 nüfus verileri ile 2026 OSM kesiti kullanıldı. Alanlar, harita kapsamına bağlı tahminlerdir. Endeks ulusal orana göre karşılaştırma sunar.

Rabia Dila Öztürk
