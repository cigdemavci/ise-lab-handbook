# W13 — Bağımsız oracle mühendisliği

[English](w13-oracle.en.md) · [Wiki](../../WIKI_TOC.md)

**Statü:** Eğitim amaçlı okuma ve alıştırma, 2026-12-09. Üretime hazır olma veya uygunluk beyanı değildir.

## Kavram

Bir testin iki parçası vardır: sisteme bir girdi vermek ve çıkan sonucun doğru olup olmadığına karar vermek. İkinci parçayı yapan mekanizmaya **test oracle'ı** denir. Bir `assert` satırı, elle hesaplanmış bir beklenen değer, bir referans uygulama ya da sonucu inceleyen bir insan, hepsi birer oracle'dır. Girdi üretmek görece kolaydır ve büyük ölçüde otomatikleştirilebilir. Asıl zor olan, her girdi için "doğru sonuç"un ne olduğunu bilmektir. Literatür buna **oracle problemi** der.

Oracle'ın değeri, test edilen koddan **bağımsız** olmasına bağlıdır. Beklenen değer, kodun şu anki çıktısına bakılarak yazılırsa test yalnızca "kod bugün ne yapıyorsa yarın da aynısını yapsın" der. Bu bir regresyon kontrolüdür, doğruluk kontrolü değildir. Kod baştan hatalıysa test o hatayı sessizce onaylar ve kalıcı hale getirir. Bağımsız bir oracle ise beklenen davranışı koddan değil, onaylanmış bir spesifikasyondan, bir fiziksel ya da matematiksel kuraldan veya kodu yazmamış birinin yargısından çıkarır.

AI-native geliştirmede bu ayrım kritik hale gelir. Bir ajan hem kodu hem testleri aynı oturumda yazdığında, testler çoğunlukla ajanın kendi yazdığı kodun davranışından türetilir. Testler geçer, kapsam yüksek görünür, ama oracle döngüseldir: hatalı bir varsayım hem koda hem teste aynı anda girer ve birbirini doğrular. "Testler yeşil" sinyali bu durumda kodun doğru olduğunu değil, yalnızca kendisiyle tutarlı olduğunu gösterir. Bu nedenle Lab'da kabul kriterleri ve beklenen sonuçlar koddan önce, spesifikasyon aşamasında ve mümkünse kodu yazmayan biri tarafından belirlenir.

## Literatürdeki yeri

Barr ve arkadaşlarının taraması oracle'ları dört gruba ayırır. **Belirtilmiş (specified) oracle'lar** beklenen davranışı formal ya da yarı formal bir spesifikasyondan, sözleşmelerden veya kabul kriterlerinden çıkarır. **Türetilmiş (derived) oracle'lar** başka bir kaynaktan yararlanır: önceki sürümün çıktısı (regresyon), aynı işi yapan başka bir uygulama (farklılık testi) veya girdiler arasındaki ilişkiler (metamorfik test). **Örtük (implicit) oracle'lar** her program için geçerli genel kuralları denetler: çökmemek, sonsuz döngüye girmemek, bellek sızdırmamak. **İnsan oracle'ı** ise diğerleri yetmediğinde devreye girer ve en pahalısıdır.

AI-native bağlamda değişen iki şey var. Birincisi, test üretimi neredeyse bedava hale geldi; bu yüzden darboğaz tamamen oracle tarafına kaydı. Liu ve arkadaşlarının EvalPlus çalışması bunun somut bir örneği: yaygın kullanılan kod üretimi benchmark'larındaki testler o kadar zayıf ki, testleri genişletince "doğru" sayılan çözümlerin önemli bir kısmının aslında hatalı olduğu ortaya çıkıyor. İkincisi, AI çıktılarının çoğunda tek bir doğru cevap yoktur. Bu durumda belirtilmiş oracle kurmak zorlaşır ve Chen ve arkadaşlarının incelediği metamorfik ilişkiler gibi türetilmiş oracle'lar öne çıkar (bkz. W41, planlanıyor).

## Uygulama rehberi

Beklenen davranışı, üretilen uygulamaya bakmadan onaylı spesifikasyondan çıkarın. Pratikte bu şu sırayı izlemek demektir: önce kabul kriterini yazın, sonra her kriter için beklenen sonucu spesifikasyondan hesaplayın, en son kodu çalıştırıp karşılaştırın. Beklenen değeri kodun çıktısından kopyaladığınız her durumu açıkça "regresyon oracle'ı" olarak etiketleyin ve doğruluk kanıtı saymayın.

Oracle'ın gerçekten bir şey yakalayıp yakalamadığını görmek için koda bilerek bir hata ekleyin (seeded defect). İyi bir oracle bu hatayı yakalamalıdır. Yakalamıyorsa ya oracle zayıftır ya da hata, kriterlerin kapsamadığı bir davranışı bozmuştur; her iki durum da kaydedilmeye değer bir bulgudur. Bu yaklaşım W15'teki mutasyon testinin küçük ölçekli, elle yapılan bir halidir.

## Alıştırma

- **Görev:** `labs/video-tracking` deposunda `SyntheticSource`, nesneleri bilinen konumlara çizer: elmalar `(32, 32)` ve `(105, 78)`, armut `(177, 40)` noktasında başlar ve her karede bir piksel sağa kayar. Bu, kodun **dışında** bilinen bir gerçektir (ground truth). Bu bilgiden yola çıkarak, `Tracker` çıktısına hiç bakmadan her kare için beklenen nesne konumlarını ve kimliklerini hesaplayan bir oracle fonksiyonu yazın. Ardından iki tür test yazın:
  1. **Bağımsız oracle testi:** Facade'ın çıktısını sizin hesapladığınız beklenen değerlerle (makul bir piksel toleransıyla) karşılaştırır.
  2. **Snapshot testi:** Facade'ın şu anki çıktısını bir dosyaya kaydeder ve sonraki çalıştırmaları bu dosyayla karşılaştırır.

  Sonra `Tracker.update` içine bir hata ekleyin. Örneğin eşleştirme koşulunu `distance <= 25 ** 2` yerine `distance <= 0` yapın; nesneler her karede bir piksel kaydığı için bu, her karede yeni kimlik verilmesine yol açar (kimlikler 1, 2, 3 yerine 4, 5, 6, … olur). Not: `2 ** 2` gibi küçük ama sıfırdan büyük bir eşik bu hatayı üretmez; seçtiğiniz hatanın davranışı gerçekten bozduğunu önce doğrulayın. Snapshot'ı hatayı ekledikten **sonra** yeniden oluşturun ve iki testin hatayı yakalayıp yakalamadığını karşılaştırın.
- **Teslim:** Oracle fonksiyonu ve iki test (`tests/` altında), hata eklenmiş ve eklenmemiş sürüm için test çıktıları ve en fazla bir sayfalık bir ADR. ADR şunu açıklamalı: hangi test hatayı yakaladı, hangisi neden yakalayamadı, ve snapshot testinin projede hangi amaçla (hangi etiketle) tutulması gerektiği.
- **Değerlendirme ölçütü:** Oracle beklenen değerleri yalnızca sahne tanımından hesaplıyor, `Tracker` veya `TrackingFacade` çıktısını kullanmıyor. Bağımsız oracle testi eklenen hatayı yakalıyor. ADR, snapshot testinin hatayı neden onayladığını oracle bağımsızlığı kavramıyla açıklıyor. Bir ajan kullanıldıysa, oracle'ın ajanın yazdığı koddan önce mi sonra mı yazıldığı belirtilmiş.
- **Ortak kurallar:** Başlangıç revizyonunu ve ortamı kaydedin. Kimlik bilgisi, özel veri veya yayımlanmamış araştırma eklemeyin. Kanıtı olmayan iddiaları INCONCLUSIVE olarak işaretleyin.

## Kaynaklar

- Barr, E. T., Harman, M., McMinn, P., Shahbaz, M., Yoo, S. (2015). [The Oracle Problem in Software Testing: A Survey](https://doi.org/10.1109/TSE.2014.2372785). *IEEE Transactions on Software Engineering*, 41(5), 507–525. — Oracle türlerinin sınıflandırması ve bu bölümün kavramsal temeli.
- Chen, T. Y., Kuo, F.-C., Liu, H., Poon, P.-L., Towey, D., Tse, T. H., Zhou, Z. Q. (2018). [Metamorphic Testing: A Review of Challenges and Opportunities](https://doi.org/10.1145/3143561). *ACM Computing Surveys*, 51(1), Article 4. — Doğru cevabın bilinmediği durumlarda türetilmiş oracle kurmanın ana yöntemi.
- Liu, J., Xia, C. S., Wang, Y., Zhang, L. (2023). [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](https://arxiv.org/abs/2305.01210). *NeurIPS 2023*. — Zayıf oracle'ların AI tarafından üretilen kodun doğruluğunu nasıl olduğundan iyi gösterdiğine dair ampirik kanıt.

Alıştırma bir öğretim önerisidir, raporlanmış bir deney sonucu değildir. Kaynaklar kavramsal ve ampirik arka plan sağlar; alıştırmanın her bağlamda etkili olduğunun kanıtı değildir.
