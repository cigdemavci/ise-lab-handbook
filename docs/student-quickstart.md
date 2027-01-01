# Öğrenci Hızlı Başlangıç Kılavuzu (Tek Sayfalık Özet Kart)

> **Dr. Çiğdem Avcı Research Lab** · TOBB ETÜ Bilgisayar Mühendisliği Bölümü  
> **Tam Rehber:** [`README.md`](../README.md) · **UML Diyagramları:** [`visual-architecture-uml.md`](visual-architecture-uml.md) · **5 Haftalık Lablar:** [`labs/`](../labs/README.md)

---

## 1. 5 Dakikada Proje Kurulumu (Kopyala–Yapıştır)

```bash
# 1) Önce tarayıcıda "Use this template" ile kendi deponu aç:
#    https://github.com/cigdemavci/ise-project-template/generate

# 2) Deponu klonla
git clone https://github.com/<kullanici-adin>/<proje-adin>.git
cd <proje-adin>

# 3) Önce devralınan workflow'u ve Actions ayarlarını kontrol et; bootstrap planını incele:
./scripts/bootstrap.sh --owner "@cigdemavci @takim-lideri" --with-optional-workflows --dry-run
# Eksik kurulum veya planlı mod/owner/hook değişimi için uygula:
./scripts/bootstrap.sh --owner "@cigdemavci @takim-lideri" --with-optional-workflows
# (Alternatif olarak kontrol düzlemi ayrımı için: --mode reusable)

# 4) Revision ve gerçek test sonucunu kaydet (sabit sayı yok):
git rev-parse HEAD
python3 --version
python3 -m unittest discover -s tests -v
```

> **Kanonik kurulum:** [Template adoption guide](https://github.com/cigdemavci/ise-project-template/blob/main/docs/adoption-guide.md). Kaynak şablon SHA, gerçek test sayısı/exit code ve smoke-test sonuçlarını kaydet. CODEOWNERS, Actions ve zorunlu kontrolleri danışmanla doğrula; korumalı dala PR ile gönder. Ajan bypass kullanmaz.

---

## 2. Hızlı Karar Ağacı: "Şu An Ne Yapmalıyım?"

| Durum | Ne Yapmalısın? |
| :--- | :--- |
| **Küçük doküman / UI değişikliği** *(Düşük Risk)* | Yeni dal aç → agent otonom çalışabilir → `unittest` yeşil → PR aç → 1 inceleme. |
| **Yeni iş mantığı / yeni kütüphane** *(Orta Risk)* | Önce `docs/templates/spec-template.md` yaz → yeni paketi PyPI'da doğrula ve `.github/allowed-packages.txt`'ye ekle → diff mutation (`>= %80`) yeşil → 1 kıdemli/danışman onayı. |
| **`src/auth/`, `src/payments/`, `migrations/`, CI/hook, yeni ağ/PII** *(Yüksek Risk)* | **Kod yazmadan önce Plan modu + insan onayı!** → 1. commit'te kilitli testleri yaz (`D3`) → 2. commit'te kodu yaz → PR'da Spec/ADR + GSN & `D1–D5` doldur → farklı aileden eleştirmen (`Sn4`) + 2 onay. |
| **Agent kilitli testi değiştirmek istiyor** | **İzin verme!** Hatayı `src/` kodunda çöz. Gereksinim gerçekten değiştiyse kendin ayrı PR aç; danışman inceleyip Ruleset bypass ile birleştirir. |
| **PR açtım, CI eksik `D1–D5` dedi** | PR açıklamasını düzenleyip Spec bağlantısı + `D1–D5` kutucuklarını doldur; `edited` olayı CI'ı otomatik yeniden çalıştırır. |
| **Üretimde / deneyde beklenmedik hata çıktı** | Önce **rollback** yap, sonra kök nedeni `AGENTS.md`, Spec veya negatif test kuralına dönüştür. |

---

## 3. Her Gün Kullanacağın 6 Komut

```bash
# 1. Tüm birim, sözleşme, negatif ve güvenlik testlerini çalıştır
python3 -m unittest discover -s tests -v

# 2. PR açmadan önce kendi dalının risk düzeyini gör
python3 scripts/classify_risk.py --base main --head HEAD

# 3. Kilitli test veya assert silme ihlali var mı kontrol et (D1)
python3 scripts/check_test_lock.py --base main --head HEAD

# 4. Değişen src/ dosyalarında diff tabanlı mutation skorunu ölç (Sn2 / D2)
python3 scripts/run_diff_mutation.py --base main --head HEAD --threshold 0.80

# 5. Model veya AGENTS.md değiştirdiğinde pass^5 güvenilirliğini ölç (Bölüm 4)
python3 scripts/run_pass_k_eval.py --suite evals/sample_tasks.json --k 5 --baseline evals/baseline_report.json

# 6. Köken trailer'ı ekleyerek commit at (Bölüm 6)
ISE_PROVENANCE=ai-generated ISE_AGENT_HARNESS="google-antigravity@2.x" \
ISE_MODEL_ID="google/gemini-4" ISE_SPEC_REF="SPEC-001" \
ISE_VERIFICATION="human-negative-tests; critic=anthropic/claude" \
git commit -m "feat: implement ..."
```

---

## 4. PR Açmadan Önce 60 Saniyelik Son Kontrol Listesi

- [ ] **1 görev = 1 temiz oturum** (eski sohbet bağlamı taşınmadı).
- [ ] **Testler koddan önce** yazıldı (`tests/contract/`, `tests/negative/` kilitli; `assert` silinmedi).
- [ ] **Gizli anahtar yok** (`.env`, API key, token, gerçek kişisel veri yok).
- [ ] **Yeni paket doğrulandı** (PyPI'da var + `.github/allowed-packages.txt` içinde).
- [ ] **Anlama borcu yok** — PR'daki her kritik satırı AI olmadan 3 dakikada anlatabilirim.
- [ ] **CI tamamen yeşil** (`Risk`, `Secret`, `D1`, `Deps`, `D4`, `Sn2`, Yüksek riskte `D3`).

---

## 5. Haftalık Toplantıya Getirilecek 4 Çıktı

1. Yeşil CI'lı **PR bağlantısı**
2. İlgili **Spec / ADR** (yüksek riskte **GSN & `D1–D5`**)
3. İlgili haftanın **Lab raporu** veya **`collect_sdlc_metrics.py`** özeti
4. **3–5 dakikalık agent'sız sözlü savunma** hazırlığı ([Bölüm 8 Rubriği](../rubric/competency-rubric-tr.md))
