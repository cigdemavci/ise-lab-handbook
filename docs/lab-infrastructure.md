# Laboratuvar altyapısı ve araştırma sonuçlarını okuma

[English](lab-infrastructure.en.md) · [Öğrenci rehberi](../README.md) · [Wiki dizini](../WIKI_TOC.md)

**1 Ocak 2027** · Bazı pilot projelerde iş akışı, deney sonuçlarını ve inceleme bekleyen konuları bir panelde topluyor. Panel her çalıştırmaya ait ayrı bir rapor sunuyor. Araştırmacı, önerilen adımın gerekçesini ve dayandığı kanıtı inceleyerek karar veriyor.

## Hangi kayıt ne işe yarar?

| Kayıt | Yanıtladığı soru |
| --- | --- |
| Görev veya değişiklik isteği | Hangi davranış değişecek? Hangi kanıt eksik? |
| İş akışının inceleme talebi | Hangi taslağı kim değerlendirecek? Talep açılması, taslağın kabul edildiği anlamına gelmez. |
| Deney raporu | Hangi koşullar gerçekten çalıştı? Hangi koşullarda ölçüt sağlandı? |
| Araştırmacının kararı | Öneri hangi gerekçeyle kabul edildi, değiştirildi veya ertelendi? |

Bir projedeki yöntemi başka bir projede kullanmadan önce sürümünü, geçerlilik koşullarını ve gerekli onayları kontrol et.

## Bir değişikliği nasıl takip edersin?

1. **Beklentini yaz.** Görev kaydına hangi davranışı değiştireceğini ve başarıyı nasıl ölçeceğini ekle. Karşılaştıracağın önceki sürümü belirt.
2. **Kontrolleri incele.** Projenin testlerini çalıştır. Değişiklik isteğinde (PR) sürekli entegrasyon (CI) sonuçlarını kontrol et. Hangi testlerin geçtiğini ve hangilerinin çalışmadığını ayrı yaz.
3. **Deney kapsamını kontrol et.** Pilota erişimin varsa GitHub Actions üzerinden ilgili sürümün çalıştırmasını aç. Rapor paketini indir. Paneldeki çalıştırma numarasını GitHub ile eşleştir ve denenen kod sürümünü çalıştırma sayfasından doğrula. Rapor yoksa veya deney seçilmediyse bunu kaydına ekle. Başka bir çalıştırmanın sonucunu güncelmiş gibi kullanma.
4. **İncelemeye hazırlan.** Beklentini, gözlemini, açık soruyu ve önerdiğin adımı proje ekibinin erişebildiği çalışma alanına yaz. Paneli kullanmayan projelerde aynı bilgileri test raporundan ve deney kayıtlarından derleyebilirsin.

## Paneldeki öneri ne anlama geliyor?

| Öneri | İncelemeye ne getirirsin? |
| --- | --- |
| İlerle | Ölçütü karşılayan koşulları ve sonraki aşamada sınayacağın varsayımı belirt. |
| Revize et | Değişen koşulu bul. Çalışma ortamı, yöntem ve sonuçtaki farkları ayrı ayrı göster. |
| Ek deney yap | Eksik veya farklı sonuç veren koşulu seç. Deneyi tekrarlamadan önce karşılaştırma ölçütünü yaz. |
| Deneyi duraklat | Başarısız çalıştırmanın kaydını koru. Deneye devam etmek için hangi sorunun giderilmesi gerektiğini açıkla. |

**Örnek.** Bir nesne takip sisteminin testleri geçti, ancak düşük ışık senaryosu bu çalıştırmaya dahil edilmedi. Toplantıda “Düşük ışıkta izleme başarısı henüz ölçülmedi. Aynı sahneyi iki ışık düzeyinde karşılaştırmayı öneriyorum.” diyebilirsin.

CI, projenin zorunlu teknik kontrollerini uygular. Bilimsel yorumu araştırmacı yapar. Panel önerileri kod birleştirme veya yayın izni vermez. Açık bir sayfada yalnızca paylaşım izni bulunan örnekleri kullan. Çalıştırma kayıtlarını, kişisel bilgileri ve erişimi sınırlı bağlantıları proje içinde tut.

[Video izleme atölyesi](../labs/video-tracking-workshop.md) · [İnsan gözetiminde iş akışları](human-on-the-loop-tutorial.md)
