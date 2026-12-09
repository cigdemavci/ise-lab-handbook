# W17 — AI-native yazılım metrikleri

[English](w17-metrics.en.md) · [Wiki](../../WIKI_TOC.md)

**Statü:** Eğitim amaçlı okuma ve alıştırma, 2026-12-09. Üretime hazır olma veya uygunluk beyanı değildir.

## Kavram

AI araçlarının yazılım geliştirmeye etkisi hakkındaki tartışmaların çoğu tek bir soruya indirgenir: "Daha hızlı mı geliştiriyoruz?" Bu soru hem eksik hem de yanıltıcıdır. Eksiktir, çünkü hız yazılım geliştirmenin yalnızca bir boyutudur; kalite, bakım yapılabilirlik, ekibin bilgisi ve geliştiricilerin iş yükü de en az onun kadar önemlidir. Yanıltıcıdır, çünkü "hız" genellikle yanlış yerde ölçülür. Bir ajanın kodu iki dakikada yazması, o kodun incelenmesi, düzeltilmesi ve üretimde ortaya çıkan hatalarının giderilmesi iki gün sürüyorsa, ölçülmesi gereken iki dakika değil, toplam süredir.

İyi bir metrik seti bu yüzden **uçtan uca** ölçer. Bir değişikliğin talep edilmesinden üretimde doğru çalışmasına kadar geçen süreyi; inceleme ve yeniden işleme (rework) için harcanan emeği; üretime kaçan hataları; ve kodun zamanla anlaşılabilir kalıp kalmadığını birlikte izler. Ayrıca görev karışımını (task mix) kaydeder. Basit, iyi tanımlanmış görevlerde büyük kazanç sağlayan bir araç, karmaşık ve belirsiz görevlerde zarar verebilir. Görev türünü bilmeden yapılan bir ortalama bu farkı gizler.

Metriklerin bir de davranışsal etkisi vardır. Ölçülen şey hedef haline gelince, insanlar ve ajanlar o metriği iyileştirmeye yönelir ve metrik, ölçmesi gereken şeyi ölçmeyi bırakır (Goodhart yasası). "Kabul edilen satır sayısı" gibi bir metrik, gereksiz uzun kodu ödüllendirir. "Kapanan issue sayısı" ise küçük ve kolay işleri. Bu yüzden metrikler tek başına değil, birbirini dengeleyen gruplar halinde kullanılmalıdır.

## Literatürdeki yeri

Yazılım ölçümü literatüründe metrik seçimi için en yerleşik yöntem Basili ve arkadaşlarının **Hedef-Soru-Metrik (GQM)** yaklaşımıdır. Önce bir hedef tanımlanır ("ajan desteğinin ekibimizin teslimat kalitesine etkisini anlamak"), sonra bu hedefe ulaşıp ulaşılmadığını gösterecek sorular yazılır ("üretime kaçan hata sayısı değişti mi?"), en son her soruyu cevaplayacak metrikler seçilir. Bu sıralama, "elimizde hangi veri var?" sorusuyla başlayıp sonradan anlam yüklemeyi önler.

Geliştirici verimliliği için Forsgren ve arkadaşlarının **SPACE** çerçevesi beş boyut önerir: memnuniyet ve iyi oluş, performans, aktivite, iletişim ve işbirliği, verimlilik ve akış. Çerçevenin temel iddiası, verimliliğin tek bir metriğe indirgenemeyeceğidir. AI araçları üzerine yapılmış iki kontrollü deney bu iddianın neden önemli olduğunu gösterir. Peng ve arkadaşlarının deneyinde GitHub Copilot kullanan geliştiriciler basit ve iyi tanımlanmış bir görevi (JavaScript ile bir HTTP sunucusu yazmak) yaklaşık %56 daha hızlı tamamlamıştır. METR'in 2025'teki deneyinde ise tanıdıkları büyük açık kaynak depolarda gerçek görevler üzerinde çalışan deneyimli geliştiriciler, AI araçlarıyla görevleri yaklaşık %19 daha **uzun** sürede tamamlamış, ama kendilerini yaklaşık %20 daha hızlı hissetmişlerdir. İki sonuç birbiriyle çelişmez; farklı görev türlerini ve farklı bağlamları ölçerler. Birlikte okunduklarında, görev karışımını kaydetmenin ve algıyı ölçümle karıştırmamanın önemini gösterirler.

## Uygulama rehberi

Metrikleri bir hedeften başlayarak seçin ve her metriğin hangi soruya cevap verdiğini yazın. Uçtan uca süreyi inceleme ve yeniden işleme dahil ölçün. Hızı ölçen her metriği, kaliteyi ölçen en az bir metrikle (üretime kaçan hata, geri alınan değişiklik oranı) ve bakım yapılabilirliği ölçen bir metrikle dengeleyin. Görev türünü (yeni özellik, hata düzeltme, yeniden düzenleme, keşif) ve zorluğunu her ölçümle birlikte kaydedin.

Geliştiricilerin algısını ayrıca ölçün, ama ölçülen performansın yerine koymayın. Algı ile ölçüm arasındaki fark başlı başına önemli bir bulgudur. Metriklerin bireyleri değerlendirmek için değil, süreci anlamak için kullanıldığını ekibe açıkça söyleyin; aksi halde Goodhart etkisi kaçınılmazdır.

## Alıştırma

- **Görev:** Lab'daki bir proje ekibi için (kendi grubunuz veya `labs/video-tracking` üzerinde çalışan varsayımsal bir ekip) GQM yöntemiyle bir metrik planı hazırlayın. Hedef şu olsun: "Ajan desteğinin ekibimizin teslimat hızına ve kalitesine etkisini anlamak." Bu hedef için en az dört soru ve her soru için en az bir metrik tanımlayın. Metrikler SPACE'in en az üç boyutunu kapsasın. Her metrik için veri kaynağını (git geçmişi, PR kayıtları, CI sonuçları, anket) ve toplama sıklığını yazın. Ardından iki küçük görev üzerinde planı deneyin: biri iyi tanımlanmış (örneğin yeni bir olay alanı eklemek), diğeri belirsiz (örneğin "takipçiyi gürültülü görüntülerde daha sağlam yapmak"). Her görevi ajanla yapın; başlamadan önce ne kadar süreceğini tahmin edin ve bitince gerçek süreyi inceleme ve düzeltme dahil kaydedin.
- **Teslim:** GQM tablosu (hedef, sorular, metrikler, veri kaynakları); iki görev için tahmin edilen ve gerçekleşen süreler ile kalite gözlemleri; her metriğin nasıl manipüle edilebileceğine (Goodhart) dair kısa bir analiz; en fazla bir sayfalık bir not.
- **Değerlendirme ölçütü:** Her metrik bir soruya, her soru hedefe bağlanmış. Hız metrikleri kalite ve bakım yapılabilirlik metrikleriyle dengelenmiş. Görev türü kaydedilmiş ve iki görevin sonuçları ayrı ayrı yorumlanmış. Tahmin ile gerçekleşen arasındaki fark raporlanmış ve iki örnekten genel bir sonuç çıkarılmamış.
- **Ortak kurallar:** Başlangıç revizyonunu ve ortamı kaydedin. Kimlik bilgisi, özel veri veya yayımlanmamış araştırma eklemeyin. Bireysel performans verilerini ekip dışıyla paylaşmayın. Kanıtı olmayan iddiaları INCONCLUSIVE olarak işaretleyin.

## Kaynaklar

- Basili, V. R., Caldiera, G., Rombach, H. D. (1994). The Goal Question Metric Approach. *Encyclopedia of Software Engineering*, Wiley. — Hedeften başlayarak metrik seçme yöntemi.
- Forsgren, N., Storey, M.-A., Maddila, C., Zimmermann, T., Houck, B., Butler, J. (2021). [The SPACE of Developer Productivity: There's More to It than You Think](https://doi.org/10.1145/3454122.3454124). *ACM Queue*, 19(1), 20–48. — Geliştirici verimliliğinin çok boyutlu çerçevesi.
- Becker, J., Rush, N., Barnes, E., Rein, D. (2025). [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089). arXiv:2507.09089 (METR). — Algılanan ve ölçülen hız arasındaki farkı gösteren randomize kontrollü deney.
- Peng, S., Kalliamvakou, E., Cihon, P., Demirer, M. (2023). [The Impact of AI on Developer Productivity: Evidence from GitHub Copilot](https://arxiv.org/abs/2302.06590). arXiv:2302.06590. — İyi tanımlanmış bir görevde ölçülen hız kazancı.

Alıştırma bir öğretim önerisidir, raporlanmış bir deney sonucu değildir. Kaynaklar kavramsal ve ampirik arka plan sağlar; alıştırmanın her bağlamda etkili olduğunun kanıtı değildir.
