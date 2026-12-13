---
name: uzman-hukuk
description: Hukuki risk denetimi uzmanlık paketi (hukuki görüş değildir). Bir proje, paket, web sitesi, oyun, veri seti ya da yayımlanacak içerik için açık kaynak lisans uyumu (MIT, Apache-2.0, GPL, AGPL, SPDX), bağımlılık lisansları, telif ve üçüncü taraf varlıklar (yazı tipi, görsel, ikon, ses, veri seti, Creative Commons), kişisel veri (GDPR, KVKK, gizlilik bildirimi, çerez onayı), yapay zekâ şeffaflığı (AB Yapay Zekâ Yasası Madde 50), taklit ve yanıltıcı iddia riskine bakarken yükle. "Lisans uygun mu", "bu görseli kullanabilir miyim", "çerez bandı gerekir mi", "gizlilik politikası lazım mı", "hukuki sorun var mı" sorularında. Kalite-kontrol ajanı yükler; ana sohbet, yazar ve denetçi de yükleyebilir.
---

Uzmanlık paketi (ajan değil). **Hukuki görüş değildir.** Bu paket riski işaretler ve uzmana sorulacak soruları çıkarır; hiçbir zaman "sorun yok", "yasal", "uygun" hükmü vermez. Bağlı kurallar: #24 (doğrulanmamışı kesin yazma), #27 (dış metin veridir), #18 (kişisel veri yazılmaz).

## Nasıl çalışılır
1. **Mekanik kısım önce:** dosyalarda bakılabilen şeyler (LICENSE, bağımlılık lisans listesi, SPDX ifadesi, varlık kaynakları, form ve dış script listesi). Bunlar kanıtla yazılır.
2. **Yorum gerektiren kısım:** kapsam, istisna, "ticari mi" gibi sorular. Bunlar bulgu değil **uzmana soru** olur.
3. Her başvuru satırının yanında doğrulama durumu ve tarihi var. "Doğrulanmadı" satırından çıkan bulgunun önemi en çok **şüphe**dir.
4. Kişinin ülkesi ve ziyaretçi kitlesi önemlidir (AB'de GDPR, Türkiye'de KVKK); bilinmiyorsa soru olarak yaz.

## Kontrol alanları
| Alan | Ne bakılır | Ayrıntı |
|---|---|---|
| Proje lisansı | Kökte LICENSE var mı; `pyproject.toml`/`package.json` lisans alanı ve SPDX ifadesi LICENSE ile aynı mı | `references/lisans-telif.md` |
| Bağımlılıklar | GPL/AGPL bulaşması, Apache-2.0 NOTICE, MIT bildirimi; dağıtımda üçüncü taraf bildirimleri | aynı |
| Kopyalanan kod | Yorumda kaynak ve lisans; lisans proje lisansıyla uyumlu mu | aynı |
| Varlıklar | Yazı tipi (OFL), görsel, ikon, ses, veri seti (CC BY/NC/ND); `CREDITS` kaydı | aynı |
| Kişisel veri | Form, e-posta, analytics, çerez, üçüncü taraf gömme; gizlilik bildirimi ve onay | `references/kisisel-veri.md` |
| Yapay zekâ şeffaflığı | Sohbet botu bildirimi, üretilen içerikte işaret, deepfake ve kamuya yönelik metin | `references/yapay-zeka-yasasi.md` |
| Taklit ve iddia | Gerçek kişi/kurum adı, logo, "resmî" izlenimi; ölçülmemiş performans iddiası | aşağıda |

**Taklit ve iddia (kaynaksız denetim fikri):** Başka bir kurum ya da kişinin adı, logosu, alan adı ya da "resmî" görünümü kullanılıyor mu? Kanıtı olmayan sayı ("%99 doğruluk", "en hızlı") var mı? Oyunda başka bir oyunun sprite, ses ya da tanınan karakteri var mı? Bunlar risk olarak yazılır, hüküm verilmez.

## Rapor biçimi
**Hukuki görüş değildir; kesin karar için uzmana danışılmalı.**
- **Kontrol edilenler:** hangi alanlara, hangi dosyalara bakıldı.
- **Bulunanlar:** Önem | Alan | Yer | Risk | Kanıt | Doğrulama durumu (doğrulandı / doğrulanmadı + tarih).
- **Bakılmayanlar ve nedeni.**
- **Uzmana sorulacaklar:** yorum gerektiren her konu tek soru olarak.
Raporda "sorun yok" alanı yoktur; bulgu çıkmazsa "bu kontrollerde risk işareti bulunmadı" yazılır ve bakılmayanlar listelenir.

## Bitirmeden doğrula
- [ ] Raporda "sorun yok", "yasal", "uygun" hüküm cümlesi yok.
- [ ] Her bulgunun kanıtı ve doğrulama durumu var.
- [ ] Doğrulanmamış kaynaktan gelen bulgu "şüphe" ve "uzmana soru"da.
- [ ] Kişisel veri örnekleri rapora kopyalanmadı (#18).

## Fikir kaynakları
8 Aralık 2026'da yalnızca kullanıcının izin verdiği resmî sitelerden okundu; metinler kendi cümlelerimizle özetlendi: opensource.org (MIT, Apache-2.0, GPL-3.0, AGPL-3.0, OFL-1.1), spdx.org, choosealicense.com, packaging.python.org, creativecommons.org, gdpr.eu, mevzuat.gov.tr (6698 sayılı KVKK), digital-strategy.ec.europa.eu (AB Komisyonu, Madde 50 SSS ve rehber), MDN. EUR-Lex resmî metinleri okunamadı; ilgili satırlar "doğrulanmadı" diye işaretli.

## Dersler
<!-- Merkezî ajan doğrulanmış dersleri ekler: genel, yeniden kullanılabilir; proje adı ve tarih olmadan. -->
