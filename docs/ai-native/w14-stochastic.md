# W14 — Stokastik regresyon

[English](w14-stochastic.en.md) · [Wiki](../../WIKI_TOC.md)

**Statü:** Eğitim amaçlı okuma ve alıştırma, 2026-12-09. Üretime hazır olma veya uygunluk beyanı değildir.

## Kavram

Klasik regresyon testi deterministik bir varsayıma dayanır: aynı kod, aynı girdiyle her çalıştırıldığında aynı sonucu verir. Bu yüzden bir test bir kez geçtiyse, kod değişmediği sürece geçmeye devam etmesi beklenir. Bir dil modeli veya ajan içeren sistemlerde bu varsayım geçerli değildir. Aynı görev, aynı prompt ve aynı modelle beş kez çalıştırıldığında üç kez başarılı, iki kez başarısız olabilir. Sıcaklık (temperature) sıfıra çekilse bile bu durum ortadan kalkmaz, çünkü sağlayıcı tarafındaki toplu işleme (batching), donanım farkları ve model güncellemeleri çıktıyı değiştirebilir.

Bu durumda "regresyon var mı?" sorusu bir istatistik sorusuna dönüşür. Tek bir çalıştırmanın sonucu neredeyse hiçbir şey söylemez. Yeni bir prompt'la görev bir kez başarısız olduysa, bu bir regresyon da olabilir, şanssız bir deneme de. Doğru soru şudur: aynı koşullarda tekrarlanan denemelerde başarı oranı ne, bu orandaki belirsizlik ne kadar ve yeni yapılandırma eskisinden anlamlı biçimde kötü mü?

Burada iki farklı ölçü ayrılmalıdır. **pass@k**, k denemeden **en az birinin** başarılı olma olasılığıdır; "sistem bu görevi yapabiliyor mu?" sorusunu cevaplar. **pass^k** ise k denemenin **hepsinin** başarılı olma olasılığıdır; "sisteme bu görevi her seferinde güvenebilir miyim?" sorusunu cevaplar. Üretimde bir ajan genellikle tek bir denemeyle çalışır ve kullanıcı her seferinde doğru sonuç bekler; bu yüzden güvenilirlik için ilgili ölçü pass^k'dır. Tek denemede %85 başarılı bir sistemin beş ardışık denemenin hepsinde başarılı olma olasılığı, denemeler bağımsızsa yalnızca 0,85⁵ ≈ %44'tür.

## Literatürdeki yeri

Klasik yazılım mühendisliğinde bu problemin yakın akrabası **kararsız (flaky) testlerdir**: kod değişmediği halde bazen geçip bazen kalan testler. Parry ve arkadaşlarının taraması, kararsızlığın tipik nedenlerini (eşzamanlılık, test sırası bağımlılığı, zamanlama, dış kaynaklar) ve tespit yöntemlerini (testi tekrar tekrar çalıştırmak, sırayı değiştirmek) sistematik olarak inceler. Bu literatürün AI-native bağlama verdiği en önemli ders şudur: bir testin sonucu değişkense, önce bu değişkenliğin kaynağını bulmak gerekir. Değişkenlik testin kendisinden mi geliyor (kararsız test), yoksa test edilen sistemin doğasından mı (stokastik sistem)? İkisi farklı çözümler gerektirir: kararsız test düzeltilir, stokastik sistem ise istatistiksel olarak değerlendirilir.

AI tarafında Chen ve arkadaşları pass@k ölçütünü ve yansız tahminini tanımladı. Yao ve arkadaşlarının τ-bench çalışması ise güvenilirlik için pass^k ölçütünü önerdi ve en güçlü modellerin bile tek denemede görevlerin yarısından azını çözdüğünü, sekiz denemenin hepsinde başarılı olma oranının bazı alanlarda %25'in altına düştüğünü gösterdi. Bu sonuç, "model bu görevi yapabiliyor" ile "model bu görevi güvenilir biçimde yapıyor" arasındaki farkın ne kadar büyük olabileceğini somutlaştırır.

## Uygulama rehberi

Sabit bir yapılandırmayla (model sürümü, prompt, araçlar, ortam) tekrarlı denemeler yapın. Her görev için yalnızca en iyi sonucu değil, tüm denemelerin sonucunu raporlayın: başarı oranı, bu oranın güven aralığı ve tüm denemelerin başarılı olma sıklığı. Az sayıda denemede oranlar çok oynaktır; 5 denemede 4 başarı, gerçek başarı oranının yaklaşık %38 ile %96 arasında herhangi bir yerde olmasıyla uyumludur (%95 Wilson aralığı). Bu belirsizliği raporlamak, tek bir yüzde vermekten daha dürüsttür.

Regresyon kapısı kurarken eşiği bu belirsizliği hesaba katarak belirleyin. "pass^5 değeri tabanın altına düşerse reddet" kuralı, taban ile aday arasındaki fark gürültüden büyük değilse yanlış alarm üretebilir. Değişkenliği önce ölçün, sonra eşiği koyun. pass^k'yı pass@1'in k'inci kuvveti olarak hesaplamak denemelerin bağımsız olduğunu varsayar; gerçekte aynı görevdeki hatalar birbiriyle ilişkili olabilir (model bir görevi hep aynı şekilde yanlış anlıyorsa), bu yüzden mümkünse pass^k'yı doğrudan gözlemlenen dizilerden hesaplayın.

## Alıştırma

- **Görev:** İki aşamalı bir ölçüm yapın.
  1. **Deterministik taban:** `labs/video-tracking` test paketini değişiklik yapmadan 20 kez çalıştırın ve her testin sonucunu kaydedin. Bu paket deterministik olmalıdır; herhangi bir test en az bir kez farklı sonuç verirse bu bir kararsız test bulgusudur ve nedeni incelenmelidir.
  2. **Stokastik ölçüm:** Lab-04'teki eval koşucusunu veya kendi basit betiğinizi kullanarak bir ajana aynı görevi (örneğin W11'deki eval setinden bir davranış değişikliği) aynı yapılandırmayla 5 kez yaptırın ve her denemenin kabul testlerini geçip geçmediğini kaydedin. Ardından yapılandırmada tek bir şeyi değiştirin (prompt'a bir cümle eklemek, farklı bir model kullanmak) ve ölçümü tekrarlayın.
- **Teslim:** Deterministik taban sonuçları; her iki yapılandırma için deneme bazında ham sonuçlar; gözlenen pass@1, pass@5 ve pass^5 değerleri; pass@1 için bir güven aralığı (örneğin Wilson aralığı); en fazla bir sayfalık bir ADR.
- **Değerlendirme ölçütü:** Deterministik taban ile stokastik ölçüm ayrı ayrı raporlanmış ve değişkenliğin kaynağı her biri için açıklanmış. pass^5 hem gözlenen dizilerden hem de bağımsızlık varsayımıyla hesaplanmış ve iki değer karşılaştırılmış. ADR, iki yapılandırma arasındaki farkın gürültüden ayırt edilip edilemeyeceğini güven aralıklarına dayanarak tartışıyor ve tek bir denemeye dayalı bir sonuca varmıyor.
- **Ortak kurallar:** Başlangıç revizyonunu ve ortamı kaydedin. Kimlik bilgisi, özel veri veya yayımlanmamış araştırma eklemeyin. Kanıtı olmayan iddiaları INCONCLUSIVE olarak işaretleyin.

## Kaynaklar

- Yao, S., Shinn, N., Razavi, P., Narasimhan, K. (2025). [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045). *ICLR 2025*. — Güvenilirlik ölçütü olarak pass^k ve ajanların tekrarlı denemelerdeki tutarsızlığına dair bulgular.
- Parry, O., Kapfhammer, G. M., Hilton, M., McMinn, P. (2021). [A Survey of Flaky Tests](https://doi.org/10.1145/3476105). *ACM Transactions on Software Engineering and Methodology*, 31(1), Article 17. — Kararsız testlerin nedenleri ve tespit yöntemleri.
- Chen, M. et al. (2021). [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374). arXiv:2107.03374. — pass@k ölçütü ve yansız tahmini.

Alıştırma bir öğretim önerisidir, raporlanmış bir deney sonucu değildir. Kaynaklar kavramsal ve ampirik arka plan sağlar; alıştırmanın her bağlamda etkili olduğunun kanıtı değildir.
