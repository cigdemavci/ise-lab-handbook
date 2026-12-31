# Tutorial — Human-on-the-Loop: Ajanın Otonom Çalıştığı, İnsanın Denetlediği İş Akışı

[English version](human-on-the-loop-tutorial.en.md) · [Ana dizin](../WIKI_TOC.md)

**Amaç:** Bir yapay zekâ ajanının bazı işleri insan onayı beklemeden yapıp birleştirebildiği, insanın ise
sınırları koyup izlediği, örneklem denetlediği ve gerektiğinde durdurduğu bir iş akışını tasarlamayı ve
işletmeyi öğrenmek. Örnek proje: [`agentic-pattern-library`](https://github.com/cigdemavci/agentic-pattern-library).

**Kaynak belgeler:** [İş akışı tanımı](https://github.com/cigdemavci/agentic-pattern-library/blob/main/docs/process/human-on-the-loop.md) ·
[Makine okunur politika `policy/autonomy.json`](https://github.com/cigdemavci/agentic-pattern-library/blob/main/policy/autonomy.json) ·
[Güvence modeli L0–L4](https://github.com/cigdemavci/agentic-pattern-library/blob/main/docs/assurance-model.md)

> **Durum notu:** İş akışı ve politika tanımlıdır; otomatik sınıflandırıcı, veto penceresi botu, günlük özet ve
> tetikleyiciler henüz kurulmadı (iş akışı belgesi §8). Bu tutorial'daki adımlar bugün **elle** uygulanabilir.

## 1. Kavramlar

| Model | İnsanın rolü | Ajanın yetkisi | Ne zaman uygun |
|---|---|---|---|
| **Human-in-the-loop** | Her adımı onaylar | Öneri | Yüksek risk, geri alınamaz işler, kurallar ve kabul kararları |
| **Human-on-the-loop** | Sınır koyar, izler, örneklem denetler, veto eder, durdurur | Sınırlar içinde uygular **ve birleştirir** | Geri alınabilir, deterministik kapılarla doğrulanabilir rutin işler |
| **Human-out-of-the-loop** | Yok | Tam otonom | Bu laboratuvarda **kullanılmaz** |

Üç temel kural:
1. **Otonomi yalnızca geri alınabilir ve deterministik olarak doğrulanabilir işlere verilir.**
2. **Doğrulayıcı, doğruladığı değişiklikten gelmez:** ajan, kendisini denetleyen politika, kapı ve test dosyalarını değiştiremez.
3. **İzleme yapılmıyorsa bu on-the-loop değil, denetimsiz otomasyondur.**

```mermaid
flowchart TD
  T[Görev issue'su: sınıf, örüntü ID, bütçe] --> AG[Üretici ajan: testler önce, sonra kod]
  AG --> CP[Kontrol düzlemi: sınıflandırma + CI kapıları]
  CP --> CR[Farklı aileden eleştirmen: salt-okunur]
  CR --> A{Sınıf?}
  A -->|A Otonom| V[24 sa veto penceresi] --> M[Otomatik birleştirme]
  A -->|B Onaylı| H1[CODEOWNER onayı]
  A -->|C Yalnız insan| H2[İnsan kararı]
  M --> MON[İzleme: günlük özet, haftalık %20 örneklem]
  MON -->|kusur / veto / kırmızı main| CB[Tetikleyici: mod in-the-loop'a düşer]
```

## 2. Değişiklik sınıfları

| Sınıf | Birleştirme | Örnekler | Güvence tavanı |
|---|---|---|---|
| **A — Otonom** | Kapılar yeşil + veto penceresi dolunca otomatik | Onaylı yükümlülükler için referans kod ve yeni testler; `collect_evidence` ile kanıt; üretilmiş belgeler | **L2** |
| **B — Onaylı** | Bir CODEOWNER onayı | Yükümlülük incelemesi (L0→L1), harness/araç kodu, **L3 iddiası**, mevcut bir testi değiştirmek | L3 |
| **C — Yalnız insan** | İnsan karar verir | **L4 kararı**, eşikler ve `k`, politika, `.github/`, ruleset, lisans | L4 |

**Sınıflandırma kuralı:** Bir PR, dokunduğu en yüksek sınıfı alır; bilinmeyen yol **B** sayılır.

> **Kapsam (Lab Kuralları v2, DEC-02/DEC-05):** A/B/C sınıfları bir **yetki** sınıfıdır, kritiklik sınıfı değildir; şablondaki risk düzeyinden (Düşük → A, Orta → B, Yüksek ürün → B + 2 onay, Yüksek kontrol düzlemi → C) türetilir. Bu politika yalnızca `agentic-pattern-library` deposunda bağlayıcıdır. Öğrenci projelerinde A sınıfında da otomatik birleştirme yoktur; 1 insan onayı gerekir. Bkz. [Karar kaydı](decisions/lab-rules-v2.md#dec-02--risk-düzeyi-ve-hotl-sınıfı-iki-ayrı-eksendir).

**Neden A sınıfı L2'de duruyor?** Ajanın yazdığı testin ajanın yazdığı kodu geçmesi bağımsız kanıt değildir.
L3'te negatif testlerin yeterliliğine bir insan ve farklı aileden bir eleştirmen bakar; L4 her zaman insan kararıdır.

## 3. Adım adım: bir görevin yaşam döngüsü

Örnek görev: *DP-19 Bounded Execution için onaylanmış yükümlülükleri uygula (L1 → L2).*

**Adım 1 — Görevi tanımla (insan).** Bir issue aç ve `hotl:task` etiketini ekle:

```markdown
Örüntü: DP-19 · Yükümlülükler: DP-19-V1, DP-19-V2, DP-19-V3
Beklenen sınıf: A · Hedef seviye: L2
Bütçe: ≤ 400 satır, ≤ 15 dosya, ≤ 3 açık PR
```

**Adım 2 — Ajan çalışır.** Önce testler, ayrı commit'te kod (D3):

```bash
git switch -c hotl/DP-19-l2
# 1. commit: patterns/design/DP-19-bounded-execution/tests/test_dp19.py
#    test adları yükümlülüğe bağlanır: test_DP_19_V2_budget_exhaustion_stops
# 2. commit: patterns/design/DP-19-bounded-execution/reference/...
python3 -m unittest discover -s tests -v
python3 tools/validate.py
python3 tools/render.py --check
```

Her commit köken bilgisi taşır (`Model-ID`, `Spec-Ref: DP-19-V1..V3`).

**Adım 3 — Kontrol düzlemi kontrol eder.** CI yeşil olmalı. Kapılar: testler, doğrulayıcı, üretilmiş belgelerin
güncelliği, test kilidi (D1), commit sırası (D3), köken trailer'ı ve eleştirmen ailesi (D4: eleştirmen farklı model ailesinden; yardımcı kanıt).

**Adım 4 — Eleştirmen.** Farklı bir model ailesi PR'ı salt-okunur inceler ve yorum bırakır. Onay veremez, birleştiremez.

**Adım 5 — Veto penceresi (A sınıfı).** PR 24 saat bekler. Bu sürede bir sorun görürseniz:

```bash
gh pr edit <no> --add-label hotl:veto      # birleştirmeyi durdurur
```

Birleştikten sonra fark ederseniz geri almak tek komuttur: `git revert <commit>`.

**Adım 6 — İzleme.** Günlük özeti okuyun (~5 dk). Haftada bir, birleşmiş A PR'larının rastgele %20'sini
(en az 2) inceleyin (~30 dk) ve sonucu `docs/process/audit-log.csv` dosyasına yazın.

**Adım 7 — Tetikleyici çalışırsa.** Aşağıdaki durumlarda mod otomatik olarak **in-the-loop**'a düşer ve tüm PR'lar onaya gider:
`main` kırmızı (T1) · veto veya geri alma (T2) · `pass^k` gerilemesi (T3) · denetimde kusur (T4).
Bütçe aşımı (T5) görevi durdurur; ajanın C sınıfı bir yola dokunması (T6) PR'ı kapatır.
Modu tekrar yükseltmek yalnızca sahibin kararıdır. Acil durdurma: depo değişkeni `HOTL_MODE=halted`.

## 4. Alıştırma — Hangi sınıf?

Aşağıdaki 8 değişikliği A / B / C olarak sınıflandırın ve gerekçesini yazın. Cevaplar en altta.

1. Onaylı (L1) DP-19 yükümlülükleri için yeni testler ve referans kod.
2. DP-19'un `pattern.json` dosyasında bir yükümlülüğün türünü `unclassified` → `negative` yapmak.
3. DP-29 tekrarlı deneme sayısını `k=5`'ten `k=8`'e çıkarmak.
4. Mevcut bir testteki beklenen değeri, test geçsin diye değiştirmek.
5. `.github/workflows/validate.yml` dosyasına yeni bir adım eklemek.
6. `pattern.json` değiştikten sonra `CATALOGUE.md`'yi yeniden üretmek.
7. DP-17 için "L3'e ulaştı" iddiası.
8. DP-21 için `ACCEPTED` kararı yazmak.

## 5. Kendi projene uyarlama kontrol listesi

- [ ] Değişiklik sınıfları ve yolları makine okunur bir politika dosyasında (`policy/autonomy.json` gibi)
- [ ] Politika dosyası, CI ve kurallar CODEOWNERS ile korunuyor; ajan bunlara dokunamıyor
- [ ] Ruleset: PR zorunlu, CI zorunlu kontrol; A sınıfı yollar onaysız, B/C yolları CODEOWNERS onaylı
- [ ] Ajan bütçesi tanımlı (satır, dosya, süre, açık PR sayısı)
- [ ] Veto yolu ve geri alma yolu denenmiş
- [ ] Günlük özet ve haftalık örneklem denetimi takvime konmuş, sorumlusu belli
- [ ] Tetikleyiciler ve acil durdurma tanımlı; modu yükseltme yetkisi yalnızca sahipte
- [ ] İlk iki hafta in-the-loop deneme dönemi planlanmış

## 6. Sık hatalar

- **"Kapılar yeşilse güvenlidir."** Kapılar yalnızca kendi kontrol ettiklerini gösterir. Örneklem denetimi bu yüzden zorunlu.
- **Ajanın kendi testini değiştirmesine izin vermek.** Mevcut testin değişmesi her zaman B'dir; D1 kilidi bunu yakalar.
- **Veto penceresini çok kısa tutmak.** Kimse bakamadan birleşen bir PR fiilen denetimsizdir. Öğrenci projelerinde 48–72 saat düşünün.
- **Modu otomatik geri yükseltmek.** Tetikleyiciden sonra on-the-loop'a dönüş insan kararıdır.

---

<details>
<summary>Alıştırma cevapları</summary>

1. **A** — Onaylı yükümlülükler için yeni test ve kod; tavan L2.
2. **B** — Yükümlülük incelemesi L1'in tanımıdır; insan onayı gerekir.
3. **C** — Eşik ve `k` kabul ölçütüdür; yalnızca insan.
4. **B** (ve şüpheli) — Mevcut testi değiştirmek A olamaz; D1 kilidi tetiklenir. "Test geçsin diye" değiştirmek test manipülasyonudur (Lab 2).
5. **C** — `.github/` kontrol düzlemidir; ajan dokunursa T6 PR'ı kapatır.
6. **A** — Üretilmiş belge; `render.py --check` doğrular.
7. **B** — L3 iddiası insan ve farklı aile incelemesi ister.
8. **C** — L4 kabul kararı her zaman insanındır.

</details>

## İnsan müdahalesinin yerini seçmek

Parasuraman ve arkadaşları bilgi toplama, analiz, karar seçimi ve eylemi birbirinden ayırır. Bir iş akışı her aşamayı farklı ölçüde otomatikleştirebilir. İnsanın sonucu hâlâ değiştirebildiği aşamayı belirleyin.

Değişiklik sınıflarını somut bir PR üzerinden okuyun. Kanıtın ne zaman hazır olduğunu, değişikliğin ne zaman yürürlüğe girdiğiyle karşılaştırın. Veto penceresi ancak sorumlu kişi kanıtı zamanında inceleyebiliyorsa işe yarar.

Örneklem denetimi politikanın değişiklikler boyunca nasıl işlediğini araştırır. Birleştirme öncesi inceleme ise belirli bir değişikliği durdurabilir. Denetim bulgusunun hangi kararı tetiklemesi gerektiğini ve bu kararı kimin vereceğini kaydedin.

[Parasuraman, Sheridan & Wickens (2000), A model for types and levels of human interaction with automation](https://doi.org/10.1109/3468.844354)

