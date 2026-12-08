# AGENTS.md — ise-lab-handbook

Bu dosya, bu depoda çalışan agent'lar için kuralları tanımlar. Kararların gerekçesi: [Lab Kuralları v2 — Karar Kaydı](docs/decisions/lab-rules-v2.md). [English version](AGENTS.en.md).

> Bu dosya bir talimattır, güvenlik sınırı değildir. Bağlayıcı karar dal koruması ve insan onayındadır.

## 1. Hangi kural seti geçerli? (DEC-05)

1. **İlkeler:** Agent Destekli SDLC Güvence Kılavuzu v3.4 ve AI-Native Test Mühendisliği v2.1. Kaynak niteliğindedir, bağlayıcı değildir.
2. **Bağlayıcı:** Dal koruması, CODEOWNERS ve insan onayı. Bu dosyayla çelişirse bağlayıcı olan kazanır.
3. **Bu dosya:** Handbook deposunda geçerlidir. Bir alt dizinde AGENTS.md varsa, düzenlenen dosyaya en yakın olan geçerlidir.
4. **Öğrenci projeleri:** `ise-project-template` içindeki AGENTS.md ve CI geçerlidir, bu dosya değil.
5. **HOTL politikası** (`policy/autonomy.json`, A/B/C sınıfları, veto süresi): Yalnızca `agentic-pattern-library` deposunda bağlayıcıdır.

## 2. Bu depodaki risk düzeyleri

| Düzey | Örnek yollar | Kural |
|---|---|---|
| Düşük | `docs/`, `labs/*.md`, `WIKI_TOC*.md`, `README*.md` | Agent düzenleyebilir; 1 insan onayıyla birleşir. Otomatik birleştirme yok (DEC-02). |
| Orta | `labs/video-tracking/src/`, `demo.py`, `requirements.txt`, `labs/video-tracking/quality/` | Önce plan; 1 danışman onayı. Bağımlılık değişikliğinde paketin varlığı doğrulanır. |
| Yüksek | `rubric/`, `AGENTS*.md`, `docs/decisions/`, mevcut testlerin assert'leri | Yalnızca öneri; insan karar verir. |

Sınıflandırılamayan yol Orta sayılır.

## 3. Test kuralları (DEC-01, DEC-06)

- **Kritik testi öğrenci yazar.** Kritik test, Yüksek öncelikli bir gereksinime bağlı testtir. Video tracking'de bunlar AC01–AC09'dur (R1, R2, R3 riskleri). Agent bunları yalnızca önerir, dosyaya yazmaz.
- **Kritik olmayan testi agent yazabilir.** Video tracking'de AC10, sıfır kare görevi ve export testleri bu sınıftadır. Agent'ın yazdığı test yardımcı kanıttır.
- **Temel takım korunur.** `labs/video-tracking/tests/test_tracking.py` içindeki mevcut testlerin assert'lerini değiştirme, silme, skip ekleme. Yalnızca gerekçe docstring'leri güncellenebilir.
- Kritik yeni testler `labs/video-tracking/tests/test_ai_native_tracking.py` dosyasına yazılır.

## 4. Diğer kurallar

- Değiştirdiğin test ve dokümanların TR ve EN sürümlerini birlikte güncelle.
- İddia ettiğin her sonucu çalıştırdığın komutla destekle. Çalıştırmadığın şeyi "doğrulandı" diye yazma.
- Bir kaynağı alıntılamadan veya eşlemeden önce oku; doğrulamayı okuyucuya bırakma.
- Her agent işi için `docs/process/agent-log.md` dosyasına bir LOG kaydı ekle.
- Bekleyen insan kararlarını tek yerde tut: [karar kaydı §6](docs/decisions/lab-rules-v2.md#6-bekleyen-insan-kararları). Kopyalama, link ver.
- Bir öneriyi geri alıyorsan bunu kayıtta açıkça yaz.
