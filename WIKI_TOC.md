# Dr. Çiğdem Avcı Research Lab — Dokümantasyon Wiki & İçindekiler (Master Table of Contents)

**[Tüm wiki sayfalarını ağaç dizininde aç](WIKI_TREE.md)** · Açılır klasörler, iki dilde 40 AI-native konu ve 54 örüntü sayfası.


> **TOBB Ekonomi ve Teknoloji Üniversitesi** · Bilgisayar Mühendisliği Bölümü  
> **Kapsam:** `github.com/cigdemavci` altındaki **7 açık depoda yer alan Markdown (`.md`) belgeleri** tek dizinde.
> **Hızlı Gezinme:** [Role Göre Okuma Yolu](#role-göre-okuma-yolu) · [1. Başlangıç & Mimari](#1-başlangıç-mimari-ve-profil-belgeleri) · [2. 5 Haftalık Lablar](#2-5-haftalık-uygulamalı-lab-paketi) · [3. Rubrikler](#3-değerlendirme-ve-yetkinlik-rubrikleri) · [4. Şablon, Kurallar & Politikalar](#4-proje-şablonu--agent-kuralları-politikalar-adr-ve-şablonlar) · [5. Araştırma & Deneyler](#5-araştırma-ve-ampirik-deney-belgeleri) · [6. Canlı Demonstratörler](#6-canlı-web-demonstratör-dokümantasyonları) · [7. Agentic Pattern Library](#7-agentic-pattern-library--örüntü-kataloğu-ve-güvence)

---

[English table of contents](WIKI_TOC.en.md)

> **Eğitim kapsamı:** Lab materyalleri eğitim ve araştırma amaçlı örneklerdir; endüstriyel standarda uygunluk veya üretime hazır olma beyanı değildir. [Eğitimden Endüstriye — Standartlar ve Açık Rehberler](docs/industry-guidance.md) · [English](docs/industry-guidance.en.md).

## Dokümantasyon Haritası

```mermaid
flowchart LR
    WIKI["WIKI_TOC.md - Ana Dizin"]
    WIKI --> START["1. Baslangic & UML Mimari"]
    WIKI --> LABS["2. 5 Haftalik Lab Paketi"]
    WIKI --> RUB["3. Bolum 8 Rubrikleri"]
    WIKI --> TPL["4. Sablon, Kurallar, ADR & Politikalar"]
    WIKI --> EXP["5. Ek H Ampirik Deney Protokolu"]
    WIKI --> DEMO["6. Canli Web Demonstratorleri"]
    WIKI --> APL["7. Agentic Pattern Library & HOTL"]
```

---

## Role Göre Okuma Yolu

| Kimsin? | Önerilen Sıra (İlk 3 Belge) |
| :--- | :--- |
| **Laboratuvara yeni katılan öğrenci** | 1. [Tek Sayfalık Hızlı Başlangıç](docs/student-quickstart.md) → 2. [Tam Başlangıç Rehberi](README.md) → 3. [UML Mimari & İş Akışları](docs/visual-architecture-uml.md) |
| **Ders / Lab ödevi yapan öğrenci** | 1. [5 Haftalık Lab Dizini](labs/README.md) → 2. İlgili haftanın labı (`labs/lab-01..05`) → 3. [Bölüm 8 Yetkinlik Rubriği](rubric/competency-rubric-tr.md) |
| **PR açan / proje geliştiren öğrenci** | 1. [`AGENTS.md`](https://github.com/cigdemavci/ise-project-template/blob/main/AGENTS.md) → 2. [PR Şablonu](https://github.com/cigdemavci/ise-project-template/blob/main/.github/PULL_REQUEST_TEMPLATE.md) → 3. [Spec / ADR / GSN Şablonları](#4-proje-şablonu--agent-kuralları-politikalar-adr-ve-şablonlar) |
| **Agent iş akışı kuran / proje sorumlusu** | 1. [Human-on-the-Loop Tutorial](docs/human-on-the-loop-tutorial.md) → 2. [HOTL İş Akışı Tanımı](https://github.com/cigdemavci/agentic-pattern-library/blob/main/docs/process/human-on-the-loop.md) → 3. [Otonomi Politikası `autonomy.json`](https://github.com/cigdemavci/agentic-pattern-library/blob/main/policy/autonomy.json) |
| **Uluslararası işbirlikçi / hakem (EN)** | 1. [English Profile](https://github.com/cigdemavci/cigdemavci/blob/main/README.en.md) → 2. [English Handbook](README.en.md) → 3. [English Competency Rubric](rubric/competency-rubric-en.md) |

---

## 1. Başlangıç, Mimari ve Profil Belgeleri

| Belge | Repo | Dil | Açıklama |
| :--- | :--- | :---: | :--- |
| [**Academic Contributions and Educational Transformation**](docs/academic-contributions-educational-transformation.md) | `ise-lab-handbook` | EN | Akademik katkı alanları, somut çıktılar, eğitim dönüşümü ve doğrulama durumları |
| [**Eğitimden Endüstriye — Industry Guidance**](docs/industry-guidance.md) · [English](docs/industry-guidance.en.md) | `ise-lab-handbook` | TR / EN | Eğitim kapsamı ve sınırlamalar; endüstri standartları, açık rehberler, tutorial eşlemesi ve üretime geçiş gereksinimleri |
| [**`WIKI_TOC.md`**](WIKI_TOC.md) | `ise-lab-handbook` | TR | Bu ana Wiki içindekiler dizini |
| [**`README.md`**](README.md) | `ise-lab-handbook` | TR | Öğrenci başlangıç rehberi, 20 dk kurulum, 5 AI aracı, günlük PR kuralları ve danışman paylaşım şablonu |
| [**`README.en.md`**](README.en.md) | `ise-lab-handbook` | EN | Student onboarding & usage handbook (full English mirror) |
| [**`docs/student-quickstart.md`**](docs/student-quickstart.md) | `ise-lab-handbook` | TR | Tek sayfalık öğrenci hızlı başlangıç kartı (5 dk kurulum, karar ağacı, günlük 6 komut, 60 sn kontrol listesi) |
| [**`docs/visual-architecture-uml.md`**](docs/visual-architecture-uml.md) | `ise-lab-handbook` | TR | 5 UML diyagramı (Component, Activity, Sequence, State, Class) ve kritik bağımlılık matrisi |
| [Video tracker ve ajan destekli geliştirme sisteminin yazılım mimarileri](docs/video-tracker-system-architectures.md) | `ise-lab-handbook` | TR / [EN](docs/video-tracker-system-architectures.en.md) | Tracker ve ajantik geliştirme sistemi için UML bileşen diyagramları ve örüntü eşlemeleri |
| [**`README.md`**](https://github.com/cigdemavci/cigdemavci/blob/main/README.md) | `cigdemavci` | TR | GitHub profil vitrin sayfası ve lab ana girişi |
| [**`README.en.md`**](https://github.com/cigdemavci/cigdemavci/blob/main/README.en.md) | `cigdemavci` | EN | GitHub profile landing page (English version) |

---

## 2. 5 Haftalık Uygulamalı Lab Paketi

| Hafta / Belge | Repo | Kılavuz Bölümü | Açıklama |
| :--- | :--- | :---: | :--- |
| [**`labs/README.md`**](labs/README.md) | `ise-lab-handbook` | B1–B5 | 5 haftalık lab programı dizini ve eğitmen/asistan notları |
| [**`labs/lab-01-prompt-injection.md`**](labs/lab-01-prompt-injection.md) | `ise-lab-handbook` | Bölüm 1 (s. 4–5) | Dolaylı prompt injection, `.env` izolasyonu ve anti-slopsquatting uygulaması |
| [**`labs/lab-02-test-manipulation.md`**](labs/lab-02-test-manipulation.md) | `ise-lab-handbook` | Bölüm 2 (s. 5–7) | Test manipülasyonu (`sed -i`, `git mv`, `assert` silme) ve bağlayıcı CI kilidi |
| [**`labs/lab-03-comprehension-debt.md`**](labs/lab-03-comprehension-debt.md) | `ise-lab-handbook` | Bölüm 3 (s. 7–8) | Anlama borcu, Spec sözleşmesi ve kör akran açıklaması testi |
| [**`labs/lab-04-pass-k-eval.md`**](labs/lab-04-pass-k-eval.md) | `ise-lab-handbook` | Bölüm 4 (s. 8–9) | 10 görev × 5 tekrar `pass@1` vs `pass^5` eval harness ve ADR trade-off |
| [**`labs/lab-05-agentless-debug-and-governance.md`**](labs/lab-05-agentless-debug-and-governance.md) | `ise-lab-handbook` | Bölüm 5–6 (s. 9–11) | 60 dk agent'sız debug tatbikatı, maskeleme/lisans/EU AI Act denetimi ve dönem metrikleri |
| [**End-to-End Multi-Agent SDLC Case Study**](docs/multi-agent-sdlc-case-study.md) · [English](docs/multi-agent-sdlc-case-study.en.md) | `ise-lab-handbook` | Ek tutorial | Video tracking, kabiliyet matrisi, rol dağılımı, SDLC workflow ve CI |
| [**Capability-Based Agent Design & Skill Matrix Tutorial**](docs/capability-based-agent-design-tutorial.md) · [English](docs/capability-based-agent-design-tutorial.en.md) | `ise-lab-handbook` | Ek tutorial | Kabiliyet analizi, skill/yetki matrisi, rol sözleşmeleri ve periyodik güvence |
| [**Portable Agent Skills & Cross-Model Assurance Tutorial**](docs/portable-agent-skills-tutorial.md) · [English](docs/portable-agent-skills-tutorial.en.md) | `ise-lab-handbook` | Ek tutorial | Git tabanlı ortak skill, üç platforma uyarlama, bağımsız review ve CI kanıtı |
| [**Human-on-the-Loop Workflow Tutorial**](docs/human-on-the-loop-tutorial.md) · [English](docs/human-on-the-loop-tutorial.en.md) | `ise-lab-handbook` | Ek tutorial | Ajanın otonom birleştirdiği, insanın sınır koyup izlediği iş akışı: A/B/C değişiklik sınıfları, veto penceresi, örneklem denetimi, tetikleyiciler ve alıştırma |
| [**`labs/video-tracking-workshop.md`**](labs/video-tracking-workshop.md) · [English](labs/video-tracking-workshop.en.md) | `ise-lab-handbook` | Ek atölye | Video takibi, mimari değişiklik, test ve PR kanıtı |
| [**`labs/video-tracking-quality-model.md`**](labs/video-tracking-quality-model.md) · [English](labs/video-tracking-quality-model.en.md) | `ise-lab-handbook` | Ek atölye | ISO/IEC 25010 tabanlı kalite modeli, gereksinim → test → kanıt gerekçeleri ve el ile mutasyon analizi |
| [**Lab Kuralları v2 — Karar Kaydı**](docs/decisions/lab-rules-v2.md) · [English](docs/decisions/lab-rules-v2.en.md) · [`AGENTS.md`](AGENTS.md) · [CHANGELOG](CHANGELOG.md) | `ise-lab-handbook` | Karar kaydı | Kritikliğe göre test yazarlığı, risk ↔ HOTL eşlemesi, D4 tanımı, kilitli test bypass yolu, kural seti hiyerarşisi; endüstri taraması ve gerekçeler |
| [**Trouble Chick Assurance Cards (EN) — Canlı demo**](https://cigdemavci.github.io/trouble-chick-assurance-cards/) · [Repo](https://github.com/cigdemavci/trouble-chick-assurance-cards) | `trouble-chick-assurance-cards` | Ek kart seti | Belalı Civciv ile 15 resimli İngilizce çalışma kartı; her kart ilgili wiki sayfalarına bağlı |

| [**AI-Native Test Engineering — Reference Guide v2.1 (PDF, EN)**](https://drive.google.com/file/d/1t8LEGllnkeiZJuvrgZ4U5RoLkG-GSLWr/view) · [Türkçe PDF v2.1](https://drive.google.com/file/d/1z80HRKoHR1KoS81eKYE9EVor6XnAxOMt/view) | `ise-lab-handbook` (case study) / Google Drive (PDF) | Ek kılavuz | AI-native test yaşam döngüsü, bağımsız test oracle'ları, agentic testing, kalite kapıları ve [Video Object Tracking uygulaması](https://github.com/cigdemavci/ise-lab-handbook/tree/267afd19fe9a5b7e64802f3f68584d920b928491/labs/video-tracking); araştırma taslağı; [v2.1 inceleme ve düzeltme durumu](#ai-native-test-engineering--inceleme-durumu). |


### AI-Native Test Engineering — İnceleme Durumu

**2026-12-08 — v2.1 yayımlandı (Research Draft).** [İngilizce PDF v2.1](https://drive.google.com/file/d/1t8LEGllnkeiZJuvrgZ4U5RoLkG-GSLWr/view) · [Türkçe PDF v2.1](https://drive.google.com/file/d/1z80HRKoHR1KoS81eKYE9EVor6XnAxOMt/view) · [Arşiv v2.0](https://drive.google.com/file/d/14g4U__8PR5kE4HX9mAblOFahO_jCgJAv/view) · [Sabitlenmiş kaynak](https://github.com/cigdemavci/ise-lab-handbook/tree/267afd19fe9a5b7e64802f3f68584d920b928491/labs/video-tracking).

| Review | Uygulanan doküman değişikliği | Kanıt / açık durum |
| :--- | :--- | :--- |
| REV-01 | AC01 ve AC06 test kodları eklendi; mutant eşlemesi düzeltildi. | Test ve mutant çalıştırmaları bekliyor. |
| REV-02/03 | AC05 sırasız karşılaştırma; AC03 tipten bağımsız boşluk kontrolü. | Kod sözdizimi kontrolü yapıldı; runtime bekliyor. |
| REV-04/13 | AC10 olay sayısı sözleşmesi ve AC09 kare/ID kriterleri açıklaştırıldı. | Önerilen AC'ler; maintainer onayı bekliyor. |
| REV-05/06 | Sürüm ve altbilgiler v2.1; sohbet kalıntıları çıkarıldı. | PDF revize edildi. |
| REV-07 | ISTQB v2.0 resmi açıklamasına göre CT-AI kapsamı netleştirildi; v1.0 ayrımı belirtildi. | [Resmi açıklama](https://istqb.org/help/ct-ai-v2/). |
| REV-08/09 | Seçilmiş yayınların künye ve DOI'leri, Meta ve ASE oracle bulguları kontrol edildi. | ChatUniTest, Sakura ve bazı 2026 yayınlarının tam künye doğrulaması açık. |
| REV-10/11/12/14 | Python 3.12, Windows ortamı, erişim, Python mutation araçları, ATP-04 ve 8 saatlik lab eşlemesi eklendi. | Doküman düzeyinde uygulandı. |

**Kanıt sınırı:** Yeni test dosyası sözdizimi kontrolünden geçirildi; repository üzerinde test veya mutasyon çalıştırılmadı. Kaynak kodu değiştirilmedi. Deneysel sonuç ve tam akademik doğrulama iddiası yoktur.


---

## 3. Değerlendirme ve Yetkinlik Rubrikleri

| Belge | Repo | Dil | Açıklama |
| :--- | :--- | :---: | :--- |
| [**`rubric/competency-rubric-tr.md`**](rubric/competency-rubric-tr.md) | `ise-lab-handbook` | TR | 6 boyutlu (100 puanlık) davranışsal yetkinlik rubriği + 5 dk agent'sız sözlü savunma formu |
| [**`rubric/competency-rubric-en.md`**](rubric/competency-rubric-en.md) | `ise-lab-handbook` | EN | 6-dimension behavioral competency rubric + 5-min agent-free oral defense form |
| [**`docs/templates/evaluation-rubric.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/docs/templates/evaluation-rubric.md) | `ise-project-template` | TR | Proje reposu içi kompakt değerlendirme rubriği şablonu |

---

## 4. Proje Şablonu — Agent Kuralları, Politikalar, ADR ve Şablonlar

| Belge | Repo | Koruma | Açıklama |
| :--- | :--- | :---: | :--- |
| [**`README.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/README.md) | `ise-project-template` | — | Şablon deposu ana dokümantasyonu, zorunlu ilk 2 adım, Ruleset bypass ve komut referansı |
| [**`AGENTS.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/AGENTS.md) | `ise-project-template` | CODEOWNERS · HIGH | Tüm AI agent araçları için tek kaynak kurallar, yasak kalıplar ve durdurma kriterleri |
| [**`CLAUDE.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/CLAUDE.md) | `ise-project-template` | CODEOWNERS · HIGH | Claude Code adaptörü (`@AGENTS.md`, Ek C) |
| [**`GEMINI.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/GEMINI.md) | `ise-project-template` | CODEOWNERS · HIGH | Google Antigravity adaptörü (`@AGENTS.md`, Ek E) |
| [**`docs/adoption-guide.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/docs/adoption-guide.md) | `ise-project-template` | — | Proje benimseme kılavuzu: `bootstrap.sh`, Reusable Workflow kontrol düzlemi, Org Ruleset ve günlük akış |
| [**`docs/architecture/agent-sdlc-framework.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/docs/architecture/agent-sdlc-framework.md) | `ise-project-template` | — | 7 katmanlı mimari, servis haritası, olay kataloğu, dağıtık sistem görünümü ve literatür konumlandırması |
| [**`docs/setup-smoke-test.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/docs/setup-smoke-test.md) | `ise-project-template` | — | Yerel hook + bağlayıcı CI kilidini doğrulayan 5 adımlı kurulum testi |
| [**`docs/adr/ADR-001-mutation-threshold.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/docs/adr/ADR-001-mutation-threshold.md) | `ise-project-template` | CODEOWNERS · HIGH | Diff tabanlı AST mutation eşiği (`0.80`) ve gerekçe kararı (`Sn2`) |
| [**`docs/policy/ecss-tailoring.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/docs/policy/ecss-tailoring.md) | `ise-project-template` | CODEOWNERS · HIGH | ECSS Kat. A–D bileşen kritiklik uyarlama tablosu, çekirdek/uyarlama sınırı ve telekomut kuralları |
| [**`docs/policy/excluded-mutants.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/docs/policy/excluded-mutants.md) | `ise-project-template` | CODEOWNERS · HIGH | İnsan onaylı eşdeğer mutant dışlama kaydı (`D2`) |
| [**`.github/PULL_REQUEST_TEMPLATE.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/.github/PULL_REQUEST_TEMPLATE.md) | `ise-project-template` | CODEOWNERS · HIGH | Risk sınıfı, köken etiketi, anlama borcu ve Yüksek Risk GSN/Defeater (`D1–D5`) PR şablonu |
| [**`docs/templates/spec-template.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/docs/templates/spec-template.md) | `ise-project-template` | — | Kodlama öncesi kabul kriterleri, sınır koşulları ve veri şeması sözleşme şablonu |
| [**`docs/templates/adr-template.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/docs/templates/adr-template.md) | `ise-project-template` | — | Açıklanabilir Mimari Karar Kaydı (ADR) ve maliyet/gecikme/doğruluk trade-off şablonu |
| [**`docs/templates/gsn-assurance-template.md`**](https://github.com/cigdemavci/ise-project-template/blob/main/docs/templates/gsn-assurance-template.md) | `ise-project-template` | — | Yüksek riskli değişiklikler için GSN v3, Defeater (`D1–D5`) ve Operasyonel Güvence şablonu |

---

## 6. Canlı Web Demonstratör Dokümantasyonları

| Belge | Repo | Canlı Web Sayfası | Açıklama |
| :--- | :--- | :--- | :--- |
| [**`README.md`**](https://github.com/cigdemavci/agent-sdlc-assurance-demonstrator/blob/main/README.md) | `agent-sdlc-assurance-demonstrator` | [Canlı Demo](https://cigdemavci.github.io/agent-sdlc-assurance-demonstrator/) | Agent Destekli SDLC Güvence Demonstrator'ı kullanım özeti (v2.9 / Ek C–H, sıfır CDN) |

---

## 7. Agentic Pattern Library — Örüntü Kataloğu ve Güvence

| Belge | Repo | Kapsam | Açıklama |
| :--- | :--- | :---: | :--- |
| [**`README.md`**](https://github.com/cigdemavci/agentic-pattern-library/blob/main/README.md) | `agentic-pattern-library` | — | Katalog v1.2'nin (54 örüntü: 29 DP, 16 AP, 9 SP) makinece okunur, doğrulanabilir kütüphane hali; klasör yapısı ve katkı kuralları |
| [**`CATALOGUE.md`**](https://github.com/cigdemavci/agentic-pattern-library/blob/main/CATALOGUE.md) | `agentic-pattern-library` | Üretilir | Tüm örüntülerin dizini ve güvence seviyesi dağılımı |
| [**`docs/assurance-model.md`**](https://github.com/cigdemavci/agentic-pattern-library/blob/main/docs/assurance-model.md) | `agentic-pattern-library` | L0–L4 | Kanıta bağlı güvence seviyeleri, yükümlülük ve karar (verdict) kayıtları |
| [**`docs/process/human-on-the-loop.md`**](https://github.com/cigdemavci/agentic-pattern-library/blob/main/docs/process/human-on-the-loop.md) | `agentic-pattern-library` | Süreç | Human-on-the-loop iş akışı: roller, A/B/C sınıfları, yaşam döngüsü, izleme, tetikleyiciler (T1–T6) |
| [**`policy/autonomy.json`**](https://github.com/cigdemavci/agentic-pattern-library/blob/main/policy/autonomy.json) | `agentic-pattern-library` | Politika · C | Otonomi politikasının makinece okunur hali (sınıflar, yollar, bütçe, tetikleyiciler) |
| [**`docs/roadmap.md`**](https://github.com/cigdemavci/agentic-pattern-library/blob/main/docs/roadmap.md) | `agentic-pattern-library` | Yol haritası | Çalıştırılabilir örüntüler: harness, referans uygulamalar, kompozisyonlar ve L4 kararları |
| [**`docs/adr/ADR-0001-library-structure.md`**](https://github.com/cigdemavci/agentic-pattern-library/blob/main/docs/adr/ADR-0001-library-structure.md) | `agentic-pattern-library` | ADR | JSON tek kaynak + üretilmiş Markdown ve kanıta bağlı seviye kararı |
| [**Human-on-the-Loop Tutorial**](docs/human-on-the-loop-tutorial.md) · [English](docs/human-on-the-loop-tutorial.en.md) | `ise-lab-handbook` | Tutorial | Bu iş akışının adım adım anlatımı ve sınıflandırma alıştırması |

---

*Son güncelleme: 2026-12-08 · Yeni bir `.md` belgesi eklendiğinde bu `WIKI_TOC.md` dizinine ilgili kategori altından eklenmesi önerilir.*


# AI-native mühendislik bilgi tabanı


## Mühendislik temelleri ve altyapı

- [W01 — AI-native geliştirme paradigmaları](docs/ai-native/w01-paradigms.md)
- [W02 — Harness mühendisliği](docs/ai-native/w02-harness.md)
- [W03 — Bağlam mühendisliği](docs/ai-native/w03-context.md)
- [W04 — Spesifikasyon odaklı geliştirme](docs/ai-native/w04-specification.md)
- [W05 — Ajanların okuyabileceği depolar](docs/ai-native/w05-repository.md)
- [W06 — Uzun süre çalışan ajanlar](docs/ai-native/w06-long-running.md)
- [W07 — Çalıştırılabilir mimari kısıtlar](docs/ai-native/w07-architecture-constraints.md)
- [W08 — Sürekli dokümantasyon](docs/ai-native/w08-documentation.md)
- [W09 — AI-native platform mühendisliği](docs/ai-native/w09-platform.md)
- [W10 — Eski sistemlerin modernizasyonu](docs/ai-native/w10-legacy.md)

## Test ve güvence

- [W11 — Değerlendirme odaklı geliştirme](docs/ai-native/w11-eval-driven.md)
- [W12 — Benchmark mühendisliği](docs/ai-native/w12-benchmark.md)
- [W13 — Bağımsız oracle mühendisliği](docs/ai-native/w13-oracle.md)
- [W14 — Stokastik regresyon](docs/ai-native/w14-stochastic.md)
- [W15 — Doğrulayıcının doğrulanması](docs/ai-native/w15-verifier.md)
- [W16 — Riske uyarlanabilir kalite kapıları](docs/ai-native/w16-quality-gates.md)
- [W17 — AI-native yazılım metrikleri](docs/ai-native/w17-metrics.md)
- [W18 — Depo düzeyinde değerlendirme](docs/ai-native/w18-repo-eval.md)

## Güvenlik ve operasyon

- [W19 — Güvenli yürütme ortamları](docs/ai-native/w19-sandbox.md)
- [W20 — Araç ve skill tedarik zinciri güvenliği](docs/ai-native/w20-supply-chain.md)
- [W21 — Ajan kimliği ve kabiliyetleri](docs/ai-native/w21-identity.md)
- [W22 — Bağlam bütünlüğü ve bellek yönetişimi](docs/ai-native/w22-memory.md)
- [W23 — Yerel AI ve veri egemenliği](docs/ai-native/w23-local-ai.md)
- [W24 — Ajan gözlemlenebilirliği ve olay yönetimi](docs/ai-native/w24-observability.md)
- [W25 — Ajan kaynak mühendisliği](docs/ai-native/w25-finops.md)
- [W26 — Otonomi ve kurtarma](docs/ai-native/w26-recovery.md)

## İnsan becerileri ve organizasyon

- [W27 — Mühendislik rolleri](docs/ai-native/w27-roles.md)
- [W28 — İnsan-ajan görev paylaşımı](docs/ai-native/w28-task-allocation.md)
- [W29 — Bilişsel borç ve beceri gelişimi](docs/ai-native/w29-cognitive-debt.md)
- [W30 — AI destekli öğrenme](docs/ai-native/w30-learning.md)
- [W31 — AI-native kod inceleme](docs/ai-native/w31-review.md)
- [W32 — Sahaya yakın mühendislik](docs/ai-native/w32-forward-deployed.md)
- [W33 — Kurumsal AI hazırlığı](docs/ai-native/w33-readiness.md)

## Endüstriden esinlenen uygulamalar

- [W34 — İnce orkestratör](docs/ai-native/w34-thin-orchestrator.md)
- [W35 — Örtük bilgi mühendisliği](docs/ai-native/w35-tribal-knowledge.md)
- [W36 — Kurumsal bilgi sistemleri](docs/ai-native/w36-second-brain.md)
- [W37 — Ajan öncelikli ürün geliştirme](docs/ai-native/w37-agent-first.md)
- [W38 — Doğrulama darboğazı](docs/ai-native/w38-validation-bottleneck.md)
- [W39 — Standartlaştırılmış ajan telemetrisi](docs/ai-native/w39-telemetry.md)
- [W40 — Sürekli ajan iyileştirme](docs/ai-native/w40-improvement.md)


## Görsel örüntü kataloğu

[54-pattern catalogue / Örüntü kataloğu (incremental publication)](docs/patterns/README.md)
