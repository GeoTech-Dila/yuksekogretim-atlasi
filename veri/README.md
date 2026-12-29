# Veri sözlüğü ve yöntem

Girdi dosyaları [girdiler](girdiler/), analiz çıktıları [sonuclar](sonuclar/) ve QA dosyaları [denetim](../denetim/) klasöründedir. [Manifesto](manifest.csv) her dosyanın kaynağını ve sağlama değerini içerir. ogrenci.csv, Ünistatistik sayfasındaki 2025–26 il toplamlarının çıkarılmış kopyasıdır. baslangic.csv ilk turdaki kurum bağlantılarını saklar. Kayıt sırası, inceleme kararlarının kaynak kimlikleriyle eşleşmesi için korunmalıdır.

## Kurumlar
UniTürkiye JSON sürümü 127 devlet, 75 vakıf, 4 bağımsız vakıf MYO içerir. Tarihi belirsiz bu kesit güncel resmî kurum toplamı olarak yorumlanamaz. Kaynaktan alınan XLSX açıldı (başlık dahil 20.105 satır, 7 sütun). Bölüm ili kurum merkezi olarak kullanılamaz. Önceki bozuk kopya mevcut değildi.
YÖK Atlas tercih kılavuzunun üniversiteler uç noktası HTTP 200 ve 228 satır döndürdü. Yurt dışı da dahil. 204 tam ad ortak. Anka Teknoloji Üniversitesi ve İzmir Kavram MYO birebir bulunmadı. YÖK tarafındaki İzmir Konak MYO ve Türk-Japon Bilim ve Teknoloji Üniversitesi ayrı inceleme gerektirir. Eski 208 sayısını açıklayan iki ilave devlet kurumu doğrulanmadı. YÖK listesi kuruluş sicili değildir.
Başkent ve Sağlık Bilimleri için YÖK liste etiketleri Ankara ve İstanbul. Ankara Sosyal Bilimler için Ankara Ulus yerleşkesi esas alındı (https://www.asbu.edu.tr/). Diğer merkezler kaynak beyanıdır. yok_fark.csv yalnızca YÖK tarafında kalan adları içerir.

## Mekân
© OpenStreetMap katkıcıları, ODbL https://www.openstreetmap.org/copyright
Overpass sorgusu `[out:json][timeout:150];area["ISO3166-1"="TR"][admin_level=2]->.tr;nwr[amenity=university](area.tr);out geom;`
İl sınırları cihadturhan/tr-geojson, genelleştirilmiş kıyı. 81 benzersiz ad ve 81 geçerli geometri. Hassas kadastro veya kıyı çalışmasına uygun değildir. Nokta ve poligon sayıları farklıdır. 9 temsil noktası il sınırına düşmedi. Nokta sayıları bu nedenle il toplamında 859.
Kırıkkale Üniversitesi kampüsü ([way/258632182](https://www.openstreetmap.org/way/258632182)) OSM'de amenity=college etiketli olduğu için yukarıdaki sorguda gelmedi. 29 Aralık 2026'da Nominatim'den alınıp girdiler/kirikkale.json içine kondu. Sadeleştirilmiş il sınırı burada yaklaşık 4,4 km saptığından kampüs Ankara'ya düşüyordu. İli OSM adresinden (Yahşihan, Kırıkkale) sabitlendi, alanı kırpılmadan Kırıkkale'ye yazıldı. Bu istisna yalnız Kırıkkale için uygulandı. college etiketli başka üniversite kayıtları taranmadı.
Kurum bağlantısı otomatik öneridir. Türkçe normalizasyon, ad, kısa ad, operator ve aynı Wikidata kimliği kullanılır. Merkez ve konum farklı olabilir. Alt birimler etiket ve ad kurallarıyla elenir. İsimsiz ya da eksik etiketli binalar kalabilir. Alan, üniversite etiketli arazi tahminidir. Mülkiyet, kapalı alan veya eğitim kapasitesi ölçmez.
Sadeleştirilmiş il sınırlarında kırpma sonrası devlet ve vakıf kesişimi ayrı tutulur. Belirsiz geometri bilinenle kesişirse bilinen sınıf önceliklidir.

## Yerleştirme ve veri sözlüğü
ÖSYM 2025 merkezi yerleştirme tabloları 3 ve 4. Yalnız genel kontenjan kullanıldı. Özel kategoriler ve ek yerleştirme dahil değil. Örgün aday sınıfı kurum türü ve metin filtrelerine dayanır. Etiketsiz istisnalar kalabilir. 19.362 benzersiz program kodu, 661.681 genel kontenjan, 625.620 yerleşen. Toplam oran %94,55. Program bazında oran 1'i aşabilir. Kayıt yaptıran öğrenci sayısı değildir.
- kurum.csv içinde code kaynak anahtarı, city ham bölüm ili, merkez düzeltilmiş il, yok_id ad eşleşmesidir.
- osm.csv içinde osm nesne kimliği, kod önerilen kurum, aday ve puan en yakın ad ve 0–100 benzerliği, kampus_il temsil noktasının ili, ham_m2 kırpılmamış alandır.
- iller.csv içinde kurum merkez sayısı, osm nesne sayısı, dev_m2 ve vak_m2 sınıfa özgü arazi, bel_m2 atanmayan arazi, ortak_m2 türler arası örtüşme, tekrar_m2 birleşimle elenen alan, alan_m2 toplam ve km2 milyon m² cinsinden eşdeğeridir. Vakıf MYO alanı vakıfla birlikte sayılır.
- merkez_genel ve merkez_yerlesen merkez iline göre sayılar, merkez_doluluk bunların yerleşen/kontenjan oranıdır. Program ili belirlenemediği için il bazlı program sütunları NA. yks_2025.csv tüm kategorileri korur.

## İkinci sürüm • nüfus ve kayıtlar
TÜİK 2025 İstatistiklerle Çocuk tablo 1.1.11 ve İstatistiklerle Gençlik tablo 1.4. Yayın bağlantıları manifest.csv içinde, sayısal aktarım girdiler/nufus.csv içinde. 81 ilin her biri için iki tablodaki toplam nüfus karşılaştırıldı. Dört ulusal sütun toplamı da kontrol edildi. Tek yaş tablosuna ihtiyaç duymadan tam yaş aralıkları türetildi.
- n18plus = toplam − 0–17. n18_24 = 15–24 − 15–17. m2_genc ve m2_yetiskin ilde ölçülen araziyi ilgili nüfusa böler.
- endeks ve endeks18 bu kişi başı miktarları ulusal kişi başı miktara böler. Ölçü birimsizdir. 1 ulusal orandır. Oran, gençlerin üniversite tercihini veya kapasite yeterliliğini ölçmez. 2026 OSM ve 2025 ADNKS farklı tarihli kesitlerdir. Paydada Kırıkkale dahil tüm ülke, payda kullanılan alan oranının payında yalnız ölçülebilen arazi vardır.
- kayitli üniversite düzeylerinin tamamı için 2025–26 Ünistatistik il tablosu. YÖK öğrenim düzeyi toplamıyla kontrol edildi. Açık öğretim merkez ilde sayılır. Fiziksel öğrenci başına arazi hesaplanmadı. Ulusal sınav ve yerleştirme sayıları ulusal.csv içinde. İl düzeyinde adayın ili ve tercih talebi doğrulanamadı. ÖSYM Tablo 1 ile yalnız genel kontenjan sütunlarının kapsamı farklıdır.
https://www.osym.gov.tr/2025yks-sonuclari-aciklandi
https://dokuman.osym.gov.tr/pdfdokuman/2025/YKS/YERLEST%C4%B0RME/sayisalbilgiler_ykd25082025.pdf

## 334 kayıt için inceleme izi
inceleme334.csv sırası raw/baslangic.csv içindeki boş kodların sırasıdır. no sıfırdan başlar. kod önerilen bağlantı, aday önceki metin benzerliği, cevre en yakın ilk tur kampüs adayı, mesafe_m temsili noktadan bu poligona uzaklık, birim_kaniti ÖSYM'de aynı birim adını taşıyan kurumlardır. kaynak_url OSM bağlantısıdır. Bazı kayıtlarda kurum adresi inceleme sütunundadır.
- 47 yüksek, 209 orta güvenli bağlantı önerildi. Kısaltma, eski ad, program birimi ve konum kullanıldı. Orta güvenli olanlar özellikle tek kampüs içinde kalan binalar ve yerel adlar için varsayımdır. Her birine bağımsız resmî teyit alınmadı. En yakın kurum otomatik atanmadı.
- 30 ayrı kayıtta kapsam dışı kullanım veya kurum, 48 açık kayıtta yetersiz kanıt var. İlk turdaki 533 bağlantı ve sonradan eklenen Kırıkkale kaydı topluca yeniden doğrulanmadı. Tür alanları önerilen bağlantıları içerir. Yurt, polis okulu ve alt birim filtreleri güncellendiği için ilk sürümle fark zamansal değişim değildir. Envanter dışı ve kampüs dışı inceleme kayıtları arazi toplamına alınmadı.
- qa_*.csv boşluk ve şemaları, QA.txt toplamları ve denetim sonuçlarını verir. Nüfus ve öğrenci katmanlarında renk yoğunluğu artan değeri, endekslerde turuncu tonlar ulusal oranın altını, turkuaz üstünü gösterir.

