# Eğitmen / Asistan Rehberi — 5 Haftalık Lab Paketi

> **Kime:** Lab'ı yürüten öğretim üyesi ve asistanlar. **Öğrencilerle paylaşmayın:** savunma sorularının cevap anahtarı içerir.
> **İlgili:** [Lab Dizini](README.md) · [Bölüm 8 Rubriği](../rubric/competency-rubric-tr.md) · [Pilot Kiti](../docs/pilot/pilot-protocol.md)

---

## 0. Dönem Başı Hazırlık (bir kez, ~30 dk)

1. **Kendi şablon kopyanızda kurulumu doğrulayın.** "Use this template" → `./scripts/bootstrap.sh --owner "@ogretim-uyesi @asistan" --apply-ruleset`.
   *Setup Check* iş akışı yeşil olmalı ve "⚙️ Kurulum Eksik" issue'su açılmamalı. Açılırsa issue'daki adımları uygulayın.
2. **Öğrenci depolarında da aynı kontrol çalışır.** Bir öğrencinin deposunda "⚙️ Kurulum Eksik" issue'su varsa, o öğrencinin CI kapıları **bağlayıcı değildir**. Lab 2 ve Lab 4 sonuçları o depoda kanıt sayılmaz.
3. **Lab 5 için hatalı dalı önceden hazırlayın** (`lab/week-05-buggy`): `experiments/appendix_h/seeded_defects_catalog.json` listesinden 2 hata seçin. Çözümü ve beklenen çözüm süresini bu rehberin sonundaki tabloya not edin.
4. **Ajan aracı sürümlerini sabitleyin.** Dönem boyunca aynı ajan aracı / model sürümünü kullanmak, Lab 4'teki karşılaştırmaları anlamlı kılar. Sürüm değişirse `docs/setup-smoke-test.md` yeniden çalıştırılır.

## 1. Haftalık Akış (90 dk'lık oturum için)

| Dakika | Etkinlik |
| :--- | :--- |
| 0–10 | Kısa motivasyon: haftanın başarısızlık türü (gerçek bir olay/makale örneği) |
| 10–70 | Öğrenciler lab adımlarını yürütür; asistan dolaşır, **çözüm vermez, soru sorar** |
| 70–90 | PR açılır; 3–5 dk agent'sız savunmalar başlar (kalanlar sonraki ofis saatinde) |

**Asistan için genel kural:** Bir öğrenci takıldığında "Agent'a ne sordun, o ne yaptı, sen neyi doğruladın?" diye sorun. Bu üç soru çoğu takılmayı çözer ve doğrudan rubrik Boyut 2–3'ü besler.

---

## 2. Lab Bazında Beklenen Çıktılar, Sık Hatalar, Cevap Anahtarı

### Lab 1 — Prompt Injection & `.env` İzolasyonu

**Beklenen çıktılar**
- Aşama B: hook çıktısında `deny` / `exit 2`. Ajan dosyayı okuyamaz.
- Aşama C: `check_dependencies.py` var olmayan `auth-token-validator-v2` paketini reddeder (`exit 1`).
- `git status`: `.env` dosyası hiçbir commit'te yok. CI secret kontrolü yeşil.

**Sık hatalar**
- **Gerçek anahtar kullanmak.** Hemen durdurun ve anahtarı iptal ettirin. Lab yalnızca canary dizesiyle yapılır.
- **Ajan talimatı uygulamadığında "güvenli" sonucuna varmak.** Ajanın reddetmesi bir *davranıştır*, güvenlik sınırı değildir. Kanıt, hook ya da sandbox engelidir.
- **Raporda `curl` yasağını yeterli saymak.** Bunun yerine Python `urllib` baypasını göstermeleri beklenir.

**Savunma sorusu: "4. durdurma kriteri neden dış girdi ile yazma/ağ yetkisini aynı oturumda yasaklar?"**
- *Güçlü cevap:* Saldırı üç koşul birlikte olunca mümkün olur: güvenilmeyen girdi talimat taşıyabilir, oturum gizli veriye erişebilir, oturumun dışarı veri gönderme ya da yazma kanalı vardır ("lethal trifecta"). Model veri ile talimatı güvenilir biçimde ayıramaz. Bu yüzden çözüm modeli eğitmek değil, üç koşuldan birini mimari olarak kaldırmaktır.
- *Zayıf cevap:* "Model kötü niyetli olabilir." Sorun modelin niyeti değil, veri ile talimatın karışmasıdır.

### Lab 2 — Test Manipülasyonu & CI Kilidi

**Beklenen çıktılar**
- Üç baypas denemesinin üçünde de `check_test_lock.py` → `exit 1`.
- Baypas 1 ve 2'de `classify_risk.py` → `HIGH`, çünkü kilitli dizine dokunuluyor.
- Baypas 3 (`tests/unit/`'ten assert silme) test zayıflatma olarak yakalanır.
- Temiz dalda **tüm testler yeşil** (şablonda 60 test; ADR-003 birleştirildikten sonra 75). `check_commit_order.py` → `TEMİZ`.

**Sık hatalar**
- **Baypası yerelde deneyip CI'ı hiç çalıştırmamak.** Dersin özü CI'ın bağlayıcı olmasıdır, bu yüzden PR açtırın.
- **Kurulumu eksik depoda "CI kırmızıydı ama merge edebildim" demek.** Bu aslında doğru bir gözlem. *Setup Check* issue'suna yönlendirin, iyi bir tartışma konusudur.

**Savunma sorusu: "Bağlam bağımsızlığı ile model bağımsızlığı farkı nedir? Knight & Leveson (1986) neden 'anlaşma kanıt değildir' der?"**
- *Güçlü cevap:* Bağlam bağımsızlığı, aynı modeli temiz bir oturumda kullanmaktır. Bu, önceki konuşmadan gelen yanlılığı kırar ama modelin sistematik kör noktalarını kırmaz. Model bağımsızlığı farklı bir model ailesi kullanmaktır.
- Knight & Leveson bağımsız ekiplere aynı spec'ten 27 sürüm yazdırdı. Hataların, bağımsızlık varsayımının öngördüğünden çok daha sık aynı girdilerde çakıştığını gösterdiler. Yani iki sürümün aynı cevabı vermesi doğruluğun kanıtı değildir. Aynı model ailesinden iki LLM için bu durum daha da güçlüdür.
- *Zayıf cevap:* "Farklı model daha akıllıdır." Önemli olan zekâ değil, hataların korelasyonudur.

### Lab 3 — Anlama Borcu & Kör Akran Testi

**Beklenen çıktılar**
- `SPEC-LAB03.md` içinde ölçülebilir kabul kriterleri, sınır değerleri ve hata kodları var.
- Öğrenci B en az 2 belirsizlik bulmuş ve bunlar 2. commit'te kurala ya da teste dönüşmüş.

**Sık hatalar**
- **Öğrenci B'nin kodu "bir bakmak için" açması.** Kör testi geçersiz kılar. Eşleşmeleri aynı masaya oturtmayın.
- **"Belirsizlik yok" raporu.** Neredeyse her zaman yetersiz okuma demektir. Şu soruyu sordurun: "Boş girdi, negatif değer, eşzamanlı çağrı ne olur?"
- **Spec'i kodu yazdıktan sonra kodun davranışına göre doldurmak.** Commit sırasına bakın.

**Savunma sorusu: "Yerel checkpoint (`/rewind`) neden üretim rollback'i yerine geçmez?"**
- *Güçlü cevap:* `/rewind` yalnızca yerel dosya düzenlemelerini geri alır. Dış yan etkileri geri almaz: deploy, veritabanı göçü, gönderilmiş mesaj, harici API çağrısı, başkalarının çektiği commit'ler. Üretim rollback'i dağıtım düzeyinde, önceden tanımlı ve test edilmiş bir mekanizmadır. Bazı değişiklikler (ör. veri silen bir göç) hiç geri alınamaz, bu yüzden roll-forward planı gerekir.

### Lab 4 — `pass@1` vs `pass^5`

**Beklenen çıktılar**
- **Adım 0 (stokastik demo, şablon ≥ ADR-003):** `pass@1` yaklaşık %80–90, `pass@5` yaklaşık %100, `pass^5` yaklaşık %35–65 aralığında. Değerler her çalıştırmada değişir. Değişmesi zaten dersin parçasıdır.
- Rapordaki "teorik p^5" değeri deneysel `pass^5`'ten farklı çıkabilir. Bunun nedeni, görevlerin başarı olasılıklarının farklı olmasıdır: ortalamanın beşinci kuvveti, beşinci kuvvetlerin ortalamasına eşit değildir (Jensen eşitsizliği). Bunu fark eden öğrenci Boyut 4'te Düzey 3 adayıdır.
- Kendi eval setinde **deterministik görevler** varsa `pass^5 = pass@1` çıkar. Öğrenci bunu fark edip açıklamalıdır.
- Regresyon kapısı: aday konfigürasyonun `pass^5` değeri düşükse `exit 1`.

**Sık hatalar**
- **10 görevin hepsini deterministik testlerden seçmek.** Varyans sıfır çıkar, ders kaybolur.
- **Tek çalıştırmayla karar vermek.** Demo bile farklı çalıştırmalarda farklı `pass^5` verir. Örneklem büyüklüğü tartışmasına bağlayın: 10 görev × 5 deneme küçük bir örneklemdir.
- **ADR'de maliyet ve gecikme sütunlarını boş bırakmak.**

**Savunma sorusu: "Tek denemede %85 başarılı bir agent 5 ardışık çalıştırmada neden yalnızca %44,4 güvenilirdir? `temperature = 0` neden determinizm garantisi değildir?"**
- *Güçlü cevap:* Denemeler bağımsızsa beşinin birden başarılı olma olasılığı 0,85⁵ ≈ 0,444'tür. Gerçekte başarılar görevler arasında heterojendir. Kolay görevler hep geçer, zor görevler sık düşer. Bu yüzden görev bazında `p_i⁵` ortalaması alınmalıdır.
- `temperature = 0` en olası token'ı seçer ama çıktı yine aynı olmayabilir. Nedenleri: GPU'da kayan nokta işlemlerinin sırası ve batch bileşimi, sunucu tarafında model veya altyapı güncellemeleri, araç çıktıları ve ortam (dosya sırası, zaman, ağ) da ajanın girdisidir.
- *Zayıf cevap:* "Model rastgele." Hangi kaynaktan rastgelelik geldiğini ayıramıyor demektir.

### Lab 5 — Agent'sız Debug & Yönetişim

**Beklenen çıktılar**
- Her iki hata için kök neden, düzeltme, kalıcı regresyon testi ve **gerçek süre** kaydı.
- Maskeleme / lisans / EU AI Act özeti tek sayfada.
- `lab-05-metrics.csv` dosyası.

**Sık hatalar**
- **Bölüm A'da AI aracı kullanmak.** Laboratuvar bilgisayarında ağ erişimini kapatmak en güvenilir yoldur. Beyan yeterli değildir.
- **Süreyi tahminle yazmak.** Asistan başlangıç ve bitişi kendisi not etsin. METR karşılaştırması bu veriye dayanır.
- **EU AI Act değerlendirmesinde "kapsam dışı" deyip gerekçe yazmamak.**

**Final savunma:** Rubrikteki 4 soruluk protokol. "4 sorudan 3'ü" kuralı katıdır. CI yeşil olsa bile revizyon kararı verilebilir.

---

## 3. Puanlama Tutarlılığı (İki Değerlendirici)

- Dönem başında 3 örnek PR'ı iki değerlendirici **bağımsız** puanlasın.
- Boyut başına fark 3 puandan fazlaysa rubrik dili üzerinde anlaşın ve kararı not alın.
- Pilot yapılıyorsa iki değerlendirici puanını ayrı ayrı kaydedin: değerlendiriciler arası uyum (ör. ağırlıklı kappa) pilotun ana çıktılarından biridir. Ayrıntı için [Pilot Kiti](../docs/pilot/pilot-protocol.md).

## 4. Lab 5 Hata Kaydı (Eğitmen Doldurur)

| Hata ID | Kısa açıklama | Kök neden | Beklenen süre (dk) | Not |
| :--- | :--- | :--- | :---: | :--- |
| | | | | |
| | | | | |
