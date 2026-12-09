# W11 — Değerlendirme odaklı geliştirme

[English](w11-eval-driven.en.md) · [Wiki](../../WIKI_TOC.md)

**Statü:** Eğitim amaçlı okuma ve alıştırma, 2026-12-09. Üretime hazır olma veya uygunluk beyanı değildir.

## Kavram

Değerlendirme odaklı geliştirme (eval-driven development), test güdümlü geliştirmenin (TDD) olasılıksal sistemlere uyarlanmış halidir. TDD'de önce başarısız olan bir test yazılır, sonra testi geçiren kod. Eval odaklı geliştirmede ise önce bir **değerlendirme seti** (eval set) ve bir **kabul eşiği** belirlenir; sistemde yapılan her değişiklik (prompt, model, araç, ajan talimatı) bu set üzerinde ölçülür ve eşiği geçmeyen değişiklik kabul edilmez. Fark şudur: bir unit test ya geçer ya kalır, ama bir eval seti bir oran üretir. "Görevlerin yüzde kaçında doğru sonuç" sorusu, tek bir doğru/yanlış sorusunun yerini alır.

Bu yaklaşımın gücü sıralamadan gelir. Eval seti ve eşik değişiklik yapılmadan **önce** donduruluyorsa, ölçüm sonradan uydurulamaz. Tersi durumda, yani önce sistemi iyileştirip sonra ölçüt seçtiğimizde, farkında olmadan sistemin iyi göründüğü örnekleri seçme eğilimi doğar. Aynı nedenle eval seti ikiye ayrılır: geliştirme sırasında bakılan **geliştirme (dev) seti** ve yalnızca en sonda bir kez çalıştırılan **ayrılmış (held-out) set**. Dev seti üzerinde defalarca iyileştirme yapmak, sistemi o örneklere uydurur (overfitting); bunu fark etmenin tek yolu, hiç bakılmamış örneklerdeki performansı ölçmektir.

AI-native geliştirmede bu disiplin özellikle önemlidir, çünkü ajanlarla çalışırken yapılan değişikliklerin çoğu kod değil, metindir: bir prompt'un bir cümlesi, `AGENTS.md`'deki bir kural, bir araç açıklaması. Bu değişikliklerin etkisi sezgiyle tahmin edilemez. Bir cümle eklemek bir görevde başarıyı artırırken başka bir görevde düşürebilir. Eval seti, bu değişiklikleri "daha iyi hissettiriyor" yerine ölçülmüş kanıtla değerlendirmenin aracıdır.

## Literatürdeki yeri

Klasik yazılım mühendisliğinde bu fikrin karşılığı kabul testi ve regresyon testidir: kabul kriterleri önceden yazılır, her değişiklikten sonra regresyon paketi çalıştırılır. Makine öğrenmesinde ise eğitim/doğrulama/test ayrımı ve test setine yalnızca en sonda bakma kuralı onlarca yıllık bir pratiktir. Eval odaklı geliştirme bu ikisini birleştirir.

Büyük dil modelleri için değerlendirme literatürü iki önemli ders verir. Birincisi, kod üretiminde başarının tek denemeyle değil, birden fazla örnek üzerinden ölçülmesi gerektiğidir; Chen ve arkadaşlarının HumanEval çalışması bunun için pass@k ölçütünü ve yansız bir tahmin yöntemini önerir. İkincisi, tek bir ölçütün yanıltıcı olduğudur; Liang ve arkadaşlarının HELM çalışması doğruluğun yanında kalibrasyon, sağlamlık, adalet ve verimlilik gibi birden çok boyutun birlikte raporlanmasını savunur. NIST'in Üretken AI profili de değerlendirmeyi bir kerelik bir faaliyet değil, yaşam döngüsü boyunca süren bir risk yönetimi etkinliği olarak tanımlar.

## Uygulama rehberi

Etiketli bir değerlendirme seti ve kabul eşiğini, herhangi bir iyileştirme yapmadan önce dondurun ve sürümleyin. Seti geliştirme ve ayrılmış olarak ikiye ayırın; ayrılmış seti yalnızca nihai karar için, bir kez çalıştırın. Her eval örneği için girdiyi, beklenen sonucu (veya beklenen sonucu denetleyen kuralı) ve bu beklentinin kaynağını (hangi spesifikasyon maddesi) kaydedin.

Eşik belirlerken yalnızca ortalama başarıya bakmayın. Kritik örnekler için "bu örnekler her zaman geçmeli" türünden ayrı bir kural koyun; ortalama %90 başarı, en önemli üç senaryonun hepsinde başarısız olmayı gizleyebilir. Stokastik sistemlerde her örneği birden çok kez çalıştırın (bkz. W14).

## Alıştırma

- **Görev:** `labs/video-tracking` deposunda takip davranışını tanımlayan küçük bir eval seti oluşturun. Her örnek bir sahne (kare dizisi ve her karedeki tespitler) ile beklenen olay dizisinden (`created`, `moved`, `lost`, `recovered`, `removed`) oluşsun. Örnekleri `Tracker.update`'e doğrudan tespit listesi vererek üretebilirsiniz. En az 10 örnek yazın: tek nesne, iki aynı tür nesne, bir karede kaybolup geri gelen nesne, `max_missed` sınırını aşan nesne, birbirine yakın geçen iki nesne gibi. Beklenen olayları yalnızca spesifikasyondan ve olay tanımlarından çıkarın. Seti 6 geliştirme, 4 ayrılmış örnek olarak bölün ve commit'leyin. Ardından bir ajandan, yalnızca geliştirme setini göstererek, takipçinin bir davranışını iyileştirmesini isteyin (örneğin birbirine yakın geçen nesnelerde kimliklerin karışmaması). Ajanın değişikliğinden sonra önce geliştirme setini, en son bir kez ayrılmış seti çalıştırın.
- **Teslim:** Eval seti dosyası ve çalıştırıcısı; eval setinin dondurulduğu commit ile ajan değişikliğinin commit'i (sıralamanın kanıtı); geliştirme ve ayrılmış set sonuçları; en fazla bir sayfalık bir ADR.
- **Değerlendirme ölçütü:** Eval seti ajan değişikliğinden önceki bir commit'te dondurulmuş. Her örneğin beklenen sonucu bir spesifikasyon maddesine bağlanmış. Ayrılmış set yalnızca bir kez çalıştırılmış ve sonucu, kötü olsa bile, değiştirilmeden raporlanmış. ADR, geliştirme ve ayrılmış set sonuçları arasındaki farkı yorumluyor ve değişikliğin kabul edilip edilmeyeceğine eşik üzerinden karar veriyor.
- **Ortak kurallar:** Başlangıç revizyonunu ve ortamı kaydedin. Kimlik bilgisi, özel veri veya yayımlanmamış araştırma eklemeyin. Kanıtı olmayan iddiaları INCONCLUSIVE olarak işaretleyin.

## Kaynaklar

- Chen, M. et al. (2021). [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374). arXiv:2107.03374. — HumanEval ve pass@k ölçütü; kod üretiminde birden çok örnekle değerlendirmenin temeli.
- Liang, P. et al. (2023). [Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110). *Transactions on Machine Learning Research*. — Çok boyutlu ve standartlaştırılmış değerlendirme ilkeleri.
- NIST (2024). [Artificial Intelligence Risk Management Framework: Generative AI Profile (NIST AI 600-1)](https://doi.org/10.6028/NIST.AI.600-1). — Kamu kurumu rehberi (hakemli yayın değil); değerlendirmeyi yaşam döngüsü boyunca süren bir risk yönetimi etkinliği olarak konumlandırır.

Alıştırma bir öğretim önerisidir, raporlanmış bir deney sonucu değildir. Kaynaklar kavramsal ve ampirik arka plan sağlar; alıştırmanın her bağlamda etkili olduğunun kanıtı değildir.
