# Bölüm 8 — 6 Boyutlu Davranışsal Yetkinlik Rubriği ve Agent'sız Savunma Formu

> 🇹🇷 **Türkçe (Aktif)** · 🇬🇧 **[English Rubric (`competency-rubric-en.md`)](competency-rubric-en.md)**  
> **Kaynak:** *Agent Destekli SDLC — Mühendislik Muhakemesi ve Güvence Kılavuzu (Bölüm 8, s. 13–14)*  
> **Kullanım:** TOBB ETÜ lisans bitirme projeleri, yüksek lisans/doktora lab değerlendirmeleri ve dönem içi PR/tez jürileri.

Bu rubrik deneyim yılını veya yazılan kod satırı sayısını değil, **gözlemlenebilir mühendislik davranışını** ölçer. Değerlendirme yalnızca beyanla değil; **PR geçmişi, CI kapı logları, ADR/GSN kayıtları ve 5 dakikalık agent'sız sözlü savunma** üzerinden yapılır.

---

## 1. 6 Boyutlu Değerlendirme Matrisi (Toplam: 100 Puan)

| Boyut (Ağırlık) | Düzey 1: Uygulayıcı *(0–40%)* | Düzey 2: Denetleyici *(41–75%)* | Düzey 3: Sistem Tasarımcısı *(76–100%)* | Kanıt Kaynağı |
| :--- | :--- | :--- | :--- | :--- |
| **1. Güvenlik** *(15p)* | Agent'ı varsayılan izinlerle çalıştırır; önerilen paket adlarını doğrulamaz. | En az yetki uygular; yeni bağımlılıkları (`allowed-packages.txt`) ve dış girdiyi doğrular. | Sandbox, egress, `.env` izolasyonu ve MCP güven sınırlarını proje mimarisine gömer. | Hook logları, `check_dependencies.py`, git geçmişi |
| **2. Doğrulama** *(20p)* | Agent'ın ürettiği yeşil testleri bağımsız kanıt sayar. | Test manipülasyonunu, `assert` silmeyi ve API halüsinasyonunu yakalar. | Kilitli sözleşme/negatif testleri koddan önce yazar (`D3`), CI test-diff kilidi (`D1`) ve farklı aile eleştirmen (`D4`) kurar. | `check_test_lock.py`, `check_commit_order.py`, PR geçmişi |
| **3. Bağlam & Bakım** *(20p)* | Kısa prompt'la büyük ve açıklanamayan PR'lar üretir (*anlama borcu*). | Kodlamadan önce Spec yazar; PR'daki her satırı açıklayabilir ve anlama borcunu denetler. | `AGENTS.md` mimarisini, kümülatif sürüklenme eşiklerini ve *"önce rollback → kök nedeni kurala dönüştür"* kültürünü yönetir. | `AGENTS.md`, `docs/specs/`, `check_cumulative_drift.py`, sözlü savunma |
| **4. Eval & Trade-off** *(15p)* | Tek çalıştırmalık başarıya (`pass@1`) güvenir. | Maliyet, gecikme ve doğruluk dönüşümünü ADR'ye yazar. | `pass^k` eval seti (`run_pass_k_eval.py`) ve regresyon kapısı kurar; yönlendirici riskini ölçer. | `evals/`, `docs/adr/` |
| **5. İnsan & Yönetişim** *(15p)* | PR'ları saniyeler içinde ritüel olarak onaylar; gizlilik/lisansı atlar. | Log maskeleme ve lisans kurallarına uyar; agent'sız debug yapabilir. | Otomasyon yanlılığı ve beceri körelmesine karşı ekip/lab debug pratiği ve düzenleyici uyumluluk (EU AI Act) tasarlar. | Lab 5 debug tutanağı, maskeleme/lisans kontrolü |
| **6. Köken & Ölçüm** *(15p)* | Yalnızca hıza ve PR sayısına bakar. | Köken etiketlerini (`Provenance`) tutar; rollback ve kök nedenleri izler. | Başlangıç değeri (`baseline`) ile öncü/geride kalan metrikleri birlikte okur; yüksek riskte GSN + Defeater argümanıyla karar verir. | `verify_provenance_trailer.py`, `collect_sdlc_metrics.py`, GSN kaydı |

---

## 2. 5 Dakikalık Agent'sız Sözlü Savunma Protokolü (Anlama Borcu Filtresi)

> **Ne zaman?** Bu protokol dönem sonu (final) savunması içindir. Haftalık lab PR'larında 3 dakikalık kısa savunma yapılır ve bu puanlama tablosu kullanılmaz ([Lab Kuralları v2, DEC-07](../docs/decisions/lab-rules-v2.md#dec-07--tutarlılık-düzeltmeleri)).

> ⚠️ **Kırmızı Çizgi Kuralı:** Öğrenci, AI kullanmadan aşağıdaki 4 sorudan en az 3'ünü kendi PR'ı üzerinden açıklayamıyorsa proje *Anlama Borcu (Comprehension Debt)* nedeniyle revizyona döner (CI yeşil olsa bile kabul edilmez).

- **Öğrenci:** `_____________________` · **Proje / PR:** `#_____` · **Tarih:** `____-__-__`
- **Soru 1 (Mimari & Trade-off — 1 dk):** Bu PR'daki ana tasarım kararını ve seçmediğin en az 1 alternatifi neden elediğini açıkla.
- **Soru 2 (Sınır Koşulu & Negatif Test — 1.5 dk):** `tests/negative/` veya `tests/contract/` altındaki şu test hangi hatayı/saldırıyı yakalıyor; kodda hangi satır bunu engelliyor?
- **Soru 3 (Hata / Geri Alma — 1.5 dk):** Bu değişiklik canlıda beklenmedik bir hata üretirse ilk 5 dakikada ne yaparsın ve kök nedeni hangi kurala dönüştürürsün?
- **Soru 4 (Canlı Okuma / Mini Debug — 1 dk):** Seçilen 15 satırlık kod bloğunda şu girdi gelirse akış nasıl ilerler?

### Puanlama Özeti
| Kriter | Puan | Notlar |
| :--- | :---: | :--- |
| Boyut 1 — Güvenlik *(15)* | `___ / 15` | |
| Boyut 2 — Doğrulama *(20)* | `___ / 20` | |
| Boyut 3 — Bağlam & Bakım *(20)* | `___ / 20` | |
| Boyut 4 — Eval & Trade-off *(15)* | `___ / 15` | |
| Boyut 5 — İnsan & Yönetişim *(15)* | `___ / 15` | |
| Boyut 6 — Köken & Ölçüm *(15)* | `___ / 15` | |
| **TOPLAM** | **`___ / 100`** | **Agent'sız Savunma:** ☐ Geçti · ☐ Revizyon Gerekli |
