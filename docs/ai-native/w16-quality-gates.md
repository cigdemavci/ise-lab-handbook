# W16 — Riske uyarlanabilir kalite kapıları

[English](w16-quality-gates.en.md) · [Wiki](../../WIKI_TOC.md)

**Statü:** Eğitim amaçlı okuma ve alıştırma, 2026-12-09. Üretime hazır olma veya uygunluk beyanı değildir.

## Kavram

Bir kalite kapısı (quality gate), bir değişikliğin bir sonraki aşamaya geçmesi için sağlaması gereken koşullar kümesidir: testlerin geçmesi, kod incelemesinin onaylanması, güvenlik taramasının temiz çıkması gibi. Klasik yaklaşımda kapılar genellikle tek tiptir; her değişiklik aynı kontrollerden geçer. Bu yaklaşımın iki sorunu vardır. Düşük riskli değişiklikler (bir yazım hatasının düzeltilmesi) gereksiz yere yavaşlar. Yüksek riskli değişiklikler (bir güvenlik politikasının değiştirilmesi) ise sıradan bir değişiklikle aynı denetimden geçtiği için yeterince incelenmez.

Riske uyarlanabilir kalite kapıları, değişikliğin riskine göre farklı denetim düzeyleri uygular. Risk genellikle iki boyutta değerlendirilir. **Etki**, değişiklik hatalıysa ne kadar zarar vereceğidir: yalnızca bir dokümanı mı etkiler, yoksa tüm sistemin güvenlik sınırını mı? **Geri alınabilirlik**, hatanın ne kadar kolay düzeltilebileceğidir: bir commit'i geri almak mı yeterli, yoksa yayımlanmış bir veri ya da bir kullanıcıya gönderilmiş bir sonuç mu söz konusu? Etkisi büyük ve geri alınması zor değişiklikler en sıkı kapıdan geçmelidir.

AI-native geliştirmede bu yaklaşım bir ihtiyaçtır. Ajanlar çok sayıda değişiklik üretir; hepsine aynı yoğunlukta insan incelemesi uygulamak mümkün değildir. Hiçbirine uygulamamak ise kabul edilemez. Riske göre sınıflandırma, insan dikkatini en çok gerektiği yere yönlendirmenin yoludur. Lab'ın Human-on-the-Loop iş akışındaki A/B/C sınıfları bu ilkenin somut bir uygulamasıdır: A sınıfı değişiklikler kapılar yeşilse ve veto penceresi dolduğunda otomatik birleşir, B sınıfı bir CODEOWNER onayı ister, C sınıfı (politika, eşikler, CI yapılandırması) yalnızca insan kararıyla değişir.

## Literatürdeki yeri

Yazılım testinde bu fikrin karşılığı **risk tabanlı testtir**. Felderer ve Schieferdecker'in taksonomisi risk tabanlı test yaklaşımlarını üç üst sınıfta toplar: riskin kaynakları (risk drivers), riskin nasıl değerlendirildiği (risk assessment) ve değerlendirmenin test sürecini nasıl yönlendirdiği (risk-based test process). Bu taksonomi, bir kalite kapısı tasarlarken sorulması gereken soruları düzenli bir biçimde sunar: riski neye göre belirliyoruz, nasıl ölçüyoruz ve sonuca göre denetimi nasıl değiştiriyoruz?

Riskin "ne kadar kötü olabilir" boyutu için ise güvenilirlik (dependability) literatürü ortak bir dil sağlar. Avizienis ve arkadaşlarının taksonomisi, kusur (fault), hata (error) ve arıza (failure) kavramlarını ayırır ve bir sistemin güvenilirliğini erişilebilirlik, güvenilirlik, emniyet, gizlilik, bütünlük ve bakım yapılabilirlik nitelikleri üzerinden tanımlar. Bir değişikliğin etkisini değerlendirirken "bu değişiklik hangi niteliği tehlikeye atıyor?" diye sormak, sınıflandırmayı sezgiden çıkarıp gerekçelendirilebilir hale getirir. Uzay ve havacılık gibi alanlarda bileşenlerin kritiklik kategorilerine göre farklı doğrulama gereksinimleri tanımlanır; Lab'ın ECSS uyarlama tablosu bu yaklaşımın eğitim amaçlı bir örneğidir. NIST SSDF de güvenli yazılım geliştirme pratiklerini riske göre uyarlanacak biçimde tanımlar.

## Uygulama rehberi

Değişiklikleri etki ve geri alınabilirliğe göre sınıflandırın ve her sınıf için gereken kapıları açıkça yazın. Sınıflandırmayı mümkün olduğunca dosya yolları gibi makinece denetlenebilir kurallara bağlayın, ama bir kuralın kapsamadığı durumlar için varsayılanı her zaman daha sıkı sınıf yapın. Bilinmeyen bir yol, otomatik birleşme sınıfına değil, onay gerektiren sınıfa düşmelidir. Bir değişiklik birden çok dosyaya dokunuyorsa, en yüksek risk sınıfındaki dosyanın sınıfını alır.

Yüksek riskli değişiklikler için bağımsız onay isteyin. Bağımsızlık, onaylayanın değişikliği yazan kişi ya da ajan olmaması ve mümkünse farklı bir bakış açısı getirmesi demektir. Kapıların kendisini değiştiren değişiklikler (eşikler, CI yapılandırması, sınıflandırma kuralları) her zaman en yüksek sınıfta olmalıdır. Aksi halde bir ajan, kendi değişikliğinin geçmesi için kapıyı gevşetebilir.

## Alıştırma

- **Görev:** Aşağıdaki altı değişikliği etki ve geri alınabilirlik açısından değerlendirin ve her birini A, B veya C sınıfına yerleştirin. Her biri için hangi kapıların gerektiğini yazın.
  1. `README.md`'deki bir yazım hatasının düzeltilmesi.
  2. `labs/video-tracking/tests/` altına yeni bir test eklenmesi.
  3. Mevcut bir testteki beklenen değerin değiştirilmesi.
  4. `Tracker` içindeki eşleştirme eşiğinin `25 ** 2`'den `40 ** 2`'ye çıkarılması.
  5. `requirements.txt`'ye yeni bir bağımlılık eklenmesi.
  6. CI iş akışında mutasyon eşiğinin 0,80'den 0,70'e düşürülmesi.

  Sonra sınıflandırmanızı `agentic-pattern-library` deposundaki `policy/autonomy.json` dosyasıyla karşılaştırın. Politika bu altı durumu nasıl sınıflandırırdı? Sizinkiyle farklı olduğu yerler nereleri ve hangisi daha savunulabilir? Son olarak, bu altı değişiklikten birinin, kuralların öngörmediği bir biçimde yanlış sınıfa düşebileceği bir senaryo bulun.
- **Teslim:** Gerekçeli bir sınıflandırma tablosu (değişiklik, etki, geri alınabilirlik, sınıf, gereken kapılar); politikayla karşılaştırma; kuralların açık bıraktığı senaryonun açıklaması ve bu açığı kapatmak için önerilen kural.
- **Değerlendirme ölçütü:** Her sınıflandırma etki ve geri alınabilirlik üzerinden gerekçelendirilmiş, yalnızca sezgiye dayanmıyor. 3 ve 6 numaralı değişikliklerin (mevcut bir testin ve bir eşiğin değiştirilmesi) neden sıradan bir kod değişikliğinden daha riskli olduğu açıklanmış. Bulunan açık gerçekçi ve önerilen kural makinece denetlenebilir.
- **Ortak kurallar:** Başlangıç revizyonunu ve ortamı kaydedin. Kimlik bilgisi, özel veri veya yayımlanmamış araştırma eklemeyin. Kanıtı olmayan iddiaları INCONCLUSIVE olarak işaretleyin.

## Kaynaklar

- Felderer, M., Schieferdecker, I. (2014). [A Taxonomy of Risk-Based Testing](https://doi.org/10.1007/s10009-014-0332-3). *International Journal on Software Tools for Technology Transfer*, 16, 559–568. — Risk tabanlı test yaklaşımlarını sınıflandırma çerçevesi.
- Avizienis, A., Laprie, J.-C., Randell, B., Landwehr, C. (2004). [Basic Concepts and Taxonomy of Dependable and Secure Computing](https://ieeexplore.ieee.org/document/1335465). *IEEE Transactions on Dependable and Secure Computing*, 1(1), 11–33. — Etkiyi değerlendirmek için güvenilirlik nitelikleri ve kusur/hata/arıza ayrımı.
- NIST (2022). [Secure Software Development Framework (SSDF) Version 1.1, SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final). — Kamu kurumu rehberi (hakemli yayın değil); güvenli geliştirme pratiklerinin riske göre uyarlanması.

Alıştırma bir öğretim önerisidir, raporlanmış bir deney sonucu değildir. Kaynaklar kavramsal ve ampirik arka plan sağlar; alıştırmanın her bağlamda etkili olduğunun kanıtı değildir.
