# Tutorial — Platform Bağımsız Agent Skills ve Cross-Model Assurance

[English version](portable-agent-skills-tutorial.en.md) · [Ana dizin](../WIKI_TOC.md)

**Amaç:** Antigravity, Claude Code ve Codex üzerinde aynı görev tanımını kullanarak bağımsız inceleme, kaynak yönetimi ve CI kanıtı üretmeyi öğrenmek. Bu isteğe bağlı bir eğitim atölyesidir; mevcut zorunlu CI kapılarını veya AGENTS.md kurallarını değiştirmez.

## 1. Kavramlar

| Kavram | İşlev |
|---|---|
| Skill | Tekrar kullanılabilir uzmanlık ve görev prosedürü (SKILL.md) |
| Agent | Model, araçlar, izinler ve yürütme bağlamı |
| Workflow | Görevlerin sırası ve karar kapıları |
| Harness | Yürütme ortamı, kaynak kısıtları ve gözlemleme |
| CI | Bağımsız, çalıştırılabilir kalite kontrolleri |

Gem, skill ve subagent birebir eşdeğer değildir. Ortak skill tanımlarını Git'te versiyonla; platforma özgü ayarları ayrı tut.

```mermaid
flowchart TD
  S[Git: canonical skills] --> A[Antigravity]
  S --> B[Claude Code]
  S --> C[Codex]
  A --> R[Independent reports]
  B --> R
  C --> R
  T[Deterministic CI evidence] --> G[Evidence review]
  R --> G
  G --> H[Human decision]
```

## 2. Örnek skill oluşturma

Deneme projesinde yeni bir branch aç. Mevcut talimatları, kilitli testleri ve CI yapılandırmasını değiştirme.

```bash
git switch -c tutorial/portable-agent-skills
mkdir -p skills/verification-engineer
```

`skills/verification-engineer/SKILL.md` dosyasına aşağıdaki örneği yaz:

```markdown
---
name: verification-engineer
description: Verify artifacts against requirements and executable evidence.
---

# Procedure
- Map requirements to tests and report missing checks.
- Review an immutable artifact; do not edit it.
- Cite file paths, line numbers and actual CI evidence.
- Distinguish observations from assumptions.

# Report
PASS / FAIL / INCONCLUSIVE
Include findings, evidence, uncertainty, and resource usage.
```

Bu talimatlar yetkilendirme mekanizması değildir; inceleme oturumunda yazma iznini sandbox üzerinden sınırla.

## 3. Platformlara uyarlama

| Platform | Proje içi skill konumu (kurulu sürümde doğrula) | Proje talimatları |
|---|---|---|
| Antigravity | .agents/skills/ (desteklenen sürümlerde) | GEMINI.md / proje kuralları |
| Claude Code | .claude/skills/ | CLAUDE.md |
| Codex | .agents/skills/ | AGENTS.md |

Her platformda yalnızca yeni skill klasörünü kopyala; var olan dosyaların üzerine yazma. Aynı proje dizinini kullanan Antigravity ve Codex ortak hedef klasörü paylaşabilir. Skill keşfini ve çağrılmasını kurulu sürümde kontrol et. Gem içindeki uzmanlık prosedürünü SKILL.md'ye dönüştür; izin ve workflow ayarlarını ayrı yapılandır.

Resmî başvuru: [Antigravity Skills](https://antigravity.google/docs/ide/skills/), [Claude Code Skills](https://code.claude.com/docs/en/skills), [Codex Skills](https://developers.openai.com/codex/skills/). Ürün sürümlerine göre değişiklik olabilir.

## 4. Uygulamalı cross-model review

1. Küçük bir sentetik örnek, yazılı kabul kriterleri ve insan tarafından hazırlanmış testler seç.
2. Generator modelini belirle ve üretilen artifact'ın Git commit SHA'sını kaydet.
3. Diğer iki modelde temiz, mümkünse salt okunur oturum aç; aynı skill, gereksinimler ve artifact'ı ver. İlk raporları birbirlerine gösterme.
4. Mevcut CI testlerini çalıştır. Çıktıları ve çıkış kodlarını kaydet.
5. Raporları ve CI kanıtını insan incelemesiyle birleştir. Kanıt yetersizse INCONCLUSIVE, doğrulanmış ihlal varsa FAIL; gerekli kanıtlar sağlanırsa kapsamı belirtilmiş PASS. Model mutabakatı tek başına yeterli değildir.
6. Rollerini değiştirerek deneyi tekrarla. Token, süre, maliyet ve retry sınırlarını önceden belirle; ölçülemeyen değerleri eksik olarak kaydet.

## 5. Teslim ve değerlendirme

- Skill dosyası ve Git revision.
- İki bağımsız review raporu, CI çıktısı ve nihai karar.
- Model/sürüm, artifact SHA, süre, mevcut token/maliyet verileri, hata ve belirsizlik kaydı.
- Bir sayfalık karşılaştırma: self-review, aynı model ailesi ve farklı model ailesi ile review; yanlış kabul, ortak hatalar ve maliyet.
- Kısa agent'sız sözlü savunma: bir bulguyu ve bir testi açıklayabilme.

Yalnızca sentetik veya paylaşımı onaylanmış veriler kullan. Kurumsal gizli bilgileri, anahtarları ve patent hassasiyetli içeriği sağlayıcılara aktarma. Bu tutorial öneri niteliğindedir; platformlar arası çalışma ve runtime enforcement henüz doğrulanmış değildir.

## Modeller arası inceleme ne gösterir?

Bir beceriyi farklı platforma taşırken görevin amacı korunur, bağlamın ve araçların sağlanma biçimi uyarlanır. Çıktı farklarını yorumlayabilmek için platformlarda aynı girdiyi kullanın.

İkinci model birincinin varsayımlarını tekrarlayabilir. Knight ve Leveson bağımsız yazılmış programlarda bağımlı hatalar gözlemlemiştir. Deney dil modellerini ölçmemiştir; burada bağımsızlığı varsaymak yerine sınamak için bir gerekçe sunar.

Alıştırmada her platformun girdisini, beklenen sonucu ve gözlenen çıktıyı saklayın. İki inceleyici de hatalı bir sonucu kabul ederse önce ortak kabul ölçütünü inceleyin.

[Knight & Leveson, An experimental evaluation of the assumption of independence in multi-version programming](https://doi.org/10.18130/V3P499)

## Sonraki tutorial

[Capability-Based Agent Design & Skill Matrix](capability-based-agent-design-tutorial.md): gerekli kabiliyetlerden başlayarak rol ve yetki tasarlama, model rotasyonu ve sürekli güvence planı.
