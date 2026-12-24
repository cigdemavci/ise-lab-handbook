# Task Board — ise-lab-handbook

**Güncelleme:** 24 Aralık 2026 (Europe/Istanbul) · **Kayıt türü:** elle güncellenen Markdown durum fotoğrafı.

[Proje planı](PROJECT_PLAN.md) · [Product backlog](PRODUCT_BACKLOG.md) · [Kapanış kayıtları](COMPLETED_WORK.md)

**Kaynak revision:** [140890d9ebab](https://github.com/cigdemavci/ise-lab-handbook/tree/140890d9ebab7f40db5ad14fd5e0d9362b1f06a4). GitHub issue/PR durumu iş takibinin güncel kaynağıdır; bu dosya otomatik senkronize edilmez.

## Durum kuralları

| Durum | Geçiş için gereken bilgi |
| --- | --- |
| Backlog | Kapsam veya iş var; yürütme/sorumlu/önkoşul henüz teyit edilmemiş. |
| Ready | Kabul ölçütü, sorumlu ve önkoşullar teyit edilmiş; iş alınabilir. |
| In progress | Kaynak issue’da fiilen başlandığı kaydedilmiş. |
| Blocked | Somut veri, karar, erişim veya bağımlılık engeli kaydedilmiş. |
| Review | Teslim adayı veya karar paketi var; inceleme/kabul bekleniyor. |
| Done | Kaynak kapanış/merge kanıtı var; bilimsel/ürün kabulü ayrıca kendi kanıtına bağlı. |

Atama ve tarih eksikse uydurulmaz. Öncelik, efor, Major/Minor ve kritiklik mevcut backlogdan korunur; TBD olan alanlar iş sahibiyle netleştirilir. Bir issue birden çok aynı kapsamdaki backlog satırını izleyebilir; bu satırlar bağımsız toplam efor gibi toplanmaz. PR ve onu gerçekleştiren issue aynı teslimin iki kaydı olabilir.

## Backlog

| İş / takip | Gereksinim | Sorumlu | Öncelik / kritiklik | Efor (kişi-gün) / etki | Sonraki adım veya kabul kanıtı |
| --- | --- | --- | --- | --- | --- |
| Issue #4 — SCM-BASELINE-001: Git yönetişim temel çizgisi onayı · [#4](https://github.com/cigdemavci/ise-lab-handbook/issues/4) | [SCM-01–SCM-08 / önerilen yönetişim gereksinimleri](https://github.com/cigdemavci/ise-lab-handbook/blob/67ca5c84f29cdf478f5404a53c9bbdcec2e045ee/docs/git-governance-policy.md#L38) | @cigdemavci | P0 / Kritik | 1–2 / Major | 03 — SCM-01–08 politika kapsamı ve revision bazlı karar dosyasını incele; #6 ve PR #5 ortak politika incelemesi bu aralıktadır, teknik ruleset uygulaması #9 kapsamındadır. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |
| [Issue #6 — [SCM Decision] Approve Laboratory Git Governance & SCM Baseline (SCM-01..SCM-08)](https://github.com/cigdemavci/ise-lab-handbook/issues/6) · [#6](https://github.com/cigdemavci/ise-lab-handbook/issues/6) | [SCM-01–SCM-08 / önerilen yönetişim gereksinimleri](https://github.com/cigdemavci/ise-lab-handbook/blob/67ca5c84f29cdf478f5404a53c9bbdcec2e045ee/docs/git-governance-policy.md#L38) | @cigdemavci | P0 / Kritik | 0.25–0.5 / Minor | 06 — #7/#9 teknik kanıtından sonra merkezi SCM kararını #4 ile uzlaştır; aynı politika/onay incelemesi #4 içinde sayılır, ayrı teslim veya mükerrer onay eforu oluşturmaz. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |
| Issue #7 — Aksiyon 1.1–1.2: Ajan için ayrı GitHub hesabı açmak · [#7](https://github.com/cigdemavci/ise-lab-handbook/issues/7) | [SCM-01–SCM-08 / önerilen yönetişim gereksinimleri](https://github.com/cigdemavci/ise-lab-handbook/blob/67ca5c84f29cdf478f5404a53c9bbdcec2e045ee/docs/git-governance-policy.md#L70) | @cigdemavci | P0 / Yüksek | 0.5–1 / Major | 04 — Ayrı ajan kimliği, dar depo yetkisi ve örnek PR yazarı doğrulaması güvenilir onay akışını açar; sağlayıcı engeli/davet bekleme süresi efora dahil değildir. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |
| [Issue #8 — [Action] Lab Status Wiki (2026-12-13) dağıtımı, Faculty Pro Ruleset doğrulaması ve Drive/rclone hijyeni](https://github.com/cigdemavci/ise-lab-handbook/issues/8) · [#8](https://github.com/cigdemavci/ise-lab-handbook/issues/8) | [BREQ-I008 (taslak)](PRODUCT_BACKLOG.md#breq-i008) | @cigdemavci | P1 / Orta | 1–2 / Minor | 12 — Wiki dağıtım kararı ve Drive/rclone hijyeninin kalan kapsam/kanıt koordinasyonu; #4/#6 politika incelemesi ve #9 ruleset teknik doğrulaması yeniden sayılmaz. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |
| Issue #9 — RM-A02 — Main ruleset ve ikinci insan inceleyici · [#9](https://github.com/cigdemavci/ise-lab-handbook/issues/9) | [SCM-01–SCM-08 / önerilen yönetişim gereksinimleri](https://github.com/cigdemavci/ise-lab-handbook/blob/67ca5c84f29cdf478f5404a53c9bbdcec2e045ee/docs/git-governance-policy.md#L70) | @cigdemavci | P0 / Kritik | 1–2 / Major | 05 — #7 kimliği sonrası gerçek hesapta main korumaları, ikinci insan inceleyici ve negatif push/self-approval kanıtını doğrula; politika kararı #4/#6 ile ayrı tutulur. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |
| Issue #10 — Aksiyon 2.5 kararı: asistan rehberindeki cevap anahtarları herkese açık depoda kalsın mı? · [#10](https://github.com/cigdemavci/ise-lab-handbook/issues/10) | [BREQ-I010 (taslak)](PRODUCT_BACKLOG.md#breq-i010) | @cigdemavci | P0 / Yüksek | 0.25–0.75 / Minor | 08 — PR #1 yayımlanmadan cevap anahtarlarının erişim/yayın yeri kararı ve buna bağlı sınırlı düzeltme hazırlanır; kullanıcı kararı verildiği varsayılmaz. Karar bu issue'da yazılı ve PR 1 karara uygun hale gelmiş. |
| Issue #11 — Aksiyon 4.8 / RM-A14: Öğrenciler için Git yönetişimi lab'ı · [#11](https://github.com/cigdemavci/ise-lab-handbook/issues/11) | [BREQ-I011 (taslak)](PRODUCT_BACKLOG.md#breq-i011) | Atanmamış | P2 / Orta | 2–4 / Major | 13 — PR #5 sonrası öğrenci alıştırması, yanlış PR örnekleri ve rubrik hazırlanıp temiz depoda bir uçtan uca prova yapılır. Lab belgesi main'de; alıştırma temiz bir depoda baştan sona bir kez çalıştırıldı. |
| Issue #12 — Proje planı: ise-lab-handbook (Aralık 2026 → ) · [#12](https://github.com/cigdemavci/ise-lab-handbook/issues/12) | [BREQ-I012 (taslak)](PRODUCT_BACKLOG.md#breq-i012) | @cigdemavci | P1 / Orta | 0.5–1.5 / Minor | 01 — Yalnız aşama/bağımlılık ve açık PR kapanış planı koordinasyonu; listedeki alt işlerin eforunu içeren bir üst toplam değildir. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |

## Ready

Bu durumu destekleyen güncel kayıt bulunmuyor.

## In progress

Bu durumu destekleyen güncel kayıt bulunmuyor.

## Blocked

Bu durumu destekleyen güncel kayıt bulunmuyor.

## Review

| İş / takip | Gereksinim | Sorumlu | Öncelik / kritiklik | Efor (kişi-gün) / etki | Sonraki adım veya kabul kanıtı |
| --- | --- | --- | --- | --- | --- |
| PR #1 — TA guide with answer keys, pilot kit, Lab 4 stochastic warm-up · [#1](https://github.com/cigdemavci/ise-lab-handbook/pull/1) | [BREQ-P001 (taslak)](PRODUCT_BACKLOG.md#breq-p001) | Atanmamış | P1 / Yüksek | 1–2.5 / Major | 09 — #10 yayın kararından sonra TA rehberi, pilot kiti ve stokastik alıştırmanın kalan pedagojik/teknik incelemesi; #10 erişim kararı/redaksiyonu bu aralıkta yeniden sayılmaz. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |
| PR #2 — Faz 0: W kaynakça düzeltmeleri ve Lab-01 okuma bölümü · [#2](https://github.com/cigdemavci/ise-lab-handbook/pull/2) | [BREQ-P002 (taslak)](PRODUCT_BACKLOG.md#breq-p002) | Atanmamış | P1 / Orta | 0.5–1 / Minor | 10 — Kaynak proje planındaki PR #1 → #2 sırasıyla kaynakça doğruluğu, Lab-01 okuma bağı ve bağlantı düzeltmelerini incele. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |
| PR #3 — Faz 1: W şablonu ve W11–W18 yeniden yazımı · [#3](https://github.com/cigdemavci/ise-lab-handbook/pull/3) | [BREQ-P003 (taslak)](PRODUCT_BACKLOG.md#breq-p003) | Atanmamış | P1 / Orta | 1.5–3 / Major | 11 — PR #2 sonrasında W şablonu ve W11–W18 taslağını öğrenme/kabul amaçları ve haftalar arası tutarlılık bakımından incele; sekiz bölüm baştan yazılmaz. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |
| PR #5 — Git yönetişim politikası (SCM temel çizgisi, TR/EN) · [#5](https://github.com/cigdemavci/ise-lab-handbook/pull/5) | [SCM-01–SCM-08 / önerilen yönetişim gereksinimleri](https://github.com/cigdemavci/ise-lab-handbook/blob/67ca5c84f29cdf478f5404a53c9bbdcec2e045ee/docs/git-governance-policy.md#L38) | @cigdemavci | P0 / Kritik | 0.5–1 / Major | 07 — #4/#6 karar ve #9 teknik kanıtıyla TR/EN politika metninin kalan incelemesi tamamlanır; ortak efor #4 kapsamındadır. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |
| PR #13 — docs: project-specific process tailoring · [#13](https://github.com/cigdemavci/ise-lab-handbook/pull/13) | [BREQ-P013 (taslak)](PRODUCT_BACKLOG.md#breq-p013) | Atanmamış | P1 / Orta | 0.5–1 / Minor | 02 — El kitabı ve eğitim materyali kapsamına uygun süreç seçimleri, koşullu kapılar ve kanıt eksikleri belge üzerinde karşılaştırılır. Kaynak işin kapsamı ve kabul/inceleme kanıtı tamamlanıp ilgili revision üzerinde kaydedilmeli. |

## Done

| İş / takip | Gereksinim | Sorumlu | Öncelik / kritiklik | Efor (kişi-gün) / etki | Sonraki adım veya kabul kanıtı |
| --- | --- | --- | --- | --- | --- |
| docs: product backlog ve gereksinim bağlantılı kapanış kayıtları · [#14](https://github.com/cigdemavci/ise-lab-handbook/pull/14) | [PR kapsamı](https://github.com/cigdemavci/ise-lab-handbook/pull/14) | Kaynak kayıtta | — / — | Gerçekleşmiş efor kaydı yok / — | GitHub merge kaydı: 2026-12-24T02:34:02Z; [merge commit](https://github.com/cigdemavci/ise-lab-handbook/commit/140890d9ebab7f40db5ad14fd5e0d9362b1f06a4). Belge birleşmesi ürün/insan kabulü iddiası değildir. |

## Bakım

Issue durumu, sorumlu, önkoşul veya kabul kanıtı değiştiğinde aynı çalışma revisionında bu pano ve proje planı güncellenir. Yeni iş önce mevcut issue’larla karşılaştırılır; gereksinim ve kabul ölçütü eklenmeden tamamlandı denmez. Her gözden geçirmede engeller ve açık kararlar önce ele alınır.
