---
name: diyagram
description: Bir mimari, akış şeması, sıra (sequence), durum makinesi, ER/veri modeli, adımlar, zaman çizelgesi, git dal akışı, kulvar (swimlane), dörtlü (quadrant), katman yığını, ağaç ya da organizasyon şeması çizilecekse; bir kod deposunun mimarisi kanıta dayalı diyagrama dökülecekse; Mermaid, draw.io, Excalidraw ya da PlantUML diyagramı yeniden çizilecekse yükle. "Diyagram çiz", "mimariyi göster", "akış şeması", "şunun şemasını çıkar", "draw a diagram", "architecture diagram" isteklerinde. Ana sohbet yükler. Not grafiği ve "A ile B nasıl bağlı" sorusu için değildir (o graf); veri grafiği (çizgi, çubuk) için değildir.
---

Yöntem becerisi (ajan değil). Bağlı kurallar: #22, #24, #32, #35, #37, #44. Renk ve tipografi için yanında `uzman-tasarim`; Python projesinde modül ve çağrı ilişkisi için `graf`.

Çıktı: tek, kendi içinde HTML dosyası; satır içi SVG ve CSS; JavaScript yalnızca istenen hareket için.

## 1. Çizmeli mi?
- En iyi hamle çoğu zaman silmektir. Her düğüm ayrı bir fikirdir: hep birlikte gezen iki düğüm tek düğümdür. Her ok bilgi taşır: ilişki düzenden belliyse ok kalkar. Diyagram, eklenecek şey kalmayınca değil, çıkarılacak şey kalmayınca biter.
- Okur bundan iyi yazılmış bir paragraftan, tablodan ya da listeden daha çok mu öğrenecek? Hayırsa çizme. Liste tablodur; yalnızca öznitelik değişen önce/sonra tablodur; tek kutuluk "diyagram" bir cümledir.
- Hedef yoğunluk orta: teknik olarak eksiksiz, ama açıklama kılavuzu gerektirmeyecek kadar sade.

## 2. Tür seç
Önce anlam, sonra biçim: davranış, durum, denetim ya da risk anlamı taşıyorsa önce örüntüyü adlandır (darboğaz ve kuyruk, aşamalar boyunca tekrarlanan girdi ve çıktı, güven sınırı ve izinli/yasak yol, denetimlerin uygulandığı katman, bir öznenin evreleri), sonra en yakın türü seç.

| Gösterilen | Tür |
|---|---|
| Bileşenler ve bağlantıları, tek anda | Mimari |
| Önce/sonra topoloji değişikliği ve değişiklik listesi | Mimari farkı |
| Dallanan karar mantığı | Akış şeması |
| Aktörler arası zamana göre mesajlar | Sıra |
| Durumlar, geçişler, koşullar | Durum makinesi |
| Varlıklar, alanlar, ilişkiler | ER / veri modeli |
| Numaralı kısa yöntem | Adımlar |
| Zamana yerleşen olaylar | Zaman çizelgesi |
| Dal, sürüm, düzeltme akışı | Git grafiği |
| Birimler arası el değiştiren süreç | Kulvar |
| İki eksende konumlama | Dörtlü |
| Üst üste katmanlar, denetimler | Katman yığını |
| Hiyerarşi | Ağaç / organizasyon şeması |

**Çizmeden önce planı tek mesajla söyle:** tür (ve örüntü), boyut, karmaşıklık bütçesi yüzünden dışarıda kalacaklar. Kullanıcı ulaşılabilirse onaylatır; değilse varsayımlar yazılır.

## 3. Kanıta dayalı mimari (kod deposu çiziliyorsa)
- Her kutu bir klasör, modül, servis ya da dosyaya; her ok bir çağrıya, içe aktarmaya, isteğe ya da kuyruk yazımına dayanır. Kanıt `dosya:satır` olarak diyagramın altında ya da ayrı listede durur (#24).
- Python projesinde içe aktarma ve çağrı ilişkisi için önce `graf` becerisi.
- Kanıtı bulunamayan kutu ya da ok çizilmez; "doğrulanmadı" diye ayrı listelenir. Yer doldurmak için bileşen uydurulmaz.

## 4. Görsel kurallar
- **Vurgu rengi 1–2 öğede.** Beş düğüme vurgu, vurgunun anlamını siler; dört şeyi vurgulamak istiyorsan neyin odak olduğuna karar vermemişsin demektir. Geri kalan metin rengi ve soluk tonlar.
- **Roller:** kâğıt (zemin), mürekkep (metin ve çizgi), soluk (ikincil metin, varsayılan ok), ince çizgi (kenarlık), vurgu (odak), bağlantı (HTTP/API ve dış çağrı). Değerler projenin ya da `uzman-tasarim` token'larından gelir.
- Gölge yok, kenarlık var; köşe en çok 6–10 px. Her düğüm aynı kutu olmaz: tür (servis, depo, dış sistem, kullanıcı, isteğe bağlı) dolgu ve kenarlıkla ayrılır.
- Eş genişlikte üç özet kartı varsayılanı yok; genişlikleri farklılaştır.
- Eşaralıklı (mono) yazı yalnızca teknik içerik için: port, komut, adres. Adlar düz yazı tipinde.
- Kaçınılacaklar: koyu zemin üstüne camgöbeği ya da mor ışıma ("teknik görünsün diye"), diyagramın içinde yüzen açıklama kutusu, maskesiz ok etiketi, dikey yazılı etiket, yalnızca üzerine gelince görünen bilgi (PNG ve baskı yalnızca hareketsiz kareyi alır), Mermaid'in kendi yerleşimini aynen kopyalamak.

## 5. Bağlantı (ok) kuralları
1. **Yalnızca dik açı:** Eksenleri farklı iki düğüm arası yuvarlatılmış dik dirsekle (r≈8); düz çizgi yalnızca iki uç aynı x ya da y'deyse. Çapraz ok olmaz.
2. **Etiket boşluğu:** Ok etiketi kısa (≈14 karakter), opak zemin dikdörtgeni üstünde, çizgiden 6–10 px boşlukla; dikey parçada çizginin yanında, üstünde değil.
3. **Çakışma yok:** Paralel yollar en az 12 px aralı; tek kesişmede köprü.
4. **Ayrı bağlanma noktaları:** Bir kenara gelen N ok kenarı eşit böler (L·k/(N+1)), aralarında en az 12 px.
5. **Başka kutunun arkasından geçme:** yeniden yönlendir. Gerçekten kaçınılmazsa kesikli çizgi, etiket görünen uçta.
6. **Sıra:** oklar kutulardan önce çizilir, çizgiler kutuların arkasında kalır; bir etiket maskesi kendisinden sonra çizilen düğümle çakışmaz.
- Varsayılan ok soluk renkte, ana yol vurguda, isteğe bağlı/dönüş/asenkron kesikli.

## 6. Düzen ve bütçe
- Geometri 4 px ızgarada: düğüm konumu, genişlik, yükseklik, aralık ve dolgu 4'e bölünür.
- **Bütçe:** en çok 9 düğüm, 12 ok, 2 vurgu, 2 açıklama notu. Aşınca iki diyagrama böl: genel bakış ve ayrıntı.
- Açıklama (legend) altta yatay bir şerit; kullanılan her türü kapsar, fazlasını değil.
- SVG `viewBox` genişliği kadar `min-width` alır ve yerel bir `overflow-x: auto` kabında durur; yoksa telefonda bütün sayfa kayar ya da diyagram kırpılır.

## 7. Erişilebilir SVG
- `<svg role="img" aria-labelledby="<ad>-title <ad>-desc">`; `<title>` ilk çocuk (≤60 karakter, konunun kısa adı), `<desc>` içeriği anlatan tek cümle (geometriyi değil). Kimlikler dosya adıyla önekli. Yalnızca süs olan SVG `aria-hidden="true"`.
- Hareket istenirse: anlam JavaScript olmadan da tamdır; `prefers-reduced-motion` altında hareketsiz tam kare gösterilir.

## 8. Yeniden çizme (Mermaid, draw.io, Excalidraw, PlantUML)
- **Dönüştürme, yeniden çiz:** kaynağın koordinatı, rengi, yazı tipi atılır; içerik (bileşen, ilişki, gruplama, yön) kalır.
- Çizmeden önce dört ayar: biçim (html, svg, png), boyut (belge içi, geniş belge, 16:9 slayt, sosyal kart, yatay A4), ayrıntı (aslına sadık ≤24 düğüm, dengeli ≤12, sade ≤7), okur (mühendis, karışık, yönetici; sayıyı değil dili belirler).
- Kaynakta olmayan bileşen eklenmez, olan sessizce düşürülmez. Sonda **sadakat listesi:** neler birleştirildi, katlandı, çıkarıldı.

## 9. Kontrol ve teslim
- Diyagramı ekransız tarayıcıyla gerçek boyutunda çiz ve görüntüye bak (Windows'ta tarayıcıyı PowerShell'den başlat). 5. bölümün altı kuralını ve kutu çakışmasını tek tek kontrol et; en çok iki düzeltme turu, sonra kalanı kullanıcıya söyle.
- **Çıkarma sınavı:** Bir düğüm, bir ok, bir etiket kaldırılabilir mi? İki düğüm birleşebilir mi? Tablo ya da paragraf aynı işi görür mü?
- Yazı tipi: projede yoksa sistem yazı tipi yığını. Bağlantıyla yüklenen web yazı tipi diyagramı internetsiz eksik gösterir ve dışarı istek gönderir; kullanıcı isterse.
- PNG/PDF istenirse ekransız tarayıcının ekran görüntüsü ya da `--print-to-pdf`; ön izleme geçici klasöre, teslim dosyası kullanıcının istediği yere.
- **Dışarıya hiçbir şey gönderilmez:** hata bildirimi, telemetri ya da paylaşım yalnızca kullanıcı isterse ve neyin gideceği gösterilerek (#37).

## Bitirmeden doğrula
- [ ] Plan (tür, boyut, dışarıda kalanlar) söylendi; bütçe içinde ya da bölündü.
- [ ] Altı bağlantı kuralı ve çakışmasızlık görüntüyle kontrol edildi.
- [ ] Kod mimarisinde her kutu ve ok kanıtlı; kanıtsızlar ayrı listede.
- [ ] Erişilebilir SVG: `role`, `<title>`, `<desc>`; telefonda yatay kaydırma kendi kabında.
- [ ] Yeniden çizimde sadakat listesi verildi.

## Fikir kaynakları
- cathrynlavery/diagram-design (MIT, Copyright (c) 2025 Cathryn Lavery; 10 Aralık 2026'da `skills/diagram-design/SKILL.md` ham metninden okundu, kurulmadı, betik, şablon ve kod alınmadı). Yöntem yakından uyarlandı: silme felsefesi, önce örüntü sonra tür, çizmeden önce plan, altı bağlantı kuralı, karmaşıklık bütçesi, 4 px ızgara, erişilebilir SVG, yeniden çizme ve sadakat listesi. Alınmayanlar: ortam değişkeniyle sormadan hata bildirimi gönderme, sabit yazı tipleri ve renkler, Google Fonts zorunluluğu, betik ve CI kontrolleri.
- tt-a1i/archify (Apache-2.0 ve MIT, kâşif raporundan): kanıta dayalı mimari diyagramı fikri. Kurulum talimatı ve kullanıcının talimat dosyasına satır yazma alınmadı.

## Dersler
<!-- Merkezî ajan doğrulanmış dersleri ekler: genel, yeniden kullanılabilir; proje adı ve tarih olmadan. -->
