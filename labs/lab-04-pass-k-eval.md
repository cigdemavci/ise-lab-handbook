# Lab 4 — Stokastik Güvenilirlik (`pass@1` vs `pass^5`) Eval Harness'i & ADR Trade-off

> **Kılavuz Referansı:** Bölüm 4 (s. 8–9) · **Süre:** 90 dk · **Hedef Boyut:** Eval ve Trade-off (Rubrik Boyut 4)

## 1. Amaç
Tek çalıştırmalık başarının (`pass@1`) neden yanıltıcı olduğunu kendi eval setin üzerinde ölçmek; `pass^5` güvenilirliğini, çıktı varyansını ve maliyet/gecikme/doğruluk dönüşümünü bir **ADR (Mimari Karar Kaydı)** ile belgelemek.

## 2. Görev Adımları
```bash
git checkout -b lab/week-04-pass-k-eval
```

0. **Isınma: Stokastik Demo (10 dk, API anahtarı gerekmez):** Şablondaki simüle edilmiş ajanı çalıştır. Görevlerin başarı olasılıkları %60 ile %99 arasında.
   ```bash
   python3 scripts/run_pass_k_eval.py --suite evals/stochastic_tasks.json --k 5 --model-id sim-demo
   ```
   - Beklenen: `pass@1` ≈ %84, `pass@5` ≈ %100, **`pass^5` ≈ %51**. Komutu 3 kez çalıştır ve `pass^5`'in nasıl oynadığını not et.
   - Rapordaki "teorik p^5" değeri neden deneysel `pass^5`'ten farklı? *(İpucu: görevlerin zorluğu aynı değil.)*
   - *Not:* Bu demo şablonun ADR-003 sürümünü gerektirir (`evals/stochastic_tasks.json`). Dosya yoksa şablonu güncelle.

1. **Baz Hat (Baseline) Ölçümü:** `ise-project-template` içindeki hazır eval koşucusunu çalıştır ve baz hattı kaydet:
   ```bash
   python3 scripts/run_pass_k_eval.py \
     --suite evals/sample_tasks.json \
     --k 5 \
     --model-id "baseline-v1" \
     --output-json evals/my_baseline.json
   ```
2. **Kendi 10 Görevlik Eval Setini Tasarla:**
   - Kendi araştırma/ders projenden **10 çekirdek görev** seç (en az 3'ü sınır koşulu veya negatif senaryo olsun) ve `evals/project_tasks.json` dosyasına tanımla.
   - ⚠️ Görevlerin hepsi deterministik testlerse `pass^5` her zaman `pass@1`'e eşit çıkar ve ölçecek varyans kalmaz. En az birkaç görevi gerçek bir ajan çağrısı olarak tanımla.
   - Eğer LLM/agent CLI kullanıyorsan her görevi `k = 5` kez çalıştır (`claude -p`, `codex exec` veya proje API'si ile); deterministik olmayan çıktı varyansını ve `pass@1`, `pass@5`, **`pass^5`** farkını gözlemle.
3. **Regresyon Kapısı Testi:**
   - İkinci bir konfigürasyon (farklı prompt, farklı `AGENTS.md` veya daha küçük/hızlı model) ile eval'i `--baseline evals/my_baseline.json` parametresiyle tekrar çalıştır:
     ```bash
     python3 scripts/run_pass_k_eval.py \
       --suite evals/project_tasks.json \
       --k 5 \
       --model-id "candidate-v2" \
       --baseline evals/my_baseline.json
     ```
   - `pass^5` baz hattın altına düşerse betiğin `exit 1` ile güncellemeyi reddettiğini doğrula.
4. **Trade-off ADR Yazımı:** `docs/templates/adr-template.md` şablonunu kopyalayarak `docs/adr/ADR-LAB04-model-routing.md` dosyasını doldur: doğruluk vs. gecikme vs. maliyet tablosu + (varsa) yönlendirici hata riski.

## 3. Teslim Kriterleri
- [ ] `evals/project_tasks.json`, baseline JSON ve Markdown `pass^5` karşılaştırma raporu.
- [ ] `docs/adr/ADR-LAB04-model-routing.md` (sayısal trade-off tablosuyla).
- [ ] 3 dakikalık agent'sız savunma: *"Tek denemede %85 başarılı bir agent 5 ardışık çalıştırmada neden yalnızca %44,4 güvenilirdir? `temperature = 0` neden determinizm garantisi değildir?"*
