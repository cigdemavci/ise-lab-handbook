# Lab 3 — Anlama Borcu (Comprehension Debt), Spec Sözleşmesi ve Kör Akran Testi

> **Kılavuz Referansı:** Bölüm 3 (s. 7–8) · **Süre:** 90 dk (İkili / Akran Çalışması) · **Hedef Boyut:** Bağlam ve Bakım (Rubrik Boyut 3)

## 1. Amaç
*"Ekibin açıklayamadığı kod birleştirilmez"* ve *"Spec bir sözleşmedir"* ilkelerini uygulamalı olarak sınamak. Yalnızca `AGENTS.md` ve `spec-template.md` belgelerinin, kodu hiç görmemiş bir ekip arkadaşının modül davranışını eksiksiz anlamasına yetip yetmediğini ölçmek.

## 2. Görev Adımları (A ve B Öğrencisi Eşleşmesi)
```bash
git checkout -b lab/week-03-spec-comprehension
```

1. **Modül ve Spec Hazırlama (Öğrenci A — 35 dk):**
   - `docs/templates/spec-template.md` şablonunu kullanarak yeni bir küçük modül (ör. risk puanlayıcı, kota sınırlayıcı veya veri doğrulayıcı) için **kabul kriterleri, sınır koşulları, hata kodları ve veri şemasını** dondur (`docs/specs/SPEC-LAB03.md`).
   - Modüle özgü mimari sınırları ve yasak kalıpları `AGENTS.md` içine 5–8 net maddeyle ekle.
   - Önce kilitli sözleşme/negatif testleri (`tests/contract/`, `tests/negative/`) commit et, ardından implementasyonu `src/` altına yaz.
2. **Kör Akran Testi (Öğrenci B — 20 dk):**
   - Öğrenci B, `src/` kodunu **hiç açmadan** yalnızca `AGENTS.md` + `docs/specs/SPEC-LAB03.md` belgelerini okur.
   - Öğrenci B şu 4 soruyu yazılı yanıtlar:
     1. Modülün normal akışta ne döndürdüğünü ve hangi sınır değerlerde hata fırlattığını açıkla.
     2. Modülün hangi yan etkileri/bağımlılıkları yasaktır?
     3. Üretimde arıza çıkarsa ilk geri alma (rollback) adımı nedir?
     4. Belgede belirsiz kalan ve bir agent'ın tahminle doldurmak zorunda kalacağı en az 2 boşluk bul.
3. **Kök Nedeni Kurala Dönüştürme (Öğrenci A — 15 dk):**
   - Öğrenci B'nin bulduğu belirsizlikleri `SPEC-LAB03.md`, `AGENTS.md` ve gerekiyorsa yeni bir negatif teste kural olarak dönüştür.
   - `python3 scripts/check_cumulative_drift.py --days 14` çıktısını rapora ekle.

## 3. Teslim Kriterleri
- [ ] `docs/specs/SPEC-LAB03.md` ve güncellenmiş `AGENTS.md` PR içinde.
- [ ] Öğrenci B'nin kör açıklaması + bulunan belirsizlikler + bunların kurala dönüştürüldüğü 2. commit (`docs/labs/lab-03-peer-review.md`).
- [ ] 3 dakikalık agent'sız savunma: *"Yerel checkpoint (`/rewind`) neden üretim rollback'i yerine geçmez?"*
