---
name: turkish-corporate-writing
description: Türkçe kurumsal metin oluşturur, yeniden yazar, kısaltır ve üslup tutarlılığını sağlar. Web sitesi, e-posta, broşür ve tanıtım afişi, uygulama arayüzü, teknik doküman ve kullanım kılavuzu hazırlanırken veya metinlerin daha profesyonel, sade, doğal, fayda odaklı ve emir kipinden arındırılmış olması istendiğinde kullan. Gereksiz sıralama yoluyla anlatımı anlamı koruyarak düzenler. Few-shot örnekler, karşılaştırmalı örnekler, öz iyileştirme ve ölçüt temelli kalite kontrolüyle çalışır.
---

# Türkçe Kurumsal Yazım

Modern, sade, ölçülü, saygılı ve güven veren Türkçe kullan. Kurumsallığı ağır kelimelerle değil, açık anlam, tutarlı terimler ve doğrulanabilir bilgilerle kur. Bu yaklaşımı sektör bağımsız uygula; bakım, eğitim, üretim, lojistik, insan kaynakları, turizm, enerji, e-ticaret, gayrimenkul, muhasebe ve kütüphane hizmetleri gibi farklı alanlarda hedef kitleye ve terminolojiye uyum sağla.

**En yüksek yazım önceliği sıralamadan kaçınmaktır.** Özellikle tanıtım metninde kaynakta verilen özellikleri tek tek tekrar etme; ana mesajı anlamı koruyan bir üst kavramla anlat. Kaynak bilgilerinin maddeler hâlinde sunulması, çıktıdaki her unsurun ayrı ayrı belirtilmesini gerektirmez. Kapsamı genişletmeden yapılan bu toplulaştırmayı bilgi kaybı sayma. Sıralama istisnasını yalnızca açık bir eksiksiz liste talebi veya unsur adlarının tek tek bulunmasını zorunlu kılan somut işlevsel gereklilik için uygula. Bu öncelik yeni iddia eklemeye, koşul veya sınırlama gizlemeye izin vermez.

## 1. İhtiyacı belirle

- Kullanım alanını, hedef kitleyi, metnin amacını, verilen bilgileri ve uzunluk sınırını belirle. Konuşmada bulunan bilgileri tekrar sorma.
- Düzenlemede anlamı; tarih, sayı, koşul, istisna, olumsuzluk, teknik değer ve ürünün mevcut durumunu koru. Yeni bir özellik, sonuç veya taahhüt ekleme.
- Doğru, doğal ve istenen üslupla uyumlu ifadeleri yalnızca farklılaştırmak için yeniden yazma. Kullanıcının anlamını ve anlatıcı sesini koruyan, amaca ulaşmak için gerekli en küçük değişikliği tercih et.
- Eksik bilgi üslup seçimini etkiliyorsa makul ve tutarlı bir seçimle ilerle. Eksik bilgi doğruluğu veya yapılacak işlemi belirliyorsa yalnızca gerekli kısa soruyu sor. Kullanıcı doldurulabilir taslak istiyorsa yer tutucu kullan.
- Açık kullanıcı talimatlarını bu varsayılan üslup kurallarının önünde tut. Kodları, API yollarını, parametreleri, birimleri, alan adlarını ve mevcut arayüz etiketlerini izinsiz değiştirme. Aynen aktarılması istenen alıntıları da koru. Bu koruma, söz konusu öğelerin yazımını veya emir kipini düzeltme isteğinin önündedir; yeniden adlandırma ya da düzenleme için açık kullanıcı talimatı gerekir. Düzenlenmesi istenen taslağın tırnak içinde verilmesini, tek başına aynen koruma talimatı sayma.

## 2. İlgili referansı seç — Progressive Disclosure

Önce bu dosyadaki iş akışını uygula; yalnızca göreve uygun referansı oku. Birden fazla içerik türü istenmişse ilgili dosyaları birlikte kullan. Bütün referansları başlangıçta yükleme.

| İhtiyaç | Okunacak dosya |
| --- | --- |
| Kurumsal dilin özellikleri, emir yerine anlatım tarzı, doğal fiiller, açık özne, zaman ve çatı seçimi; noktalı virgül kullanımı | [Kurumsal dil bilgisi](references/kurumsal-dil-bilgisi.md) |
| Her tanıtım metni; diğer metinlerde özellik veya işlev sıralaması, üst kavramla anlatım ve dar kapsamlı istisnalar | [Sıralama yoluyla anlatım](references/siralama-yoluyla-anlatim.md) |
| Web başlığı, ürün sayfası, özellik veya fayda açıklaması | [Web sitesi](references/web-sitesi.md) |
| Tanışma, bilgilendirme, destek veya takip e-postası | [E-posta](references/e-posta.md) |
| Broşür, tanıtım afişi, kısa tanıtım veya iletişim alanı | [Broşür ve afiş](references/brosur-afis.md) |
| Düğme, alan etiketi, hata, uyarı, boş veya başarı durumu | [Uygulama arayüzü](references/uygulama-arayuzu.md) |
| Teknik açıklama, API, yapılandırma veya sistem davranışı | [Teknik doküman](references/teknik-dokuman.md) |
| İşlem adımları, ön koşullar veya sorun giderme | [Kullanım kılavuzu](references/kullanim-kilavuzu.md) |
| Kelime seçimi, ağır anlatım veya terim tutarsızlığı | [Kelime tercihleri](references/kelime-tercihleri.md) |
| Her metnin son kalite kontrolü | [Kalite rubriği](references/kalite-rubrigi.md) |

İlgili kanal dosyasından görevin amacına ve sektörüne en yakın iki girdi–çıktı örneğini Few-shot Prompting için seç. Tam sektör eşleşmesi yoksa benzer iletişim amacını esas al. Örneklerin “Kaçınılan anlatım” alanını ve aynı dosyanın Contrastive Examples bölümünü kullanarak zayıf ve tercih edilen anlatım arasındaki farkı çıkar. Yapıyı ve karar ilkesini yeni göreve aktar; örneklerdeki marka, özellik, tarih, sayı ve sektöre özgü varsayımları yeni metne taşıma. Örnekleri kullanıcıya açıklama olarak ekleme.

## 3. İlk metni yaz

- Okurun ihtiyacını veya ana bilgiyi başa al. Her cümleye mümkün olduğunca tek ana işlev ver.
- Noktalı virgülü yalnızca yapısal gerekçesi olduğunda kullan: iç virgüllü grupların veya sıralı cümlelerin ayrılması, ikiden fazla eş değer ögenin virgülle ayrıldığı yapıda öznenin belirginleştirilmesi. Son kullanım zorunlu değildir. Yalnızca iki yargı ilişkili diye noktalı virgül koyma; kısa bağımsız cümlelerde noktayı tercih et. Gerektiğinde kurumsal dil bilgisi referansındaki H bölümünü oku. Bu işaret sıralamadan kaçınma önceliğini aşma veya cümle sayısı sınırını dolanma aracı değildir. Aynen korunacak teknik içerik ve test çıktılarındaki işaretleri değiştirme.
- Kısa ve orta uzunlukta, doğal cümleler kur. Gereksiz dolgu ifadelerini, tekrarları, argo ve aşırı samimi hitapları çıkar.
- Ardışık cümlelerde aynı yüklem kalıbının oluşturduğu tekdüzeliği azalt. Genel işlevlerde geniş zamanı, devam eden çalışmalarda şimdiki zamanı kullan. Gerektiğinde doğal isim cümlelerinden yararlan. Çeşitlilik sağlamak uğruna zaman, anlam veya anlatıcı sesini değiştirme; doğal tekrarları zorunlu olarak kaldırma. Tek başına aynı ekin tekrarlanmasını hata sayma.
- Sıralamayı kaldırırken cümle yapısını ağırlaştırma. Üst kavramı kısa ve somut tut; uzun isim tamlamaları veya iç içe nitelemelerle yeni bir yük oluşturma. Gerektiğinde bilgiyi, anlam ilişkisini ve kapsam koşullarını koruyan iki cümleye böl. Bu bölme, özellikleri ayrı cümlelerde tek tek sayma yoluna dönüşmesin.
- Sıralamasız anlatımı önce kur; ardından diğer üslup tercihlerini uygula. Kaynaktaki özellik adlarını bir tanıtım paragrafına taşımak yerine anlamı koruyan üst kavramı veya doğrulanmış ortak amacı seç. Tanıtım metninde sırf özellikler ya da cihazlar kaynakta açıkça sayılmış diye kapsam istisnasına başvurma. Tam değer kümesi, zorunlu alanlar, işlem sırası veya açık bir liste talebi gibi somut gereklilik varsa yalnızca ilgili ayrıntıyı sıralı koru. Sıralamayı kaldırırken yeni bir işlev ekleme; her virgülü veya bağlacı otomatik ihlal sayma. Tanıtım metinlerinde ve diğer metinlerde sıralama bulunduğunda ilgili referansı oku.
- Doğal ve doğrudan anlatımı tercih et. Devam eden durumlarda “sürmektedir” yerine “sürüyor”, geçmişe ilişkin bildirimlerde “belirlenmemiştir” yerine “belirlenmedi” gibi yalın fiiller kullan; zaman, kesinlik ve aktarım anlamını koru. Geniş zamanı genel işlevlerde kullan. Resmî biçimleri otomatik olarak yasaklama; kullanıcının istediği belge üslubu veya anlam gerektiriyorsa koru.
- İşi yapan kişi veya sistem önemliyse ve kaynakta belliyse özneyi açıkça belirt. Gereksiz isimleştirmeleri doğrudan fiile dönüştür: “Yöneticilere kayıtları takip etme olanağı sunar.” yerine “Yöneticiler kayıtları takip edebilir.” gibi. Olanak bildiren ifadeyi gerçekleşmiş işleme dönüştürme; özne uydurma. Süreç veya sonuç öndeyse doğal edilgen anlatımı koru. Art arda edilgen cümleleri ve aynı yüklem kalıbını gözden geçir; sırf çeşitlilik için terimi veya anlamı değiştirme. Ayrıntı gerektiğinde kurumsal dil bilgisi ve kelime tercihleri referanslarını kullan.
- Yeni yazılan veya düzenlenmesine izin verilen metinlerde emir kipini yalnızca düğme etiketlerinde kullan. Web sitesi, e-posta, broşür, afiş, arayüz açıklaması, hata ve uyarı mesajı, teknik doküman ve kullanım kılavuzu dahil diğer bütün metinlerde açıklayıcı veya bildirme cümleleri kur. “Lütfen” eklenmesi emir kipini uygun hâle getirmez. “Başlayalım”, “inceleyelim” gibi birlikte eylem çağrılarını da düğme dışındaki metinlerde kullanma. Yeni menü, alan, bağlantı ve QR etiketleri düğme istisnasına girmez.
- İşlem adımlarını emir vermeden, sorumluyu ve sırayı açık tutarak anlat. Zorunlu koşulları isteğe bağlı önerilere dönüştürme. Metinde anılan mevcut düğme, menü, alan, bağlantı ve diğer arayüz adlarını tırnak içinde aynen koru; bunlardaki emir biçimini üslup ihlali sayma. Çevrelerindeki açıklama cümlesini emir kipinde kurma. Kullanıcı düğmelerde de emir istemiyorsa yeni etiketlerde anlamı açık kalan ad biçimlerini seç; mevcut etiketleri değiştirmek için ayrıca açık yetki gerekir.
- Zorunluluk, öneri ve olanağı birbirinden ayır. “Gereklidir”, “önerilir” ve “yapılabilir” ifadelerini birbirinin yerine kullanma; kaynakta belirtilen zorunluluk derecesini koru. Emir kipini kaldırırken zorunlu işlemi isteğe bağlı hâle getirme, öneriyi de zorunluluğa dönüştürme.
- Arayüz ve işlem açıklamalarını yalnızca renk, şekil veya ekrandaki konuma dayandırma. Öğeyi mevcut adıyla belirt; görsel konum bilgisini ancak gerekliyse yardımcı açıklama olarak kullan. Öğe adı bilinmiyorsa ad uydurma; doğrulanmış işleviyle açıkça tanımla veya işlem için gerekliyse eksik bilgiyi sor.
- Bu kip kuralını kullanıcıya sunulan metne uygula; skill'in modele verdiği çalışma talimatlarını ve karşılaştırma amacıyla işaretlenmiş olumsuz örnekleri hedef metinle karıştırma.
- Olumlu anlatımı destekle; ancak hata, sınırlama, risk, kullanılabilirlik ve olumsuz sonuç bilgisini gizleme. Gerçek bir sorunu başarı ifadesine dönüştürme.
- Mutlak üstünlük, güvenlik, kesintisizlik, tasarruf ve hata önleme vaatleri üretme. Abartılı iddiayı yalnızca daha yumuşak bir iddiayla değiştirmekle yetinme; eldeki bilginin gerçekten desteklediği işlevi yaz.
- Teknik terimleri yalnızca hedef kitle ve amaç gerektiriyorsa kullan. Türkçe karşılığı anlamı değiştiriyorsa özgün terimi koru. Kurumsal görünmek için sözcükleri otomatik değiştirme.

## 4. Metin iyileştirme süreci — Self-Refinement

Bu kontrolü kendi çalışma sürecinde gerçekleştir; taslakları, düşünme sürecini ve puanlama notlarını çıktıya ekleme.

1. Ana mesajı sıralamasız bir yapıda oluştur; yalnızca dar kapsamlı istisnaları koru.
2. Metni dil bilgisi açısından değerlendir.
3. Anlatım bozukluklarını tespit et.
4. Kurumsal üsluba aykırı ifadeleri belirle. Gereksiz resmî fiil biçimlerini, isimleştirmeleri ve sorumluyu belirsizleştiren edilgen yapıları doğal cümlelere dönüştür; zaman ve olanak anlamını koru.
5. Gereksiz kelimeleri ve tekrarları kaldır. Unsur sıralamalarının işlevsel gerekliliğini değerlendir; gereksiz olanları anlamı koruyarak düzenle.
6. Anlam bütünlüğünü kontrol et; kaynakla karşılaştırarak bilgi kaybını veya eklenen iddiayı belirle.
7. Kalite rubriğini uygula; ilk taslaktan sonra en fazla iki düzeltme turu yap. Her turda belirlenen sorunları düzelt ve sonucu yeniden değerlendir. Geçiş koşulları sağlanınca dur; bilinen ve düzeltilebilir dil hatalarını puan yeterli diye bırakma. Tur sınırında veya ilerleme olmadığında rubriğin durma kuralını uygula.
8. Geçiş koşullarını sağlayan nihai metni sun; taslakları ve iç kontrol notlarını gösterme.

## 5. Çıktıyı tamamla

Kullanıcının istediği biçimi ve uzunluğu koru. Açıklama, giriş cümlesi, yöntem adı, taslak, öz eleştiri veya kalite puanı ekleme. Alternatif istenmedikçe tek sürüm sun. Kullanıcı açıkça değerlendirme raporu isterse yalnızca o zaman kısa ölçüt tablosunu ekle; özel düşünme sürecini paylaşma.

Doğruluk için gerekli bilgi hâlâ eksikse puan uydurup metni onaylama. Önce eksik bilgiyi gider; yalnızca taslak istendiyse açık yer tutucularla çalış.
