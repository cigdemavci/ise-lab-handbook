# Agent Log

Ajan destekli çalışmaların kaydı. Yalnızca sona ekleme yapılır (append-only); geçmiş kayıtlar değiştirilmez.
Format, [agentic-pattern-library](https://github.com/cigdemavci/agentic-pattern-library) deposundaki agent log ile aynıdır.

---

## LOG-0001 — Faz 0: Kaynakça düzeltmeleri

- **Tarih:** 2026-12-09
- **İstek:** Lab–literatür karşılaştırmasından çıkan aksiyon planının Faz 0'ını uygula: konusuyla uyuşmayan W kaynaklarını düzelt, Lab-01'e slopsquatting kaynağını ekle.
- **HOTL sınıfı:** A (yalnızca doküman; kod, politika veya CI değişikliği yok)
- **Branch / PR:** `claude/faz0-kaynakca-duzeltmeleri`
- **Commit'ler:** bu PR'daki commit'ler
- **Yapılanlar:**
  - W12 (TR+EN): SWE-bench iki kez listeleniyordu; ikinci kaynak EvalPlus (Liu et al., NeurIPS 2023, arXiv:2305.01210) ile değiştirildi.
  - W13 (TR+EN): Ajan örüntü kataloğu yerine Barr et al. (2015), *The Oracle Problem in Software Testing: A Survey*, IEEE TSE, doi:10.1109/TSE.2014.2372785.
  - W15 (TR+EN): SWE-bench yerine Jia & Harman (2011), *An Analysis and Survey of the Development of Mutation Testing*, IEEE TSE, doi:10.1109/TSE.2010.62.
  - W22 (TR+EN): CaMeL (prompt injection) yerine Chen et al. (2024), *AgentPoison*, NeurIPS 2024, arXiv:2407.12784.
  - Değişen kaynak satırlarında bağlantı metnine yazar, yıl ve başlık eklendi.
  - Lab-01'e "Okuma ve Kanıt" bölümü eklendi: Spracklen et al. (USENIX Security 2025) ve Greshake et al. (AISec 2023).
- **Doğrulama:** Yeni kaynakların künyeleri (yazar, başlık, yayın yeri, DOI/arXiv) 2026-12-09'da web aramasıyla kontrol edildi. Bağlantılar markdown olarak elle gözden geçirildi; otomatik link kontrolü çalıştırılmadı (depoda CI yok).
- **Yapılmayanlar:** Değişmeyen W maddelerindeki genel "Konuya özgü referans" etiketlerine başlık eklenmedi; bu Faz 1'deki yeniden yazımla birlikte yapılacak. Lab-01'in İngilizce sürümü olmadığı için yalnızca Türkçe metin güncellendi.
- **Bekleyen insan kararı:** Faz 1.1 için 4 bölümlü W şablonunun onayı.

---

## LOG-0002 — Faz 1.1–1.2 başlangıcı: W şablonu ve W13 örneği

- **Tarih:** 2026-12-09
- **İstek:** Onaylanan 4 bölümlü W şablonunu uygula; W11–W18 yeniden yazımına W13 örneğiyle başla.
- **HOTL sınıfı:** A (yalnızca doküman)
- **Branch / PR:** `claude/faz1-w-sablonu` (Faz 0 branch'i üzerine; önce o PR birleşmeli)
- **Commit'ler:** bu PR'daki commit'ler
- **Yapılanlar:**
  - `docs/ai-native/_template.md`: onaylanan şablon (Kavram, Literatürdeki yeri, Uygulama rehberi, Alıştırma, Kaynaklar).
  - W13 (TR+EN) şablona göre yeniden yazıldı. Alıştırma `labs/video-tracking` üzerine kuruldu: sahne tanımından bağımsız oracle, snapshot testiyle karşılaştırma ve kasıtlı hata. Kaynaklar: Barr et al. (2015), Chen et al. (2018), Liu et al. (2023).
- **Doğrulama:** Chen et al. (2018) künyesi web'de doğrulandı (diğerleri LOG-0001'de). Alıştırmadaki kasıtlı hata yerel olarak çalıştırıldı: `distance <= 0` kimlikleri her karede yeniliyor (1,2,3 → 4,5,6 …); ilk taslaktaki `2 ** 2` önerisinin hata üretmediği görüldü ve metin düzeltildi. Facade çıktısının sahne tanımındaki konumlarla birebir örtüştüğü doğrulandı. Mevcut test paketi değişiklik yapılmadan geçti.
- **Yapılmayanlar:** W11, W12, W14–W18 henüz yeniden yazılmadı. W41'e (metamorfik test) ileri referans verildi; madde Faz 2'de eklenecek.
- **Bekleyen insan kararı:** W13 örneğinin üslup ve derinlik açısından onayı; onaydan sonra kalan yedi madde aynı yapıyla yazılacak.

---

## LOG-0003 — Faz 1.2: W11–W18 yeniden yazımı

- **Tarih:** 2026-12-09
- **İstek:** Kullanıcı W şablonunu onayladı ve W13 örneğini incelemeden kalan maddelerin yazılıp gönderilmesini istedi ("Gönder, sonra review edeceğim").
- **HOTL sınıfı:** B. **Düzeltme:** LOG-0001 ve LOG-0002'de bu dokümantasyon değişiklikleri "A" olarak sınıflandırılmıştı. agentic-pattern-library `policy/autonomy.json` kuralına göre `docs/**` yolları B sınıfıdır (bir CODEOWNER onayı). Bu depoda ayrı bir politika dosyası yok; aynı kural esas alınırsa LOG-0001 ve LOG-0002 de B sınıfıdır. PR'lar zaten insan onayı bekliyor.
- **Branch / PR:** `claude/faz1-w-sablonu` (Faz 0 branch'i üzerine)
- **Commit'ler:** bu PR'daki commit'ler
- **Yapılanlar:**
  - W11, W12, W14, W15, W16, W17, W18 (TR+EN) şablona göre yeniden yazıldı. Her maddede kavram, literatür, uygulama rehberi, konuya özgü alıştırma ve en az üç kaynak var. Alıştırmalar Lab'ın kendi materyallerine bağlandı: `labs/video-tracking`, Lab-04 eval koşucusu, `policy/autonomy.json`.
  - Kullanılan yeni kaynaklar: Chen et al. 2021 (pass@k), Liang et al. 2023 (HELM), Sainz et al. 2023 (kontaminasyon), Jimenez et al. 2024 (SWE-bench), Yao et al. 2025 (τ-bench), Parry et al. 2021 (flaky test), Just et al. 2014 (mutant geçerliliği), Zheng et al. 2023 (LLM-as-a-judge), Felderer & Schieferdecker 2014 (risk tabanlı test), Avizienis et al. 2004 (güvenilirlik), Basili et al. 1994 (GQM), Forsgren et al. 2021 (SPACE), Becker et al. 2025 (METR), Peng et al. 2023 (Copilot), Yang et al. 2024 (SWE-agent), Xia et al. 2024 (Agentless).
- **Doğrulama:**
  - Künyeler 2026-12-09'da web aramasıyla kontrol edildi. Just et al. (2014) için DOI bulunamadı; yazarın PDF'ine bağlantı verildi. Avizienis et al. için DOI doğrulanamadı; IEEE Xplore kaydına bağlantı verildi. SPACE için önce tahmin edilen DOI yanlıştı; Crossref kaydındaki DOI kullanıldı.
  - Metindeki sayısal iddialar kaynaklarla karşılaştırıldı: METR (%19 daha uzun, ~%20 hızlı algı), Peng et al. (%55,8), EvalPlus (pass@k'da %19,3–28,9 düşüş), τ-bench (pass^8 < %25).
  - W14: 5 denemede 4 başarı için %95 Wilson aralığı hesaplandı (0,376–0,964); ilk taslaktaki "%40–%95" değeri "%38–%96" olarak düzeltildi. Video-tracking test paketi 20 kez çalıştırıldı, 20/20 geçti (deterministik).
  - W15: Alıştırmanın anlamlı olduğunu görmek için mevcut testlere karşı 10 elle mutant denendi; 4'ü öldürüldü, 6'sı hayatta kaldı (sınır karşılaştırmaları, `elif track.missed == 1` → `>= 1`, boyut filtresinde `and` → `or`, `sorted()` kaldırma, varsayılan `max_missed`). Bir kısmı varsayılan yapılandırmada eşdeğer. Sonuç öğrencilere cevap vermemek için alıştırma metnine yazılmadı.
  - Betikle denetim: 16 dosyanın hepsinde şablonun 5 bölümü var, her birinde en az 3 kaynak var ve alıştırma görevleri birbirini tekrar etmiyor.
- **Yapılmayanlar:** W11'de önerilen "yakın geçen nesnelerde kimlik karışması" örneğinin mevcut takipçide gerçekten oluştuğu doğrulanmadı (alıştırmada "örneğin" olarak geçiyor). Faz 1.3 (W maddeleri için CI kontrol betiği) henüz yapılmadı. W19–W40 henüz yeniden yazılmadı.
- **Bekleyen insan kararı:** W11–W18 metinlerinin incelemesi. Faz 0 PR'ı (#2) birleştikten sonra bu PR'ın base'inin `main`'e çevrilmesi.
