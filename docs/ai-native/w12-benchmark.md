# W12 — Benchmark mühendisliği

[English](w12-benchmark.en.md) · [Wiki](../../WIKI_TOC.md)

**Statü:** Eğitim amaçlı okuma ve alıştırma, 2026-12-09. Üretime hazır olma veya uygunluk beyanı değildir.

## Kavram

Bir benchmark, birden fazla sistemi aynı koşullarda karşılaştırmak için hazırlanmış, sabit bir görev ve değerlendirme kümesidir. W11'deki eval seti bir ekibin kendi sistemini geliştirirken kullandığı iç bir araçtır; benchmark ise genellikle paylaşılır, yayımlanır ve sistemler arasında sıralama yapmak için kullanılır. Bu fark sorumluluğu büyütür: bir benchmark'taki hata yalnızca bir ekibi değil, o benchmark'a güvenerek karar veren herkesi yanıltır.

Benchmark mühendisliği, bir benchmark'ın gerçekten ölçtüğünü iddia ettiği şeyi ölçmesini sağlama işidir. Üç tipik sorun vardır. **Geçerlilik (validity):** Görev tanımı belirsiz olabilir, kabul testleri doğru çözümü reddedebilir ya da yanlış çözümü kabul edebilir. **Sızıntı ve kontaminasyon (leakage, contamination):** Görevlerin çözümleri, değerlendirilen modelin eğitim verisinde yer almış olabilir; bu durumda benchmark yeteneği değil ezberi ölçer. **Oracle belirsizliği:** Birden fazla doğru çözümün olduğu görevlerde testler yalnızca birini kabul edebilir.

Bu sorunlar AI-native bağlamda hem daha sık hem daha önemlidir. Ajanlar ve modeller hakkındaki kamuoyu iddialarının büyük kısmı birkaç benchmark'taki skorlara dayanır. Bu skorlar şirket duyurularında, satın alma kararlarında ve araştırma makalelerinde kullanılır. Bir öğrencinin bir benchmark sonucunu okurken sorması gereken ilk soru "bu skor neyi ölçüyor ve neyi ölçmüyor?" olmalıdır.

## Literatürdeki yeri

Yazılım mühendisliğinde benchmark kültürü uzun süredir vardır: hata yerelleştirme ve onarım araştırmaları için hazırlanmış gerçek hata koleksiyonları bunun örnekleridir. Bu koleksiyonlardan öğrenilen ders, her görevin yeniden üretilebilir olması (sabit revizyon, sabit ortam) ve her görevin "önce başarısız, düzeltmeden sonra başarılı" olan testlerle doğrulanmasıdır.

AI-native dönemin en etkili kodlama benchmark'ı SWE-bench'tir. Jimenez ve arkadaşları 12 popüler Python deposundaki gerçek GitHub issue'larını ve bunları kapatan pull request'leri kullanarak yaklaşık 2.300 görev oluşturdu; her görev, düzeltmeden önce başarısız olan ve sonra geçen testlerle doğrulanır. Aynı dönemde Liu ve arkadaşlarının EvalPlus çalışması, yaygın bir kod üretimi benchmark'ındaki testleri otomatik üretilen girdilerle yaklaşık 80 kat genişletti ve "doğru" kabul edilen çözümlerin önemli bir kısmının aslında hatalı olduğunu, pass@k skorlarının yüzde 19–29'a varan oranlarda düştüğünü gösterdi. Sainz ve arkadaşları ise veri kontaminasyonunun boyutunun genellikle bilinmediğini ve her benchmark için ayrıca ölçülmesi gerektiğini savunur. Bu üç çalışma birlikte okunduğunda şu sonuç çıkar: bir benchmark'ın değeri, görevlerinin gerçekçiliği kadar testlerinin gücüne ve verinin "temiz" olup olmadığına da bağlıdır.

## Uygulama rehberi

Benchmark'a görev eklemeden önce her görevin geçerliliğini denetleyin: görev metni tek başına anlaşılır mı, kabul testleri referans çözümle geçiyor ve referans çözüm olmadan kalıyor mu, makul alternatif bir çözümü haksız yere reddeden bir test var mı? Sızıntı riskini kaydedin: görevin çözümü herkese açık bir depoda veya web'de yayımlanmış mı, ne zamandan beri? Oracle belirsizliği olan görevleri ya testlerini genişleterek düzeltin ya da benchmark'tan çıkarın ve çıkarma gerekçesini raporlayın.

Benchmark'ı sürümleyin. Görev eklendiğinde, çıkarıldığında veya bir testi değiştiğinde sürüm numarası değişmeli ve skorlar yalnızca aynı sürüm üzerinde karşılaştırılmalıdır. Her sonuç raporunda benchmark sürümünü, dışlanan görevleri ve gerekçelerini belirtin.

## Alıştırma

- **Görev:** `labs/video-tracking` deposu için 5 görevlik küçük bir benchmark hazırlayın. Her görev bir issue metni, sabit bir başlangıç revizyonu, bir referans çözüm ve gizli tutulacak kabul testlerinden oluşsun. Görevler gerçekçi olmalı: bir hata düzeltmesi, bir davranış değişikliği, yeni bir olay türü gibi. Sonra her görevi denetleyin:
  1. Kabul testleri başlangıç revizyonunda kalıyor ve referans çözümle geçiyor mu?
  2. Görev metninde testlerin beklediği ama metinde söylenmeyen bir ayrıntı var mı?
  3. Testlerin reddettiği ama makul sayılabilecek alternatif bir çözüm yazılabiliyor mu? En az bir görev için böyle bir çözüm yazmayı deneyin.
  4. Kontaminasyon riski: Bu depo herkese açık olduğu için, referans çözüm veya benzeri bir değişiklik modelin eğitim verisinde yer almış olabilir mi?
- **Teslim:** Benchmark dosyaları (görev metinleri, revizyonlar, testler), her görev için doldurulmuş bir denetim tablosu, sürüm numarası ve dışlanan görevlerin gerekçeleri. Benchmark'ın neyi ölçtüğünü ve neyi ölçmediğini açıklayan en fazla bir sayfalık bir not.
- **Değerlendirme ölçütü:** Her görev için "önce kalıyor, sonra geçiyor" kanıtı var. Denetimde en az bir sorun bulunmuş ve nasıl çözüldüğü (test genişletme, metin netleştirme veya dışlama) kaydedilmiş. Kontaminasyon riski görmezden gelinmemiş ve açıkça değerlendirilmiş. Not, bu benchmark'ın sonuçlarının hangi iddialar için kullanılamayacağını belirtiyor.
- **Ortak kurallar:** Başlangıç revizyonunu ve ortamı kaydedin. Kimlik bilgisi, özel veri veya yayımlanmamış araştırma eklemeyin. Kanıtı olmayan iddiaları INCONCLUSIVE olarak işaretleyin.

## Kaynaklar

- Jimenez, C. E., Yang, J., Wettig, A., Yao, S., Pei, K., Press, O., Narasimhan, K. (2024). [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770) *ICLR 2024*. — Gerçek issue'lardan depo düzeyinde benchmark oluşturma yöntemi.
- Liu, J., Xia, C. S., Wang, Y., Zhang, L. (2023). [Is Your Code Generated by ChatGPT Really Correct? Rigorous Evaluation of Large Language Models for Code Generation](https://arxiv.org/abs/2305.01210). *NeurIPS 2023*. — Zayıf benchmark testlerinin skorları nasıl şişirdiğine dair ampirik kanıt.
- Sainz, O., Campos, J., García-Ferrero, I., Etxaniz, J., Lopez de Lacalle, O., Agirre, E. (2023). [NLP Evaluation in trouble: On the Need to Measure LLM Data Contamination for each Benchmark](https://doi.org/10.18653/v1/2023.findings-emnlp.722). *Findings of EMNLP 2023*. — Kontaminasyonun tanımı ve her benchmark için ölçülmesi gerektiği.

Alıştırma bir öğretim önerisidir, raporlanmış bir deney sonucu değildir. Kaynaklar kavramsal ve ampirik arka plan sağlar; alıştırmanın her bağlamda etkili olduğunun kanıtı değildir.
