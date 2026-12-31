# Pilot Uygulama Protokolü — Lab Paketinin İlk Sınanması

> **Amaç:** Lab paketinin öğrencilerle gerçekten çalıştığını kanıtla göstermek ve tam dönem öncesi düzeltilmesi gerekenleri bulmak.
> **Ölçek:** 3–8 öğrenci · 1–2 lab haftası (önerilen: **Lab 2** ve **Lab 4**) · 2 değerlendirici.
> **İlgili:** [Asistan Rehberi](../../labs/ta-guide.md) · [Veri Şablonu](pilot-data-template.csv) · [Öğrenci Anketi](pilot-survey.md)

---

## 1. Pilot Soruları

| # | Soru | Ölçüt | Başarı eşiği (pilot için) |
| :---: | :--- | :--- | :--- |
| P1 | Kurulum gerçekten bağlayıcı hale geliyor mu? | *Setup Check* temiz olan depo oranı; issue'nun kapanma süresi | ≥ %90 depo, ≤ 7 gün |
| P2 | Lablar süresi içinde tamamlanabiliyor mu? | Lab başına gerçek süre (dk) | Medyan ≤ planlanan süre × 1,25 |
| P3 | Kapılar beklenen ihlalleri yakalıyor mu? | Lab 2 baypas denemelerinde `exit 1` oranı | %100 |
| P4 | Öğrenciler `pass@1` ile `pass^5` farkını doğru yorumluyor mu? | Lab 4 savunma sorusu: doğru / kısmi / yanlış | ≥ %70 doğru veya kısmi |
| P5 | Rubrik değerlendiriciler arasında tutarlı mı? | Boyut başına iki değerlendirici puan farkı; ağırlıklı kappa | Ortalama fark ≤ 2 puan |
| P6 | Öğrenci deneyimi kabul edilebilir mi? | Anket (5'li Likert) + açık uçlu yorumlar | Ortalama ≥ 3,5 / 5 |

Eşikler başlangıç önerisidir. Pilot sonrası, gözlenen değerlerle birlikte yeniden değerlendirilir.

## 2. Etik, Onam ve Veri Koruma

- **Etik kurul:** Pilot verisi yayımlanacaksa (makale, tez, konferans) başlamadan önce kurumunuzun etik kurulu onayını alın. Yalnızca ders iyileştirme amaçlı iç değerlendirme için gereklilik kuruma göre değişir; kurula danışın.
- **Gönüllülük:** Katılım gönüllüdür. Katılmamak ya da çekilmek ders notunu **etkilemez**. Pilot verisi not vermek için kullanılmaz.
- **Onam:** Katılımcıya amaç, toplanan veri, saklama süresi ve çekilme hakkı yazılı olarak anlatılır.
- **Takma ad:** Veri dosyasında öğrenci adı ya da numarası **yer almaz**. `P01`, `P02` gibi kodlar kullanılır. Kod–kimlik eşleşme listesi ayrı ve erişimi kısıtlı bir yerde tutulur, analiz bitince silinir.
- **KVKK:** Yalnızca pilot sorularına gereken veri toplanır (veri minimizasyonu). Ekran görüntülerinde kişisel bilgi maskelenir.
- **Depo dışı:** Doldurulmuş veri dosyaları **bu açık repoya commit edilmez**. Erişimi kısıtlı bir klasörde tutulur. Bu klasördeki şablon boştur.

## 3. Akış

1. **Hafta 0:** Onam alınır. Öğrenciler şablondan depo açar ve `bootstrap.sh` çalıştırır. Asistan *Setup Check* durumunu kaydeder (P1).
2. **Lab haftaları:** Asistan, her öğrencinin başlangıç ve bitiş saatini kendisi not eder (P2). CI loglarından kapı sonuçlarını kaydeder (P3). Savunmayı iki değerlendirici bağımsız puanlar (P4, P5).
3. **Son gün:** Anket uygulanır (P6). 15 dk'lık kısa bir grup görüşmesi yapılır: "En çok nerede takıldınız? Hangi adım gereksizdi?"
4. **Analiz (1 hafta içinde):** Veri şablonu doldurulur. Eşiğin altında kalan her pilot sorusu için bir düzeltme maddesi açılır. Sonuçlar tek sayfalık bir pilot raporuna yazılır.

## 4. Analiz Notları

- Örneklem küçük olduğu için **betimsel istatistik** (medyan, aralık, oran) raporlanır. 3–8 kişiyle anlamlılık testi yapılmaz.
- Değerlendiriciler arası uyum için boyut puanları 3 düzeye (Uygulayıcı / Denetleyici / Sistem Tasarımcısı) indirgenip ağırlıklı Cohen kappa hesaplanabilir. Küçük örneklemde güven aralığı geniş olacaktır, bunu raporda belirtin.
- Nitel yorumlar tema bazında gruplanır: kurulum, süre, anlaşılırlık, araç sorunları.

## 5. Pilot Raporu Şablonu (1 sayfa)

```
Tarih / Ders / Lab haftaları:
Katılımcı sayısı (n):
P1–P6 sonuçları (değer · eşik · geçti/kaldı):
En önemli 3 sorun ve düzeltme planı:
Tam döneme geçiş kararı: [ ] Hazır  [ ] Düzeltmelerle hazır  [ ] Yeniden pilot
```
