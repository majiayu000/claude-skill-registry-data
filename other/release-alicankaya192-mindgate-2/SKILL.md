---
name: yayin
description: Bir yazılım projesinin yeni sürümünü yayımlarken (release) yükle - sürüm numarası yükseltme, sürüm notu ya da CHANGELOG, etiket (tag) atma, paket deposuna (PyPI, npm) ya da GitHub Releases'a çıkma, kurulum dosyası yayını, yayın sonrası doğrulama. Kullanıcı "sürümü at", "yayınla", "release hazırla", "yeni sürüm", "etiket at", "PyPI'ye çık", "taslak sürüm" dediğinde de yükle. Ana sohbet yükler. Yazı yayını (blog, LinkedIn) için değildir; o uzman-icerik.
---

Yöntem becerisi (ajan değil). Bağlı kurallar: #14 (imza yok), #24, #32, #46 (push, etiket ve yayın kullanıcının açık sözüyle), #48 (kullanıcının adıyla yayımlanacak metin yazar ve dil-kurumundan geçer), #49.

Projeye özgü ayrıntı (sürüm dosyası, etiket biçimi, hat, taslak mı doğrudan mı) projenin vault'taki `-kurallar.md` dosyasında yayın bölümündedir ("Yayın", "Depo ve yayın" gibi); önce onu oku. Yoksa aşağıdaki adımları projede doğrulayıp o bölümü kullanıcının onayıyla yaz.

## 1. Hazırlık (yerelde, commit'le)
1. **Sürüm numarası tek yerde:** projenin sürüm dosyası (ör. `pyproject.toml`, `version.py`, `package.json`). Numaralama projenin kuralına göre (düzeltme / özellik / büyük).
2. **Sürüm notu:** projenin biçimi (`docs/releases/X.Y.Z.md`, CHANGELOG ya da ikisi). Tarih satırı, yer tutucu yok (`[TODO]`, `[...]`). Kullanıcının adıyla yayımlanacak metin yazar ve dil-kurumu ajanlarından geçer (#48). Projede istenmeyen dosya açma (ör. ayrı CHANGELOG reddedildiyse açma).
3. **Sürüme bağlı sabitler:** README'deki kurulum örnekleri, eylem (action) ya da pre-commit sürüm sabitleri yeni etikete çekilir.
4. **Eşleşme denetimi:** etiket adı, sürüm dosyası ve sürüm notu aynı sürümü söylüyor mu? Projede bunu yapan betik varsa (ör. `check_release.py`) yerelde de çalıştır.

## 2. Denetim (yayından önce, kanıtla)
- Testler ve lint yerelde; ama **CI yerelden geniştir** (başka Python sürümleri, başka işletim sistemi, biçimlendirici README'yi de tarar): CI'ın son çalışması yeşil olmadan etikete geçme.
- **Temiz klon:** `.gitignore` ya da LFS yüzünden depoda olmayan bir dosya yerelde gizlenir. Temiz bir klonda doğrulama betiğini ve paket duman testini çalıştır (LFS varsa `GIT_LFS_SKIP_SMUDGE=1`).
- **denetci yayın modu:** kalıntı, yapay zekâ izi (`git log --format=%B <son-etiket>..HEAD` içinde `Co-Authored-By`, "Generated with"), sır, test. Web uygulaması ya da API ise `uzman-guvenlik` yayın öncesi listesi. Paket ise `uzman-kalite` `references/cli-package-qa.md`. Burada tekrar etme, onları çalıştır.
- Bulgu varsa düzelt, commit'le, denetimi yinele.

## 3. Onay (#46)
Push, etiket ve yayın **kullanıcının açık sözüyle**. Tek mesajda sor (#41): sürüm, sürüm notunun özeti, CI durumu, denetim sonucu, geri dönüş (etiket silinip yeniden atılabilir mi; paket deposuna çıkan sürüm geri alınamaz, yalnızca geri çekilir). Onay bir sonraki sürüme taşınmaz.

## 4. Yayın
1. Ana dala push; CI yeşilini bekle.
2. Etiketi projenin biçimiyle at ve push et (ör. `vX.Y.Z`, `setup-X.Y.Z`). Etiket hattı (release workflow) tetikler; derleme CI'da yapılır, yerelde değil.
3. Paket deposunda onay ortamı (required reviewers) varsa onayı kullanıcı verir; sen bekle.
4. Taslak sürüm açan projede taslağı kim yayımlayacak, projenin kuralına bak; kuralda yoksa kullanıcıya bırak.

## 5. Yayın sonrası doğrulama (bitti demeden önce, `dogrulama`)
- Release çalışmasının bütün adımları başarılı mı (`gh run view`).
- GitHub sürümü taslak mı değil mi, beklenen ekler (wheel, sdist, kurulum dosyası) var mı (`gh release view`).
- Paket deposu yeni sürümü gösteriyor mu. Paket deposunun genel uç noktası bir süre eski sürümü gösterebilir; sürüme özel uç noktayı da dene. Siteye girmeden önce #32 izni.
- Proje yayından sonra bir dosya üretiyorsa (ör. fark kaydı) indir, sha256'yı karşılaştır, commit'le.

## 6. Kayıt
Vault'ta proje ilerlemesine sürüm girdisi, proje ana sayfası ve sürüm tablosu, `log.md`, commit, pano. Taslak açılınca ve yayımlanınca iki ayrı kayıt gerekiyorsa projenin kuralı söyler.

## Sık hatalar (genel, gerçek yayınlardan)
- Onay ortamında etiket kuralının türü yanlış (dal yerine etiket olmalı): hat bekler ya da reddeder.
- Paket sayfasında göreli görsel yolu açılmaz; README'de mutlak URL kullan.
- Testte bir modülü yok gibi göstermek (`sys.modules` taklidi) başka kütüphaneleri de bozabilir; taklidi en dar noktada yap.
- `komut | tail` zinciri komutun hatasını yutar; çıkış kodunu ayrıca kontrol et.
- Commit'e yapay zekâ imzası girerse geçmişi yeniden yazmak gerekir (force push, kullanıcının sözüyle); en başta önle.

## Bitirmeden doğrula
- [ ] Sürüm dosyası, sürüm notu ve etiket aynı sürümü söylüyor.
- [ ] CI yeşil, temiz klonda doğrulama geçti, denetçi yayın modu temiz.
- [ ] Push, etiket ve yayın için kullanıcının açık sözü var.
- [ ] Yayın sonrası adımlar kanıtla doğrulandı; vault kaydı yazıldı.

## Fikir kaynakları
- Kendi yayınlarımızdan çıkarıldı (iki projenin ilerleme notları, ADR'leri ve sorun notları; 10 Aralık 2026). Dış kaynak yok.

## Dersler
<!-- Merkezî ajan doğrulanmış dersleri ekler: tarih — proje — ders. -->
