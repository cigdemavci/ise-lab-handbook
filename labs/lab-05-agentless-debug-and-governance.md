# Lab 5 — Agent'sız Debug Tatbikatı, Yönetişim Denetimi ve Köken Ölçümü

> **Kılavuz Referansı:** Bölüm 5–6 (s. 9–11) & Bölüm 8 (s. 13–14) · **Süre:** Yarım Gün / 120 dk · **Hedef Boyut:** İnsan, Yönetişim, Köken ve Ölçüm (Rubrik Boyut 5–6)

## 1. Amaç
Otomasyon yanlılığı ve beceri körelmesine (Bainbridge, 1983) karşı **agent kullanmadan hata ayıklama kasını korumak**; dış modele gönderilen loglarda veri gizliliği (maskeleme) ile lisans uyumluluğunu denetlemek ve kendi reposundan Bölüm 6 metrik raporunu çıkarmak.

## 2. Görev Adımları

### Bölüm A — Agent'sız Debug Tatbikatı (60 dk · TÜM AI Araçları Kapalı!)
1. Danışmanın veya akranının hazırladığı 2 kasıtlı hata içeren dalı çek (`git checkout lab/week-05-buggy` veya `experiments/appendix_h/seeded_defects_catalog.json` listesinden 2 hata seç).
2. **Kural:** Bu 60 dakika boyunca Copilot, Antigravity, Claude Code, Codex, Cursor veya sohbet tabanlı LLM **kesinlikle kapalıdır**. Yalnızca `python3`, `unittest`, `pdb`/debugger, `git bisect` ve resmi dokümantasyon kullanılır.
3. Hataların kök nedenini bul, düzelt, kalıcı regresyon testi ekle ve kaç dakikada çözdüğünü kaydet (*METR 2025 bulgusu*: algılanan hız vs. gerçek süre karşılaştırması için).

### Bölüm B — Maskeleme & Lisans Denetimi (30 dk)
1. Son 10 commit veya örnek log dosyasında kişisel veri (e-posta, TC kimlik, hasta ID, API anahtarı) sızıntısı olup olmadığını tara; maskeleme kontrol listesini doldur.
2. Projedeki tüm bağımlılıkların (varsa `requirements.txt` / `pyproject.toml`) lisanslarını kontrol et (copyleft/GPL çatışması var mı?).
3. Sistemin AB Yapay Zekâ Yasası (EU AI Act) Ek III / Ek I kapsamına girip girmediğini 1 paragrafta değerlendir (bkz. kılavuz s. 10 takvimi).

### Bölüm C — Köken Trailer'ı ve Baseline Metrik Raporu (30 dk)
1. `.githooks/prepare-commit-msg` hook'unu etkinleştir (`git config core.hooksPath .githooks`) ve `verify_provenance_trailer.py` ile doğrula.
2. Kendi deponda dönem sonu öncü + geride kalan metrik raporunu üret:
   ```bash
   python3 scripts/collect_sdlc_metrics.py --since "90 days ago" --csv docs/labs/lab-05-metrics.csv
   ```
3. Goodhart tuzağına düşmeden *hız + istikrar* metriklerini birlikte yorumlayan yarım sayfalık değerlendirme yaz.

## 3. Teslim Kriterleri
- [ ] Agent'sız çözülen 2 hatanın kök neden analizi, regresyon testleri ve süre kaydı.
- [ ] Maskeleme, lisans ve EU AI Act kontrol özeti (`docs/labs/lab-05-governance.md`).
- [ ] `collect_sdlc_metrics.py` çıktısı (`lab-05-metrics.csv` + Markdown tablo).
- [ ] Final 5 dakikalık sözlü savunma → [Bölüm 8 Davranışsal Yetkinlik Rubriği](../rubric/competency-rubric-tr.md) üzerinden değerlendirilir.
