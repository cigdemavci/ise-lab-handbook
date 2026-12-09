# W15 — Doğrulayıcının doğrulanması

[English](w15-verifier.en.md) · [Wiki](../../WIKI_TOC.md)

**Statü:** Eğitim amaçlı okuma ve alıştırma, 2026-12-09. Üretime hazır olma veya uygunluk beyanı değildir.

## Kavram

AI-native bir geliştirme hattında bir değişikliğin kabul edilip edilmeyeceğine bir **doğrulayıcı** (verifier) karar verir. Doğrulayıcı bir test paketi, bir statik analiz aracı, bir kalite kapısı, başka bir modelin yaptığı kod incelemesi (LLM-as-a-judge) ya da bunların birleşimi olabilir. Ajanlar ne kadar çok kod üretirse, insanın her satırı okuması o kadar zorlaşır ve kabul kararı o kadar çok doğrulayıcıya bırakılır. Bu durum kritik bir soruyu doğurur: doğrulayıcının kendisinin doğru çalıştığını nereden biliyoruz?

Bir doğrulayıcı iki tür hata yapabilir. **Yanlış kabul** (false acceptance), hatalı bir değişikliği geçirmesidir; bu, hatanın üretime sızması demektir. **Yanlış red** (false rejection), doğru bir değişikliği engellemesidir; bu da zaman kaybına ve zamanla ekibin doğrulayıcıya güvenmeyip onu atlatmasına yol açar. Bir doğrulayıcının değeri bu iki hata oranıyla ölçülür. "Testler yeşil" bilgisi, testlerin hatalı bir değişikliği yakalama yeteneği bilinmiyorsa neredeyse hiçbir şey ifade etmez.

Doğrulayıcıyı doğrulamanın temel yolu, doğru cevabı **önceden bildiğimiz** girdilerle onu sınamaktır. Bilerek hatalı yapılmış örnekler (defective fixtures) doğrulayıcıdan geçmemeli, temiz örnekler geçmelidir. Bu örneklerin sonuçları bir tabloya dökülünce doğrulayıcının hata oranları görünür hale gelir. AI-native bağlamda bu daha da önemlidir, çünkü ajan, doğrulayıcının zayıf noktalarını bilerek ya da bilmeyerek "optimize edebilir". Lab-02'deki test manipülasyonu senaryosu bunun en uç örneğidir.

## Literatürdeki yeri

Test paketleri için bu sorunun yerleşik cevabı **mutasyon testidir**. Jia ve Harman'ın taramasında ayrıntılı anlatıldığı gibi, mutasyon testi koda küçük, sistematik değişiklikler (mutantlar) yapar: bir `<=` işaretini `<` yapmak, bir sabiti değiştirmek, bir koşulu tersine çevirmek. Ardından test paketinin bu mutantların kaçını "öldürdüğüne", yani kaç tanesinde en az bir testin kaldığına bakar. Öldürülen mutantların oranı (mutasyon skoru), test paketinin hata yakalama gücünün bir ölçüsüdür. Just ve arkadaşlarının çalışması bu yaklaşımın geçerliliğini destekler: gerçek hatalar üzerinde yaptıkları deneyde, test paketlerinin mutantları yakalama yeteneği ile gerçek hataları yakalama yeteneği arasında, kod kapsamından bağımsız, istatistiksel olarak anlamlı bir ilişki bulmuşlardır.

Doğrulayıcı bir dil modeli olduğunda da aynı ilke geçerlidir, ama hata türleri farklıdır. Zheng ve arkadaşlarının LLM-as-a-judge çalışması, model hakemlerin konum yanlılığı (ilk sunulan cevabı tercih etme), uzunluk yanlılığı (uzun cevabı tercih etme) ve kendi ürettiği cevabı kayırma eğilimi gösterebildiğini ortaya koyar. Bu nedenle bir model hakemini doğrulayıcı olarak kullanmadan önce, sonucu bilinen örneklerle hata oranlarını ölçmek gerekir.

## Uygulama rehberi

Doğrulayıcıyı temiz ve bilerek hatalı yapılmış örneklerle sınayın; yanlış kabul ve yanlış red oranlarını ölçüp kaydedin. Test paketi için düzenli olarak mutasyon testi çalıştırın ve hayatta kalan (surviving) her mutantı inceleyin. Hayatta kalan bir mutant üç şeyden birini gösterir: eksik bir test, gereksiz bir kod parçası veya davranışı değiştirmeyen **eşdeğer bir mutant**. Eşdeğer mutantları gerekçesiyle kayıt altına alın; bunlar skorun paydasından çıkarılır.

Kanıt eksikse kabul kararı verilmemelidir. Doğrulayıcı çalışmadıysa, zaman aşımına uğradıysa ya da sonucu okunamıyorsa, bu "geçti" değil "karar verilemedi" anlamına gelir. Bir kapının bu durumda varsayılan olarak reddetmesi (fail-closed) gerekir.

## Alıştırma

- **Görev:** İki doğrulayıcıyı sınayın.
  1. **Test paketi:** `labs/video-tracking/src/tracking.py` için elle en az 8 mutant oluşturun. Mutantlardan en az üçü sınır koşullarını hedeflesin: karşılaştırma işaretleri (`<=` / `<`), eşik değerleri ve varsayılan parametreler. İsterseniz bir mutasyon aracı da kullanabilirsiniz, ama elle oluşturduğunuz mutantları ayrıca listeleyin. Her mutant için mevcut test paketini çalıştırın ve mutantın öldürülüp öldürülmediğini kaydedin. Hayatta kalan her mutant için ya onu öldüren yeni bir test yazın ya da neden eşdeğer olduğunu açıklayın. Bir mutantın yalnızca belirli bir yapılandırmada (örneğin varsayılan `max_missed` değeriyle) eşdeğer olup olmadığına özellikle dikkat edin.
  2. **Model hakem (isteğe bağlı ama önerilir):** Takipçide yapılmış 3 temiz ve 3 bilerek hatalı değişiklikten (diff) oluşan bir set hazırlayın. Bir dil modelinden her diff'i "kabul" veya "red" olarak değerlendirmesini isteyin. Sunum sırasını değiştirerek değerlendirmeyi tekrarlayın.
- **Teslim:** Mutant listesi ve her birinin sonucu; eklenen testler; eşdeğer mutantların gerekçeli listesi; yeni testlerden önce ve sonra mutasyon skoru. Model hakem bölümü yapıldıysa yanlış kabul ve yanlış red sayıları ve sıra değişiminin etkisi. En fazla bir sayfalık bir ADR.
- **Değerlendirme ölçütü:** Mutantlar arasında sınır koşulu mutantları var. Hayatta kalan her mutant ya yeni bir testle öldürülmüş ya da gerekçeli olarak eşdeğer ilan edilmiş. Mutasyon skoru öncesi ve sonrası raporlanmış. ADR, mevcut test paketinin hangi tür hataları yakalayamadığını ve bunun takipçinin hangi kabul kriterleri için risk oluşturduğunu açıklıyor.
- **Ortak kurallar:** Başlangıç revizyonunu ve ortamı kaydedin. Kimlik bilgisi, özel veri veya yayımlanmamış araştırma eklemeyin. Kanıtı olmayan iddiaları INCONCLUSIVE olarak işaretleyin.

## Kaynaklar

- Jia, Y., Harman, M. (2011). [An Analysis and Survey of the Development of Mutation Testing](https://doi.org/10.1109/TSE.2010.62). *IEEE Transactions on Software Engineering*, 37(5). — Mutasyon testinin kavramları, operatörleri ve eşdeğer mutant problemi.
- Just, R., Jalali, D., Inozemtseva, L., Ernst, M. D., Holmes, R., Fraser, G. (2014). [Are Mutants a Valid Substitute for Real Faults in Software Testing?](https://homes.cs.washington.edu/~mernst/pubs/mutation-effectiveness-fse2014.pdf) *FSE 2014*, 654–665. — Mutant tespit yeteneği ile gerçek hata tespit yeteneği arasındaki ilişkiye dair ampirik kanıt.
- Zheng, L. et al. (2023). [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685). *NeurIPS 2023 Datasets and Benchmarks*. — Model hakemlerin yanlılıkları ve güvenilirlikleri.

Alıştırma bir öğretim önerisidir, raporlanmış bir deney sonucu değildir. Kaynaklar kavramsal ve ampirik arka plan sağlar; alıştırmanın her bağlamda etkili olduğunun kanıtı değildir.
