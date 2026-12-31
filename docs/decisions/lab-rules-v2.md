# Lab Kuralları v2 — Karar Kaydı

[English version](lab-rules-v2.en.md) · [Ana İçindekiler Dizini](../../WIKI_TOC.md) · [Değişiklik günlüğü](../../CHANGELOG.md)

- **Tarih:** 2026-12-08
- **Durum:** Önerildi. İnsan onayı ve birleştirme bekliyor (dal `claude/lab-rules-v2`). Bekleyen kararların tek listesi: [§6](#6-bekleyen-insan-kararları).
- **Önceki sürüm:** `archive/v1.0` dalı (`main` @ `c2106b2`). `ise-project-template` için önceki sürüm `v1.1` etiketidir.
- **Karar sahibi:** Lab sorumlusu (Dr. Çiğdem Avcı). Bu kayıt bir agent (Claude) tarafından hazırlandı. Farklı model ailesinden bağımsız inceleme yapılmadı (D4 açık).

## 1. Sorun

Lab sisteminde birbiriyle çelişen veya kapsamı belirsiz kurallar vardı:

- Negatif ve kabul testlerini kim yazar?
- Risk düzeyi (Düşük/Orta/Yüksek) ile HOTL sınıfı (A/B/C) nasıl ilişkili?
- D4 ne anlama gelir?
- Kilitli test hangi yolla değiştirilir?
- Hangi kural seti nerede geçerlidir?

Ayrıca test sayısı, kılavuz sürümü, sayfa numaraları ve savunma süreleri belgeler arasında tutarsızdı.

## 2. Karar süreci

1. **Mevcut kuralların envanteri:** handbook, `ise-project-template`, HOTL tutorial ve rubrik okundu. Şablonun testleri çalıştırıldı (118/118).
2. **Lab içi kaynaklar:** *Agent Destekli SDLC Güvence Kılavuzu v3.4* (§2, §7, Kart) ve *AI-Native Test Mühendisliği v2.1* (§3.2, §4, §13.3, §15.1).
3. **Endüstri taraması** (8 Aralık 2026, web araması). Kaynaklar Bölüm 5'te. Önemli not: kaynakların çoğu satıcı blogu, ön baskı veya uygulayıcı yazısıdır. Standart niteliğindeki tek dayanak DO-178C'nin bağımsızlık ilkesidir. Bulgular yön gösterici kabul edildi, kesin kanıt sayılmadı.
4. **Seçenekler, gerekçe ve kanıt:** her karar için alternatifler yazıldı. Mümkün olan yerde lab'da ölçüm yapıldı (Bölüm 4).
5. **Uygulama:** değişiklikler yeni bir dalda yapıldı. Önceki sürüm arşiv dalında korunuyor.

## 3. Kararlar

### DEC-01 — Test yazarlığı kritikliğe bağlıdır

**Karar (lab sorumlusunun kararı, bu kayıtta tanımlandı):** Kritik bir gereksinimin testini öğrenci (insan) yazar. Kritik olmayan testleri agent yazabilir.

**"Kritik" tanımı.** Aşağıdakilerden biri doğruysa test kritiktir:

1. Test, şablonun risk sınıflandırıcısına göre **Yüksek** riskli bir değişikliği korur. Örnek: yetkilendirme, ödeme, kişisel veri, DB şeması, CI/hook/politika.
2. Testin bağlı olduğu gereksinim, risk analizinde **Yüksek** önceliklidir (AI-Native Test Mühendisliği v2.1 §13.3 biçiminde).
3. Test `tests/contract/`, `tests/regression/` veya `tests/negative/` altındadır.

**Kim ne yapar?**

| | Kritik | Kritik değil |
|---|---|---|
| Kabul kriteri ve beklenen sonuç (oracle) | Öğrenci yazar; danışman onaylar | Öğrenci onaylar |
| Test kodu | Öğrenci yazar. Agent yalnızca **önerir**, dosyaya yazmaz. | Agent yazabilir |
| Testin kanıt değeri | Bağımsız kanıt | Yardımcı kanıt. Bağımsız kanıt sayılmaz. |
| Mevcut testi değiştirmek | Yalnızca öğrenci; kilitliyse danışman bypass'ı (DEC-04) | Assert silmek ve skip eklemek yasak. Değişiklik insan onayı ister. |

**Gerekçe.**

- *Endüstri:* DO-178C'de "bağımsız doğrulama" zorunluluğu kritiklik seviyesiyle artar. Doğrulayan kişi, ürünü üreten kişi olamaz.
- *Ölçüm:* Agent'ın yazdığı test yamalarının %80,2'sinde oracle sinyali zayıf ya da yok ("All Smoke, No Alarm", 2026, ön baskı).
- *Gerekçe:* Kodu ve testi aynı süreç yazarsa test, kodun varsayımlarını miras alır (Fowler, "Tests as data").
- *Lab içi:* v2.1 §3.2 "AI tarafından üretilen kod, test ve başarılı test sonuçları tek başına bağımsız doğrulama oluşturmaz" der. §4, test üretim agent'ının eski testleri değiştiremeyeceğini söyler.

**Değerlendirilen alternatifler.**

- *Her testi insan yazsın:* Kritik olmayan işte maliyet yüksektir. Lab'ın agent ile çalışmayı öğretme amacıyla da çelişir.
- *Her testi agent yazsın, insan incelesin:* Oracle bağımsızlığı kaybolur ve otomasyon yanlılığı riski doğar (kılavuz v3.4 §5).
- *Orta yol (v2.1 §15.1):* İnsan AC ve oracle'ı yazar, kodu agent üretir. Kritik olmayan testlerde bu kullanılabilir. Kritik testlerde lab sorumlusunun kararı gereği kodu da öğrenci yazar. Amaç, öğrencinin kritik davranışı kendi eliyle sınamasıdır (agent'sız savunma ile uyumlu).

**Video tracking'e uygulaması.**

- v2.1 §13.3'e göre R1 (kimlik), R2 (sınır/timeout), R3 (tespit) ve R5 (test zayıflatma) **Yüksek** önceliklidir. Bunlara bağlı AC01–AC09 testleri kritiktir ve öğrenci yazar.
- R4 (export) **Orta** önceliklidir. AC10 ve atölyedeki sıfır kare görevi bu sınıfa girer; testi agent yazabilir. Atölyenin mevcut yönergesi bu yüzden geçerli kalır.

### DEC-02 — Risk düzeyi ve HOTL sınıfı iki ayrı eksendir

**Karar.** Risk düzeyi "değişiklik ne kadar tehlikeli?" sorusunu cevaplar. HOTL sınıfı ise "birleştirme kararını kim verir?" sorusunu cevaplar; bir **yetki sınıfıdır**, kritiklik sınıfı değildir. Sınıf, risk düzeyinden türetilir:

| Risk düzeyi | HOTL sınıfı | Öğrenci projesi | Lab sorumlusunun depoları (ör. `agentic-pattern-library`) |
|---|---|---|---|
| Düşük | A | Kapılar yeşil + **1 insan onayı**. Otomatik birleştirme yok. | Kapılar yeşil + veto süresi dolunca otomatik birleştirme |
| Orta | B | 1 kıdemli/danışman onayı | 1 CODEOWNER onayı |
| Yüksek (ürün: auth, ödeme, kişisel veri, şema) | B (2 onay) | Önce plan; mimari + güvenlik onayı | Aynı |
| Yüksek (kontrol düzlemi: CI, kural, eşik, kabul kararı) | C | Yalnız insan | Yalnız insan |
| Sınıflandırılamayan yol | B | Onay gerekir | Onay gerekir |

Öğrenci projelerinde veto süresi uygulanmaz, çünkü otomatik birleştirme yoktur. Lab sorumlusunun depolarında veto süresi **24 saattir**. Öğrenci projelerinde otomatik birleştirme ileride açılırsa süre 48–72 saat olur.

**Gerekçe.**

- *Microsoft:* En düşük katmanda agent PR açar ama birleştiremez. Tam otomasyon yalnızca düşük riskli ve geri alınabilir işe verilir.
- *Augment Code (Temmuz 2026):* Agent'lar PR açmakta güvenilir bulundu; birleştirme kararı hâlâ insan onayının arkasındadır.
- *PagerDuty:* Otonomi yazılı bir politikadır; politikanın kapsamadığı her şey insana gider. "Bilinmeyen yol = B" kuralı bunun karşılığıdır.
- *GitHub:* Copilot PR'ında görevi başlatan kişinin onayı zorunlu onay sayısına katılmaz.
- *Lab içi:* Şablonun onay politikasında `low: min_approvals 1` zaten bağlayıcıydı. "Otonom" sözcüğü yalnızca yerel düzenleme modunu anlatıyordu; bu kayıtla netleştirildi.

**Alternatif.** HOTL A sınıfını öğrencilere de açmak. Reddedildi: öğrencinin anlama borcu ve agent'sız savunma kuralı, her birleştirmede bir insanın değişikliği okumasını gerektirir.

### DEC-03 — D4'ün tanımı

**Karar.** D4 = "Model eleştirmeni, kodu yazan modelden **farklı bir aileden** geliyor." Bu bir defeater kontrolüdür ve kanıtı köken trailer'ındaki model ailesi kaydıdır. D4 her zaman **yardımcı kanıttır** ve hiçbir zaman tek başına birleştirme gerekçesi olamaz. HOTL tutorial'daki "köken (D4)" ifadesi "köken trailer'ı ve eleştirmen ailesi (D4)" olarak düzeltildi.

**Gerekçe.**

- Farklı aileden eleştirmen, aynı aileden eleştirmenden farklı hatalar buluyor (örtüşme %41,2; arXiv 2610.01471).
- Ancak genel doğrulukta üstünlüğü gösterilemedi. Büyük modellerin hataları, sağlayıcılar arasında bile yüksek korelasyon gösteriyor.
- Bu bulgu kılavuz v3.4 §2 ile (Knight & Leveson 1986) ve v2.1 §15.3 ile ("ayrı bağlamlar korelasyonlu hataları azaltır ama tek başına bağımsızlık sağlamaz") tutarlıdır.

**Alternatif.** D4'ü zorunlu bir CI kapısı yapmak. Reddedildi: kanıt bu kadar güçlü değil. Aynı aileden yeni bir oturumda yapılan inceleme de anlamlı bir bağlam bağımsızlığı sağlıyor.

### DEC-04 — Kilitli test yalnızca ruleset bypass ile değişir

**Karar.**

- Kilitli testi değiştirmenin tek meşru yolu GitHub Ruleset bypass'ıdır. Bypass, CODEOWNERS incelemesinden sonra yalnızca danışman veya depo sorumlusu tarafından kullanılır.
- Bypass modu `pull_request` olmalıdır; `always` veya `exempt` kullanılmaz.
- `ALLOW_LOCKED_TEST_CHANGE` ortam değişkeni hiçbir kodda okunmuyordu. Bu ölü referans `check_test_lock.py`'den kaldırıldı.
- Şablondaki örnek ruleset'in bypass modu `always` → `pull_request` yapıldı.

**Gerekçe.**

- GitHub'a göre normal bypass açık bir "cam kırma" eylemidir ve belirgin denetim sinyali bırakır. `exempt` türü ise kuralı sessizce atlar.
- `pull_request` modu bypass'ı PR ile sınırlar ve doğrudan push'u engeller.
- Bir ortam değişkeni, kontrol ettiği değişikliğin içinden (workflow dosyası) açılabilir. Bu, kılavuz v3.4'ün "agent kendi denetim mekanizmasını değiştiremez" ilkesine aykırıdır.

**Alternatif.** Ortam değişkenini gerçekten uygulamak. Reddedildi: değişkeni kimin ayarladığının denetim izi zayıf kalır, ve korunması için ayrıca ortam koruması gerekir.

### DEC-05 — Kural setlerinin hiyerarşisi

**Karar.** Kural kaynakları ve öncelik sırası şöyledir:

1. **İlkeler (bağlayıcı değil, kaynak):** Agent Destekli SDLC Güvence Kılavuzu v3.4 ve AI-Native Test Mühendisliği v2.1.
2. **Bağlayıcı uygulama:** CI kapıları, ruleset ve CODEOWNERS. Çelişkide her zaman bunlar kazanır.
3. **Depo kuralları (`AGENTS.md`):**
   - Öğrenci projesinde `ise-project-template`'in AGENTS.md dosyası geçerlidir.
   - Handbook'ta yeni eklenen `AGENTS.md` geçerlidir.
   - `agentic-pattern-library`'de kendi HOTL politikası (`policy/autonomy.json`) geçerlidir. HOTL politikası **yalnızca o depoda** bağlayıcıdır.
   - Alt dizinde AGENTS.md varsa, düzenlenen dosyaya en yakın olan geçerlidir.
4. **Araç dosyaları** (CLAUDE.md, GEMINI.md, hook'lar): Yerel ve hızlı geri bildirimdir. AGENTS.md ile çelişemez.
5. **Kullanıcı talimatı:** Agent'a verilen sohbet talimatı 3 ve 4'ün önüne geçebilir, ama 2'nin önüne geçemez.

**Gerekçe.** AGENTS.md belirtimi "düzenlenen dosyaya en yakın AGENTS.md kazanır; açık sohbet talimatı her şeyi geçersiz kılar" der. Araçlar bunu farklı uygular: Codex dosyaları birleştirir, Claude Code CLAUDE.md'den `@AGENTS.md` ile içe aktarır. Bu yüzden bağlayıcı karar araç dosyasına değil CI'a bırakıldı (kılavuz v3.4 Kart: "yerel kontrol hızlıdır, CI bağlayıcıdır").

**Handbook'un durumu.** Handbook'ta daha önce hiçbir agent kuralı yoktu. Yeni `AGENTS.md` dosyası handbook'un risk düzeylerini ve video tracking test kurallarını tanımlar.

### DEC-06 — Video tracking testlerinin düzeni

**Karar.** Dosyalar taşınmaz:

- Mevcut 9 test `tests/test_tracking.py` içinde **temel (baseline) takım** olarak kalır. Agent bu dosyadaki assert'leri değiştiremez; yalnızca gerekçe docstring'lerine dokunabilir.
- Yeni kritik testler (AC01–AC09) öğrenci tarafından `tests/test_ai_native_tracking.py` dosyasına yazılır. Bu, v2.1 §15.2'deki dosya adıdır.
- Kritik olmayan yeni testler ayrı bir dosyada agent tarafından yazılabilir.

**Gerekçe.** Testleri `tests/unit` ve `tests/negative` olarak bölmek, atölye komutlarını (`-k unsubscribe`) ve v2.1'in sabitlenmiş commit'e dayanan izlenebilirliğini bozar. DEC-01 kritikliği gereksinime bağladığı için dizin ayrımına gerek kalmaz.

**Önceki önerimin geri alınması.** 8 Aralık'taki sohbette bu dizin ayrımını ben önermiştim. Bu karar o öneriyi geri alır.

### DEC-07 — Tutarlılık düzeltmeleri

| Konu | Eski | Yeni | Gerekçe |
|---|---|---|---|
| Şablon test sayısı | "Ran 60 tests", "29+" | "Tüm testler OK (v1.1'de 118 test)". Sabit sayı yazılmaz. | Sayı her sürümde değişiyor; sabit sayı öğrenciye "kurulum bozuk" izlenimi veriyor. |
| Kılavuz sürümü | README'de v2.9 | v3.4 | Atölye ve okumalar v3.4 kullanıyor. |
| Sayfa numaraları | Lab başlıkları ile `labs/README` arasında farklı | v3.4'e göre: B1 s. 4–5, B2 s. 5–7, B3 s. 7–8, B4 s. 8–9, B5 s. 9–10, B6 s. 10–11, B8 s. 13–14 | v3.4 PDF'inden okundu. |
| Sözlü savunma | 3 dk / 3–5 dk / 5 dk | Haftalık lab ve PR: 3 dk. Dönem sonu: 5 dk, rubrikteki "4 sorudan 3" kuralı. | Rubrik dönem sonu değerlendirmesidir. Haftalık savunma kısa ve biçimlendiricidir. |

## 4. Lab içi kanıt

v2.1 §16'daki 7 aday AC testi (AC01–AC06, AC08) `labs/video-tracking` üzerinde geçici bir kopyada çalıştırıldı:

- 16/16 test geçti (9 temel + 7 aday), Python 3.13.18.
- El ile mutant seti ([`hand_mutants.py`](../../labs/video-tracking/quality/hand_mutants.py)): **9/15 → 11/15** yakalandı. AC05, M01'i (eşleştirme eşiği); AC02, M11'i (durum temizliği) yakaladı.
- Hayatta kalan 4 mutant: M07 (Strategy değişimi), M09, M13 ve M14. Bunlara karşılık gelen AC yok.

Aday testler depoya **eklenmedi**. DEC-01'e göre bunlar kritik testler olduğu için öğrenci yazacak. Bu çalıştırma yalnızca kararın uygulanabilir olduğunu gösterir. Bağımsız bir yeniden üretim değildir.

## 5. Kaynaklar

- Microsoft Learn — [Define risk-based autonomy and action boundaries](https://learn.microsoft.com/en-gb/training/modules/governance-guardrails-operations/2-define-risk-based-autonomy)
- Augment Code — [Autonomous engineering loop](https://www.augmentcode.com/guides/autonomous-engineering-loop) · [Agentic code review authority boundaries](https://www.augmentcode.com/guides/agentic-code-review-authority-boundaries)
- PagerDuty — [Before AI ships code, show me the receipts](https://www.pagerduty.com/eng/before-ai-ships-code-show-me-the-receipts/)
- Addy Osmani — [Agentic Autonomy Levels](https://addyosmani.com/blog/agentic-autonomy-levels/)
- GitHub Docs — [Reviewing Copilot PRs](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/review-copilot-prs) · [Ruleset exemptions changelog (2025-09)](https://github.blog/changelog/2025-09-10-github-ruleset-exemptions-and-repository-insights-updates/) · [Managing rulesets](https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/managing-rulesets-for-a-repository)
- Agent tarafından yazılan test oracle'ları — [All Smoke, No Alarm (arXiv 2606.18168)](https://arxiv.org/pdf/2606.18168) · [Who Verifies the Builder? (arXiv 2610.28667)](https://arxiv.org/pdf/2610.28667) · [Fowler, Tests as data](https://martinfowler.com/articles/tests-as-data.html)
- Çapraz model incelemesi — [When Does a Second Model Help? (arXiv 2610.01471)](https://arxiv.org/pdf/2610.01471) · [Cross-model independence notes](https://www.agentpatterns.ai/verification/cross-model-review-independence/index.md)
- AGENTS.md — [Format reference](https://www.mintlify.com/agentsmd/agents.md/reference/format) · [Monorepo guide](https://www.mintlify.com/agentsmd/agents.md/guides/monorepos)
- DO-178C bağımsızlık — [Rapita Systems, DO-178C Verification](https://rapitasystems.com/files/MC-WP-011%20DO-178C%20Verification_5.pdf) · [Wikipedia: DO-178C](https://www.wikipedia.com/wiki/DO-178)
- Lab içi — Agent Destekli SDLC Güvence Kılavuzu v3.4 (Drive) · [AI-Native Test Mühendisliği v2.1 (Drive, TR)](https://drive.google.com/file/d/1z80HRKoHR1KoS81eKYE9EVor6XnAxOMt/view)

**Sınırlamalar.**

- Kaynakların çoğu hakemli değildir.
- Sayısal bulgular (örn. %80,2, %41,2) arama özetlerinden alındı; makalelerin tam metni okunmadı.
- DO-178C'deki bağımsızlık sayıları kaynaklar arasında farklıdır, bu yüzden sayı verilmedi.
- GitHub'ın Mayıs 2026'daki bypass değişikliğinin içeriği doğrulanamadı.

## 6. Bekleyen insan kararları

Bu liste, Lab Kuralları v2 ve video tracking için bekleyen kararların **tek kaynağıdır**. Agent kaydı (LOG-0002) ve Drive'daki yapılacaklar listesi buraya bağlanır, kopyalamaz. Bir karar verildiğinde yalnızca bu bölüm güncellenir.

| # | Karar | Sahibi | Durum |
| --- | --- | --- | --- |
| K1 | DEC-01..07'yi onayla veya değiştir; `ise-lab-handbook` ve `ise-project-template` içindeki `claude/lab-rules-v2` dallarını birleştir (şablonda ADR-004 için CODEOWNERS onayı) | Lab sorumlusu | Açık. PR'lar açıldı (31 Aralık 2026): [ise-lab-handbook#18](https://github.com/cigdemavci/ise-lab-handbook/pull/18), [ise-project-template#39](https://github.com/cigdemavci/ise-project-template/pull/39) |
| K2 | GitHub'daki gerçek ruleset'te bypass modunu `pull_request` yap (Settings → Rules → Rulesets → Bypass list) | Depo yöneticisi | Açık. 31 Aralık 2026'da okundu: `ise-project-template` ruleset'inde (ID 28847935) bypass modu hâlâ `always`. Agent bu ayarı değiştirmez |
| K3 | Kararları farklı model ailesinden bir araçla bağımsız incelet (D4) | Lab sorumlusu | Açık |
| K4 | Şablonda `bypass_mode` alanını kilitleyen testi yaz (kontrol düzlemi, insan yazar) | Danışman | Açık |
| K5 | Video tracking açık bulguları 1–7: [kalite modeli §5](../../labs/video-tracking-quality-model.md#5-açık-bulgular-ve-insan-kararı-bekleyen-konular). Kritik testler (AC01–AC09) öğrenci tarafından yazılır; AC09 bulgu 1'i (M07) kapatmaz, ek assert gerekir ([§7](../../labs/video-tracking-quality-model.md#7-ai-native-test-mühendisliği-v21-kabul-kriterleriyle-eşleme-lab-kuralları-v2)) | Lab sorumlusu / öğrenci | Açık |
| K6 | Video tracking'i Python 3.12'de doğrula; kod kapsamını ölçüp ayrı raporla | Lab sorumlusu (kabul) | Kanıt hazır (EVIDENCE_READY), 31 Aralık 2026: Python 3.12.3'te 9/9 ve 9/15 mutant; dal kapsamıyla %93 ([kalite modeli §2, §6](../../labs/video-tracking-quality-model.md#6-kapsam-ölçüleri-ayrı-raporlanır)). Kabul insanda |
