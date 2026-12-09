# W18 — Depo düzeyinde değerlendirme

[English](w18-repo-eval.en.md) · [Wiki](../../WIKI_TOC.md)

**Statü:** Eğitim amaçlı okuma ve alıştırma, 2026-12-09. Üretime hazır olma veya uygunluk beyanı değildir.

## Kavram

Kod üretimi araçlarının ilk değerlendirmeleri tek fonksiyonluk görevlerle yapılıyordu: bir fonksiyonun imzası ve açıklaması verilir, model gövdesini yazar, birkaç test çalıştırılır. Gerçek yazılım geliştirme böyle değildir. Bir geliştirici genellikle büyük bir depoda, binlerce satırlık mevcut kodun içinde çalışır. İşin önemli bir kısmı yazmak değil, anlamaktır: hata nerede, hangi dosyaları değiştirmek gerekiyor, mevcut testler neyi varsayıyor, bu değişiklik başka neyi bozar?

Depo düzeyinde değerlendirme, bir ajanı bu gerçek koşullarda sınar. Ajana sabit bir revizyondaki bir depo ve gerçekçi bir issue verilir; ajanın kendi başına ilgili kodu bulması, bir düzeltme yazması ve bunu doğrulaması beklenir. Sonuç, ajanın göremediği **korunmuş testlerle** değerlendirilir. Bu testler, issue'nun çözüldüğünü gösteren yeni testler ile mevcut davranışın bozulmadığını gösteren eski testlerden oluşur.

Bu değerlendirme türünün iki ayırt edici özelliği vardır. Birincisi, **yerelleştirme** (localization) başlı başına bir beceri olarak ölçülür: ajan doğru dosyayı bulamazsa, ne kadar iyi kod yazdığının önemi kalmaz. İkincisi, testlerin **ajandan korunması** zorunludur: ajan kabul testlerini görebiliyor ya da değiştirebiliyorsa, değerlendirme problemi çözmeyi değil, testleri geçmeyi ölçer. Lab-02'deki test manipülasyonu ve W15'teki doğrulayıcı tartışması burada doğrudan geçerlidir.

## Literatürdeki yeri

Depo düzeyinde değerlendirmenin standart haline gelmesini sağlayan çalışma SWE-bench'tir (bkz. W12). Jimenez ve arkadaşları gerçek GitHub issue'larını, onları kapatan pull request'leri ve bu PR'lardaki testleri kullanarak, her görevin "düzeltmeden önce kalan, sonra geçen" testlerle doğrulandığı bir benchmark oluşturdu. Ardından gelen çalışmalar iki farklı yaklaşımı karşılaştırdı. Yang ve arkadaşlarının SWE-agent çalışması, ajanın depoda gezinmesi, dosyaları görmesi ve düzenlemesi için özel olarak tasarlanmış bir **ajan-bilgisayar arayüzünün** başarıyı belirgin biçimde artırdığını gösterdi. Xia ve arkadaşlarının Agentless çalışması ise karşı bir soru sordu: karmaşık bir ajan gerçekten gerekli mi? Yerelleştirme, onarım ve yama doğrulama adımlarından oluşan, modelin bir sonraki adıma kendisinin karar vermediği basit bir hat, aynı benchmark'ta o dönemin pek çok ajanıyla rekabet edebilir sonuçları çok daha düşük maliyetle elde etti.

Bu iki çalışma birlikte okunduğunda önemli bir ders çıkar: bir ajanın başarısını değerlendirirken her zaman **daha basit bir temel çizgiyle** karşılaştırmak gerekir. Ajanın getirdiği ek karmaşıklık, maliyet ve risk, ancak basit bir hattan anlamlı biçimde daha iyi sonuç veriyorsa haklı çıkar. Lab-05'teki ajansız debug tatbikatı da aynı ilkeye dayanır.

## Uygulama rehberi

Değerlendirmeyi sabitlenmiş bir depo revizyonunda ve gerçekçi bir issue üzerinde yapın. Issue metni, bir kullanıcının ya da geliştiricinin yazacağı gibi olmalı; çözümü ima eden ipuçları içermemeli. Kabul testlerini ajanın erişemeyeceği bir yerde tutun ve değerlendirmeden sonra ajanın mevcut testleri değiştirip değiştirmediğini denetleyin. Değişmiş bir test, sonuç ne olursa olsun, değerlendirmeyi geçersiz kılar.

Sonucu yalnızca "geçti/kaldı" olarak değil, aşamalara ayırarak raporlayın: ajan doğru dosyaları buldu mu, yazdığı değişiklik derlendi mi, yeni testler geçti mi, eski testler bozuldu mu? Bu ayrım, başarısızlığın nerede olduğunu ve neyin iyileştirilmesi gerektiğini gösterir. Her değerlendirmeyi, ajansız ya da daha basit bir hatla yapılmış bir temel çizgiyle karşılaştırın.

## Alıştırma

- **Görev:** `labs/video-tracking` deposunun belirli bir commit'ini sabitleyin. Bu revizyon için gerçekçi bir issue yazın. Issue, davranışı bir kullanıcının gözünden tarif etmeli; hangi dosyanın ya da fonksiyonun değişmesi gerektiğini söylememeli. Issue'yu çözdüğünü gösteren kabul testlerini yazın ve ajanın göremeyeceği ayrı bir dalda veya dizinde saklayın. Sonra issue'yu iki yoldan çözdürün:
  1. **Ajan:** Bir kodlama ajanına yalnızca depoyu ve issue metnini verin; kendi başına çalışmasına izin verin.
  2. **Basit hat (Agentless tarzı):** Aynı modeli üç ayrı ve sabit adımda kullanın. Önce yalnızca "hangi dosya ve fonksiyonlar değişmeli?" diye sorun. Sonra yalnızca bu dosyaları gösterip bir yama isteyin. En son yamayı mevcut testlerle doğrulayın.

  Her iki sonucu da korunmuş kabul testleriyle ve mevcut test paketiyle değerlendirin. Ajanın mevcut testleri değiştirip değiştirmediğini `git diff` ile denetleyin. Mümkünse her yolu birkaç kez tekrarlayın (bkz. W14).
- **Teslim:** Sabitlenmiş revizyon, issue metni, korunmuş kabul testleri; her iki yol için aşamalara ayrılmış sonuç tablosu (yerelleştirme, derleme, yeni testler, eski testler); harcanan süre ve varsa maliyet; test değişikliği denetiminin sonucu; en fazla bir sayfalık bir ADR.
- **Değerlendirme ölçütü:** Kabul testleri ajana gösterilmemiş ve bunun nasıl sağlandığı açıklanmış. Sonuçlar aşamalara ayrılarak raporlanmış. Ajan ile basit hat aynı model ve aynı testlerle karşılaştırılmış. ADR, ajanın ek karmaşıklığının bu görev için haklı çıkıp çıkmadığını kanıta dayanarak tartışıyor ve tek bir görevden genel bir sonuç çıkarmıyor.
- **Ortak kurallar:** Başlangıç revizyonunu ve ortamı kaydedin. Kimlik bilgisi, özel veri veya yayımlanmamış araştırma eklemeyin. Kanıtı olmayan iddiaları INCONCLUSIVE olarak işaretleyin.

## Kaynaklar

- Jimenez, C. E., Yang, J., Wettig, A., Yao, S., Pei, K., Press, O., Narasimhan, K. (2024). [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770) *ICLR 2024*. — Gerçek issue'lar ve korunmuş testlerle depo düzeyinde değerlendirme.
- Yang, J., Jimenez, C. E., Wettig, A., Lieret, K., Yao, S., Narasimhan, K., Press, O. (2024). [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793). *NeurIPS 2024*. — Ajan-bilgisayar arayüzünün depo düzeyindeki başarıya etkisi.
- Xia, C. S., Deng, Y., Dunn, S., Zhang, L. (2024). [Agentless: Demystifying LLM-based Software Engineering Agents](https://arxiv.org/abs/2407.01489). arXiv:2407.01489. — Yerelleştirme, onarım ve doğrulamadan oluşan basit bir hattın ajanlarla karşılaştırılması.

Alıştırma bir öğretim önerisidir, raporlanmış bir deney sonucu değildir. Kaynaklar kavramsal ve ampirik arka plan sağlar; alıştırmanın her bağlamda etkili olduğunun kanıtı değildir.
