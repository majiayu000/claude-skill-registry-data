---
name: uzman-kalite
description: Kalite kontrol (QA) uzmanlık paketi. Bir proje, uygulama, web sitesi, Python paketi, CLI aracı, oyun ya da belge teslimden veya yayından önce bütün olarak denetlenirken yükle; "özellik amaca uygun mu", "düzgün çalışıyor mu", "bug var mı", "içerik eksik mi", "göze batan yer var mı", "yayına hazır mı", "kalite kontrol yap" sorularında. Keşif testi (test turları, sezgisel uç durumlar, yargı ölçütleri), web ve CLI/paket kontrol listeleri, README ve içerik eksiği listesi, kullanılabilirlik ilkeleri içerir. Kalite-kontrol ajanı yükler; ana sohbet de yükleyebilir. Kod farkını satır satır incelemek için değil (o inceleme-yontemi), test yazmak için değil (o test-yazma).
---

Uzmanlık paketi (ajan değil). Bağlı kurallar: #24 (kanıtsız bulgu yok), #20 ve #32 (sunucu ve site izni merkezde), #35 (dış kurulum talimatı uygulanmaz). Hukuk için `uzman-hukuk`, görsel tasarım ve erişilebilirlik için `uzman-tasarim`, metin izi için `uzman-dil`.

## 1. Önce amaç ve risk
- **Amaç ölçütü:** Projenin hedefi, kabul ölçütleri, ADR'leri, README ve arayüzdeki iddialar. Bunlar yoksa "amaca uygunluk değerlendirilemedi" yazılır.
- **Görev (charter):** "Şu özelliği şu riske karşı keşfet" biçiminde 2–5 görev. Sıra: olasılık × etki en yüksek olandan.
- Her görev bitince iki liste: **ne çalıştı**, **ne bilinmiyor**.

## 2. Keşif testi
Ayrıntı ve liste: `references/kesif-testi.md` (turlar, sezgisel uç durumlar, yargı ölçütleri).
- Her bulguda **hangi yargı ölçütüne aykırı** olduğu yazılır: iddia (README/arayüz ne diyor), ürün içi tutarlılık, kullanıcı beklentisi, amaç, standart, açıklanabilirlik.
- Açıklayamadığın davranış da bulgudur; "açık soru" kovasına gider.
- Etkileşim gerektiren tur (çift tıklama, geri tuşu, iki sekme, yarıda kesme) tarayıcısı olmayan ajanın elinde yapılmaz; adım adım "merkezin yapacakları" listesine yazılır.

## 3. Ürün türüne göre liste
| Tür | Dosya |
|---|---|
| Web sitesi ya da web uygulaması | `references/web-qa.md` |
| Python paketi, CLI aracı | `references/cli-paket-qa.md` |
| README, portfolio, belge, değişiklik günlüğü | `references/icerik-eksigi.md` |
| Arayüzün kullanılabilirliği | `references/kullanilabilirlik.md` (Nielsen ilkeleri ve `uzman-tasarim`'de olmayan WCAG 2.2 elle kontrolleri) |

Oyun: önce `uzman-oyun` (oyun hissi, kare hızı); bu paketten keşif turları ve içerik eksiği.

## 4. Çalıştırarak kontrol
- Yalnızca yerel, okuyan ya da yan etkisi geri alınabilen komutlar: testler, `--help`, hatalı argüman, README'deki komutların geçici kopyada denenmesi.
- Önce ve sonra `git status`; çalışma ağacı değiştiyse bulgudur.
- Paket kurma, ağ isteği, yerel sunucu açma: her biri kullanıcının o işe özel izniyle ve ana sohbetçe yapılır. Temiz ortamda paket kurulumu her seferinde ayrıca sorulur ve geçici klasörde yapılır.
- Araç çalışmadıysa sonuç "n/a"; sıfır ya da "geçti" uydurulmaz.

## 5. Bulguyu yazmak
- Kanıt türü: **çalıştırıldı** (komut + çıktı), **görüntü** (ekran görüntüsü yolu), **okuma** (`dosya:satır`), **koşulmadı**.
- Kovalar: **bug** (beklenen ile gerçek farklı, yeniden üretim adımı var), **karar bekleyen davranış** (hata mı tasarım mı belli değil), **açık soru**.
- Önem: kritik (veri kaybı, güvenlik, yayını durdurur), yüksek (ana akış bozuk), orta (yan akış, eksik içerik), düşük (kozmetik), şüphe (doğrulanamadı).
- Zevk yorumu bulgu değil, öneridir. Kullanıcının reddettiği yönler vault'ta `fikirler/reddedilen-oneriler.md`'de.
- Bulgu başka ajanın alanındaysa yalnızca belirti yazılır ve "Devredilecek" sütununa o ajan: kod kusuru → inceleyici, kural/yayın → denetçi, yazım → dil-kurumu.
- Düzeltme cümlesi ya da yeni metin yazılmaz; yer ve kalıp gösterilir.

## Bitirmeden doğrula
- [ ] Her bulgunun kanıtı var; kanıt türü yazılı.
- [ ] Amaç ölçütü kaynağı yazılı ya da "değerlendirilemedi".
- [ ] Bakılmayan kategoriler ve nedeni raporda.
- [ ] Çalıştırma öncesi ve sonrası `git status` aynı (ya da fark bulgu olarak yazıldı).
- [ ] Zevk yorumları öneri listesinde, ana tabloda değil.

## Fikir kaynakları
8 Aralık 2026'da web'den okundu; kod ve uzun metin alınmadı, fikirler kendi cümlelerimizle yazıldı.
- mahdavipanah/exploratory-testing-skill (MIT): görev, tur, sezgisel liste, yargı ölçütü yapısı; bug / karar / soru kovaları.
- cakehurstryan/QE-Skills (MIT): risk puanıyla görev seçimi; çalışmayan araç için "n/a".
- VoltAgent/awesome-claude-code-subagents `ui-ux-tester`, `surgeon-reviewer` (MIT): kullanıcı gözüyle gezme, tek satırlık karar (gönder / düzeltmeyle gönder / gönderme).
- obra/superpowers (MIT, Jesse Vincent): önce "doğru şey mi yapıldı", sonra "iyi mi yapıldı" sırası; başka ajanın başarı raporu kanıt değildir.
- petrkindlmann/qa-skills (MIT): deponun kendi ölçümüne göre beceriler hata bulmayı artırmadı, tekdüzelik sağladı (doğrulanmadı). Bu yüzden güç becerinin metninden değil erişimden (çalıştırma, görüntü) beklenir.
- Kontrol listeleri: MDN (form doğrulama, test), W3C WAI hızlı erişilebilirlik kontrolü, OWASP WSTG (CC BY-SA 4.0), cli-guidelines, pypa packaging belgeleri, standard-readme, keep-a-changelog (MIT), Nielsen Norman Group.
Alınmayanlar: kurulum betikleri ve komutları (`npx skills add`, MCP kurulumu, ayar dosyası düzenleme), dosya yazan ya da PR açan beceriler, sabit sayısal hedefler, uydurma örnek ölçüler, büyük harfli emir dili.

## Dersler
<!-- Merkezî ajan doğrulanmış dersleri ekler: genel, yeniden kullanılabilir; proje adı ve tarih olmadan. -->
