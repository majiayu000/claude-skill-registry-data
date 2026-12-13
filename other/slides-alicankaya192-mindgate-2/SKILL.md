---
name: sunum
description: Kullanıcı bir sunum, slayt ya da konuşma destesi (deck) istediğinde, var olan bir PowerPoint (PPTX) dosyasını web sunumuna çevirmek ya da var olan bir HTML sunumu iyileştirmek istediğinde yükle. "Sunum hazırla", "slayt yap", "pitch deck", "ders sunumu", "konferans konuşması için slaytlar", "bu pptx'i web'e çevir", "make slides", "presentation" isteklerinde. Ana sohbet yükler. Video için değildir (o stil), tek ekranlık arayüz tasarımı için değildir (o uzman-tasarim).
---

İş akışı becerisi (ajan değil). Bağlı kurallar: #14, #19, #22, #23, #24, #32, #35, #44, #46. Görsel yön ve eleştiri için yanında `uzman-tasarim`, kod için `temiz-kod`, metin için `uzman-yazarlik` ve `uzman-dil`.

Çıktı: tek, bağımlılıksız bir HTML dosyası; CSS ve JS satır içinde; tarayıcıda çift tıkla açılır.

## Değişmez kurallar
1. **Sabit 16:9 sahne.** Her slayt 1920×1080 tasarım boyutunda yazılır; sahne pencereye bütün olarak ölçeklenir, gerekirse kenarda bant kalır. Telefon için içerik yeniden dizilmez, kırılım noktası (breakpoint) yok. İskelet: `references/sahne-iskeleti.md`.
2. **Kaydırma ve taşma yok.** İçerik sığmıyorsa küçültülmez, yeni slayta bölünür.
3. **Slayt geçişi** `visibility`, `opacity` ve `pointer-events` ile yapılır; `display: none` ile değil (sonradan gelen düzen sınıfları onu ezer).
4. **`prefers-reduced-motion` karşılığı** zorunlu. CSS fonksiyonu doğrudan eksiyle yazılmaz (`-clamp()` sessizce yok sayılır); `calc(-1 * clamp(...))`.
5. **Slaytta iç iş metni yok:** "önizleme", "şablon", "A seçeneği", dosya adı, yol, "cesur seçenek", "hedef kitle: …" gibi süreç ya da istek notları slayta yazılmaz. Üst bilgi gerekiyorsa gerçek olan kullanılır: deste adı, bölüm, tarih, sayfa numarası.
6. **Uydurma yok.** Rakam, alıntı, logo ve marka uydurulmaz; kullanıcının verdiği ya da kaynağı gösterilen içerik kullanılır (#24).

## Akış
### 0. Mod
- **Yeni sunum** → 1. adım.
- **PPTX'ten çevirme** → 5. adım, sonra 2.
- **Var olan HTML'i iyileştirme:** önce okunur. İçerik eklemeden önce slayttaki öğeler sayılır; sınırı aşacaksa yeni slayta bölünür ve kullanıcıya söylenir. Görsel eklemek için önce yer açılır. Her değişiklikten sonra 4. adımdaki doğrulama yapılır.

### 1. Keşif (soruların hepsi tek mesajda)
Soru aracı varsa onunla, yoksa numaralı tek mesajla:
1. **Amaç:** tanıtım ve yatırım sunumu, ders, konferans konuşması, kurum içi sunum.
2. **Uzunluk:** kısa (5–10), orta (10–20), uzun (20+).
3. **İçerik:** hazır, kaba notlar, yalnızca konu.
4. **Yoğunluk:**
   - *Konuşmacı destekli:* slayt başına tek fikir, büyük yazı, 1–3 madde, gerekirse daha çok slayt.
   - *Okumalık:* kendi başına anlaşılan slaytlar, ızgara, tablo, açıklamalı çizim; 4–8 madde ya da 4–6 kart.
   - Karışık ihtiyaçta yakın olanı seç: canlı ikna konuşmacı destekli, sonradan dağıtılacak sunum okumalık.
5. **Yazı tipi:** bağlantıyla yüklenen web yazı tipi (Google Fonts, Fontshare) sunumu internetsiz açılmaz yapar ve açılışta o siteye istek gönderir; gömülü yazı tipi dosyası çevrimdışı çalışır ama dosyayı büyütür. Kullanıcı seçer.
İçerik varsa iste. Görsel klasörü verildiyse her görsele bak: ne gösteriyor, kullanılır mı (nedeniyle), baskın renkleri. Slayt planını metin ve görsellerle birlikte kur ("üç ekran görüntüsü → üç özellik slaytı") ve planı onaylat.

### 2. Stil: göster, sorma
- Kullanıcıya soyut seçenek sunulmaz; **birbirinden gerçekten farklı 3 stil önizlemesi** üretilir. Her biri destenin gerçek ilk slaytıdır: yazı, renk, hareket ve genel hava görünür.
- Yön `uzman-tasarim` 4. adımla bulunur: üç ayrı alandan fikir ve dayanağı. Önizlemelerden biri ölçülü ve güvenli, biri cesur, biri konuya özgü serbest olur. Ciddi, risk taşıyan sunumda üçü de daha ölçülü olur.
- Kullanıcı bir hava ya da stil söylediyse biri ona uyar.
- Önizlemeler proje klasöründe `sunum-onizleme/` altında durur (`stil-a.html`, `stil-b.html`, `stil-c.html`); tarayıcıda açılır, sonra sorulur: A, B, C ya da karışım (hangi öğeler).
- Logo verildiyse her önizlemede kullanılır: kullanıcı markasını üç biçimde görür.
- `uzman-tasarim` yapay zekâ izi listesi geçerli: sıradan yazı tipi, beyaz üstüne mor gradyan, herkesin kartı.

### 3. Üret
- Seçilen önizlemenin yazı tipi, paleti, süs dili, boşluk ritmi ve bileşen dili bütün desteye yayılır. Eksik slayt düzeni (bölüm, içerik, alıntı, karşılaştırma, kapanış) aynı sistemden türetilir; başka stile geçilmez.
- Yoğunluk seçimi her slayta uygulanır; okumalık slayt kalabalığa dönerse bölünür ya da daha açık bir yapıya çevrilir.
- Hareket: `uzman-tasarim` `references/hareket-etkilesim.md`. Tek iyi kurgulanmış açılış, her yere serpilmiş efektten iyidir.
- Gezinme: ok tuşları, boşluk, dokunmatikte kaydırma; sayfa numarası. Konuşmacı notu varsa HTML yorumu ya da gizli `<aside>` olarak.
- Görsel yoksa CSS ile üretilen görseller (gradyan, şekil, desen) tam bir yoldur.

### 4. Doğrula (atlanmaz)
- Sunumu ekransız tarayıcıyla açıp **her slaytın** görüntüsünü al: 1280×720 ve bir telefon genişliği (ör. 390×844). Windows'ta tarayıcıyı PowerShell'den başlat; Bash'ten başlatınca çıktısız kapanabiliyor.
- Görüntülere bak: sahne 16:9 mu, metin kartından taşıyor mu, paneller birbirinin üstüne biniyor mu, 5. kuraldaki iç metin slayta sızmış mı? `scrollHeight` denetimi tek başına yetmez: ızgara panelleri görsel olarak üst üste binebilir.
- `prefers-reduced-motion` açıkken bir kez daha aç.
- Bulunanı düzelt, yeniden çiz; yeni bulgu kalmayınca teslim et.

### 5. PPTX'ten çevirme
- İçerik `python-pptx` ile çıkarılır. Kurulu değilse dur: neden gerektiğini yaz ve kurmak için izin iste (#19, #35); sürüm sabitlenir.
- Çıkan slayt başlıkları, içerik özeti ve görsel sayısı kullanıcıya gösterilir, onay alınır; sonra 2. adım.
- Bütün metin, görsel, slayt sırası ve konuşmacı notları korunur.

### 6. Teslim
- Dosya yolu, stil adı, slayt sayısı, gezinme tuşları; renklerin `:root` değişkenlerinden, yazı tipinin tek yerden değiştiğini söyle.
- **PDF** istenirse: ekransız Edge ya da Chrome'un yazdırma çıktısı (`--print-to-pdf`), her slayt bir sayfa; sayfa sayısını ve bir iki sayfanın görüntüsünü kontrol et.
- **Yayın yok:** Sunumu bir siteye yüklemek, bağlantıyla paylaşmak kullanıcının sözüyle olur (#46); hangi siteye, kimin hesabıyla gideceği sorulur.
- **Silme yok:** Önizleme dosyaları bırakılır; temizlemek isterse hangi dosyaların gideceği yazılır ve onay beklenir (#22).

## Bitirmeden doğrula
- [ ] Tek HTML dosyası, sahne 16:9, hiçbir slaytta taşma ya da binme yok (görüntüyle).
- [ ] Slaytta iç iş metni ve uydurma bilgi yok.
- [ ] Hareket azaltma açıkken de çalışıyor; klavye ile gezinilebiliyor.
- [ ] Kurulum, yayın ve silme yalnızca izinle yapıldı.

## Fikir kaynakları
- zarazhangrui/frontend-slides (MIT, Copyright (c) 2025 Zara Zhang; 10 Aralık 2026'da `SKILL.md` ham metninden okundu, kurulmadı, kod ve şablon alınmadı). Yöntem yakından uyarlandı: sabit 16:9 sahne, yoğunluk modları, üç stil önizlemesi, önizlemenin gerçek slayt olması, iyileştirmede bölme kuralları, görüntüyle taşma ve binme denetimi. Alınmayanlar: önizleme klasörünü silme, bir siteye yayın, sormadan paket ve tarayıcı indirme, sistem yazı tipi yasağı (yerine kullanıcı seçimi), hazır şablon paketi. Sahne iskeleti bizim yazımızdır.

## Dersler
<!-- Merkezî ajan doğrulanmış dersleri ekler: genel, yeniden kullanılabilir; proje adı ve tarih olmadan. -->
