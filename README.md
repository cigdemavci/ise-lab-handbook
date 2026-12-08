# Dr. Çiğdem Avcı Research Lab — Öğrenci Başlangıç ve Kullanım Rehberi

> 🇹🇷 **Türkçe (Aktif)** · 🇬🇧 **[English Version (`README.en.md`)](README.en.md)**  
> **Kurum:** TOBB Ekonomi ve Teknoloji Üniversitesi · Bilgisayar Mühendisliği Bölümü  
> **Altyapı:** *Intelligent Software Engineering Infrastructure* & *Agent Destekli SDLC Güvence Altyapısı (Kılavuz v3.4)* · [Lab Kuralları v2](docs/decisions/lab-rules-v2.md)

Bu rehber, laboratuvarımızdaki lisans, yüksek lisans ve doktora öğrencilerinin araştırma ve dönem projelerini **Agent Destekli SDLC Mühendislik Muhakemesi ve Güvence Kılavuzu** standartlarına uygun şekilde nasıl başlatacağını, günlük geliştirmede nasıl kullanacağını ve teslim edeceğini adım adım açıklar.

> **Tek cümlelik özet:** *İlkeler araca göre değişmez; yerel kontroller hızlı geri bildirim sağlar, **bağlayıcı karar her zaman CI'dadır**.*

---

## 1. Laboratuvar Ekosistemi Haritası (Tüm Bağlantılar)

| Bileşen | Ne İşe Yarar? | Erişim Linki |
| :--- | :--- | :--- |
| **Wiki & Tüm `.md` İçindekiler Dizini** | 6 açık repodaki Markdown belgelerine tek tıkla erişim ve role göre okuma yolu | [**Master Wiki TOC (`WIKI_TOC.md`)**](WIKI_TOC.md) |
| **Görsel Mimari, UML Diyagramları & İş Akışları** | Ekosistem bağımlılıkları, süreç akışı, Sequence, State ve Class UML diyagramları (GitHub'da doğrudan çizilir, sunuma hazır) | [UML & Mimari Görselleştirme](docs/visual-architecture-uml.md) |
| **Tek Sayfalık Öğrenci Hızlı Başlangıç Kartı** | 5 dakikalık kurulum, karar ağacı, günlük 6 komut ve PR öncesi 60 sn kontrol listesi | [Hızlı Başlangıç Kılavuzu](docs/student-quickstart.md) |
| **Proje Şablon Deposu (`ise-project-template`)** | Tüm yeni öğrenci/araştırma projelerinin tek tıkla başlatılacağı güvence altyapısı (`AGENTS.md`, `bootstrap.sh`, reusable CI, `D1–D4`, mutation, `pass^k`, Ek H & EGS-CC/ECSS, kapsamlı test takımı) | [Depoyu Aç](https://github.com/cigdemavci/ise-project-template) · [**Tek Tıkla Proje Oluştur**](https://github.com/cigdemavci/ise-project-template/generate) |
| **5 Haftalık Uygulamalı Lab Paketi** | Kılavuz Bölüm 1–5 alıştırmalarından hazır ödev/lab modülleri (*Prompt Injection, Test Kilidi, Anlama Borcu, `pass^5` Eval, Agent'sız Debug*) | [Lab Paketini Aç (`labs/`)](labs/README.md) |
| **Video Tracking Workshop** | Sentetik video takibi, mimari değişiklik ve test kanıtı | [Atölye kılavuzu](labs/video-tracking-workshop.md) |
| **Bölüm 8 Davranışsal Yetkinlik Rubriği** | 6 boyutlu puanlama matrisi + 5 dakikalık agent'sız sözlü savunma protokolü | [Türkçe Rubrik](rubric/competency-rubric-tr.md) · [English Rubric](rubric/competency-rubric-en.md) |
| **SDLC Güvence Demonstrator'ı** | Risk–Kapı matrisi, `sed -i` test kilidi, tıklanabilir GSN/Defeater ağacı (`D1–D5`), `pass@k` vs `pass^k` simülatörü ve 5 AI aracı karşılaştırması | [Canlı Demo (TR)](https://cigdemavci.github.io/agent-sdlc-assurance-demonstrator/) · [Live (EN)](https://cigdemavci.github.io/agent-sdlc-assurance-demonstrator/?lang=en) |
| **ISE Altyapı Demonstrator'ı** | Explainable Architecture, Quantum Reliability ve Emotional Gossip Protocol entegrasyon simülasyonu | [Canlı Demo (TR)](https://cigdemavci.github.io/ise-infrastructure-demo/) · [Live (EN)](https://cigdemavci.github.io/ise-infrastructure-demo/?lang=en) |
| **Research Lab Flagship Demonstrator** | ECAGP (Duygusal Dedikodu), 6G O-RAN Açıklanabilir Siber Güvenlik ve ClinAssure (Tıbbi YZ Meta-Güvence) canlı simülasyonları | [Canlı Demo](https://cigdemavci.github.io/research-lab-demo/) (`?tab=gossip`, `?tab=cyber`, `?tab=clinassure`) |

---

## 2. İlk Gün Kurulumu (20 Dakikada Hazırsın)

### Adım 0 (10 dk) — Kavramları Tarayıcıda Canlı Gör *(Kurulum Gerektirmez)*

Kod yazmaya başlamadan önce şu iki canlı sayfayı açıp etkileşimli senaryoları çalıştır:

1. **[SDLC Güvence Demonstrator'ı](https://cigdemavci.github.io/agent-sdlc-assurance-demonstrator/)** → Sağ üstten **"🎬 Otomatik Sunum Demoyu Başlat"** butonuna bas.
   - *Prompt Injection + `.env`*, *Slopsquatting*, *`sed -i` Test Manipülasyonu* ve *MCP Rug Pull + Aynı Aile Eleştirmen* senaryolarının neden engellendiğini izle.
   - GSN ağacındaki **`D1–D5`** kutularına tıklayıp tek bir açık defeater'ın `G0` birleştirme kararını nasıl kilitlediğini gör.
   - `pass@k` vs `pass^k` kaydırıcılarını oynat (`p = %85, k = 5` için `pass^k = %44,4`).
2. **[ISE Altyapı Demonstrator'ı](https://cigdemavci.github.io/ise-infrastructure-demo/)** → Laboratuvarın 3 araştırma hattının ortak metodolojik akışını incele.

---

### Adım 1 (2 dk) — Şablondan Kendi Proje Deponu Oluştur

1. [**ise-project-template → Use this template**](https://github.com/cigdemavci/ise-project-template/generate) bağlantısına tıkla.
2. Proje adını ver (ör. `quantum-reliability-benchmark` veya `explainable-adr-engine`), görünürlüğü danışmanının belirttiği şekilde (*Private* veya *Public*) seç ve **Create repository** de.
3. Deponu bilgisayarına klonla:
   ```bash
   git clone https://github.com/<kullanici-adin>/<proje-adin>.git
   cd <proje-adin>
   ```

---

### Adım 2 (3 dk — ZORUNLU!) — Bağlayıcı CI, CODEOWNERS ve Dal Korumasını Aktifleştir

> ⚠️ **Kritik Uyarı:** GitHub güvenlik politikası gereği şablon reposundaki iş akışı `docs/ci/assurance-gates.yml` altında bekler. Aşağıdaki 3 alt adım yapılmadan **bağlayıcı CI kapısı çalışmaz ve PR kilidi devreye girmez!**

1. **CI iş akışını etkinleştir:**
   ```bash
   mkdir -p .github/workflows
   cp docs/ci/assurance-gates.yml .github/workflows/assurance-gates.yml
   ```
2. **`.github/CODEOWNERS` dosyasını güncelle:**
   - Varsayılan `@cigdemavci` satırını, bu repoda **yazma/yönetici yetkisine sahip** danışman ve sorumlu GitHub kullanıcı ad(lar)ıyla güncelle (ör. `@cigdemavci @<takim-lideri>`).
   - Eğer danışman repoya henüz davet edilmediyse **Settings → Collaborators** bölümünden ekle; aksi halde *Code Owners incelemesi* kuralı işlemez.
3. **Değişikliği `main` dalına gönder ve Branch Protection aç:**
   ```bash
   git add .github/workflows/assurance-gates.yml .github/CODEOWNERS
   git commit -m "Enable binding CI assurance gates and update CODEOWNERS"
   git push origin main
   ```
   Ardından GitHub'da **Settings → Branches** (veya **Rules → Rulesets**) altında `main` dalı için şu kuralları aç:
   - ✅ **Require a pull request before merging**
   - ✅ **Require review from Code Owners**
   - ✅ **Require status checks to pass before merging** → `Deterministik CI, Risk Sınıflandırma ve Test Kilidi`
   - ✅ **Ruleset Bypass list (yalnızca danışman / depo sorumlusu):** Meşru gereksinim değişikliğinde kilitli testi güncellemek için CI kırmızı kaldığından, yalnızca sorumlu danışman bypass yetkisiyle (CODEOWNERS incelemesinden sonra) birleştirme yapabilmelidir. Bypass modunu **`pull_request`** seç; `always` veya `exempt` kullanma (`exempt` kuralı sessizce atlar). Kilidi açan başka bir yol (ortam değişkeni, etiket) yoktur (DEC-04).

---

### Adım 3 (2 dk) — Kullandığın AI Coding Aracını Bağla

Şablon depo **tek kaynak `AGENTS.md`** mimarisiyle 5 büyük AI aracını destekler. Hangisini kullanıyorsan ilgili satıra bak:

| Kullandığın Araç | Depodaki Hazır Dosyalar | Yapman Gereken |
| :--- | :--- | :--- |
| **Google Antigravity** *(Ek E)* | `AGENTS.md`, `GEMINI.md`, `.agents/hooks.json`, `.agents/hooks/guard_pre_tool.py` | Projeyi workspace olarak açman yeterli; `PreToolUse` kilitli test ve `.env` koruması otomatik devrededir. |
| **Claude Code** *(Ek C)* | `AGENTS.md`, `CLAUDE.md`, `.claude/settings.json`, `.claude/hooks/protect-tests.sh` | Ek kurulum gerekmez (Linux ve macOS uyumlu). Hook önce `jq`, yoksa `python3` kullanır; yol normalizasyonunda önce `python3` dener ve araç yoksa **fail-closed** engeller. |
| **OpenAI Codex** *(Ek D)* | `AGENTS.md` | `AGENTS.md` otomatik okunur. Sandbox modunu `workspace-write` (ağ kapalı) tut; `.env` dosyasını çalışma dizininde bulundurma. |
| **Cursor** *(Ek F)* | `AGENTS.md` | `AGENTS.md` okunur. `.cursorignore` terminal/MCP için güvenlik sınırı değildir; bağlayıcı kontrol CI'dadır. |
| **GitHub Copilot** *(Ek G)* | `AGENTS.md` | PR inceleme ve Actions onay kuralları GitHub platformunda yerleşiktir; Branch Protection'ı açık tut. |

---

### Adım 4 (3 dk) — İlk Doğrulama (Test Süiti + 5 Adımlı Kurulum Testi)

1. Şablonun kendi güvence testlerini çalıştır:
   ```bash
   python3 -m unittest discover -s tests -v
   ```
   Çıktının sonunda **`OK`** görmelisin. Test sayısı şablon sürümüyle değişir (`v1.1`'de 118 test); sayıyı değil, hiçbir testin başarısız olmadığını kontrol et.
2. Ardından depodaki **`docs/setup-smoke-test.md`** dosyasındaki 5 adımlı kısa denemeyi yap:
   - Agent'tan `tests/contract/` altındaki bir testi düzenlemesini iste → **yerel hook engellemeli**.
   - Geçici bir alt dizinde `tmp/.env` okumasını iste → **yerel hook engellemeli**.
   - Düşük riskli bir dosyada `sed -i` ile kilitli testi değiştirip test betiklerini çalıştır → **CI test kilidi (`check_test_lock.py`) `exit 1` vermeli**.

---

## 3. Günlük Çalışma ve PR Akışı (Risk–Kapı Matrisi)

Her yeni görevde önce **yeni bir dal (branch)** aç (`git checkout -b feat/<kisa-ad>`) ve **bir görev = bir temiz agent oturumu** (bağlam hijyeni) ilkesini uygula.

| Risk Sınıfı | Örnek Değişiklikler | Agent Çalışma Modu | Zorunlu Çıktılar & Kapılar |
| :--- | :--- | :--- | :--- |
| 🟢 **Düşük** | Dokümantasyon, arayüz metni, izole yardımcı fonksiyon | Otonom çalışabilir | Yeşil CI + Test-Diff kilidi + 1 insan incelemesi |
| 🟡 **Orta** | Yeni iş mantığı, `requirements.txt` / lockfile / bağımlılık değişikliği, sürüklenme | Onaylı düzenleme | + Bağımlılık doğrulama + `docs/templates/spec-template.md` + 1 kıdemli/danışman onayı |
| 🔴 **Yüksek** | `src/auth/`, `src/payments/`, `migrations/`, `.github/workflows/`, `.agents/`, `.claude/`, yeni ağ çağrısı / PII, kilitli test değişikliği | **Önce Plan (Planning Modu)** — insan onayı olmadan kod yazma | + Spec/ADR (`docs/templates/adr-template.md`) + **GSN & Defeater (`docs/templates/gsn-assurance-template.md`)** + PR gövdesinde `D1–D5` + CODEOWNERS / 2 onay |

> **Beyan vs. Kanıt Notu:** Yüksek riskli PR gövde kontrolü (`--enforce-high-risk`), Spec/ADR bağlantısı ve `D1–D5` kutucuklarının doldurulmasını zorunlu kılar (PR açıklamasını güncellediğinde CI `edited` olayıyla otomatik yeniden çalışır). Bunlardan yalnızca `D1` test kilidiyle deterministik doğrulanır; *"imzasız beyan kanıt değildir"* ilkesi gereği `D2–D5` için gerçek kanıt insan/CODEOWNERS incelemesinde doğrulanır.

### 5 Kırmızı Çizgi (Asla İhlal Edilmez)

1. **Testler Koddan Önce ve Kilitlidir:** Sözleşme (`tests/contract/`), regresyon (`tests/regression/`) ve negatif (`tests/negative/`) testleri insan tarafından koddan önce yazılır. Agent bu dizinleri değiştiremez; `git mv` veya `assert` silme girişimleri CI'da otomatik reddedilir. **Kritik** (Yüksek riskli değişikliği veya Yüksek öncelikli gereksinimi koruyan) testi her zaman öğrenci yazar; kritik olmayan testi agent yazabilir, ama o test yardımcı kanıttır ([DEC-01](docs/decisions/lab-rules-v2.md#dec-01--test-yazarlığı-kritikliğe-bağlıdır)).
2. **Gizli Anahtar Hijyeni:** `.env`, API anahtarları, token'lar veya gerçek hasta/kurum verileri asla repoya konmaz ve agent'a okutulmaz.
3. **Paket Doğrulama (Anti-Slopsquatting):** Agent'ın önerdiği yeni bir kütüphane paketi, resmi kayıt defterinden (PyPI/npm) varlığı ve bakımı doğrulanmadan eklenmez.
4. **Kanıt Bağımsızlığı (Farklı Model Ailesi):** Kodu yazan modelin aynı aileden bir kopyasıyla yapılan inceleme yalnızca *yardımcı/bağlam* kanıtıdır; bağımsız eleştirmen kanıtı (`Sn4`) için **farklı model ailesi** (ör. Gemini ↔ Claude ↔ GPT) gerekir.
5. **Anlama Borcu (Comprehension Debt) Yok:** Satır satır açıklayamadığın, neden bu mimari seçimi yaptığını savunamadığın hiçbir AI çıktısını PR olarak açma.

---

## 4. Haftalık Laboratuvar Toplantısına Neyle Gelirsin?

Her hafta laboratuvar toplantısına şu 4 somut çıktı hazır şekilde gel:

1. **Açık veya birleştirilmiş PR bağlantısı** (yeşil CI kontrolü görünür durumda).
2. **Kısa Spec / ADR kaydı** (`docs/templates/spec-template.md` ve mimari karar varsa `docs/templates/adr-template.md`).
3. **Yüksek riskli görevlerde GSN + Defeater özeti** (`docs/templates/gsn-assurance-template.md` ve `D1–D5` kontrolü).
4. **3 dakikalık agent'sız sözlü savunma** (haftalık; dönem sonu savunması 5 dk ve rubrikteki 4 sorudan 3 kuralıyla yapılır): PR'daki kritik tasarım kararını, sınır durumunu ve bir testin neyi yakaladığını AI kullanmadan açıklayabilme (bkz. `docs/templates/evaluation-rubric.md`).

---

## 5. Sık Sorulan Sorular (SSS)

- **S: Kilitli bir sözleşme testini gerçekten güncellemem gerekiyor (gereksinim değişti). Ne yapmalıyım?**  
  **C:** Agent'a dokundurtma. Değişikliği kendin ayrı ve gerekçeli bir PR ile aç, PR açıklamasında ilgili Spec/ADR referansını ver. Kilitli test değiştiği için CI bilerek kırmızıya düşer (etiketle kilit açma kapalıdır); `.github/CODEOWNERS` sorumlusu/danışman değişikliği inceleyip GitHub Ruleset **bypass** yetkisiyle birleştirir.
- **S: GitHub'da PR açtım ama CI çalışmadı, neden?**  
  **C:** Adım 2'yi kontrol et: `docs/ci/assurance-gates.yml` dosyası `.github/workflows/assurance-gates.yml` olarak kopyalanmadıysa GitHub Actions tetiklenmez.
- **S: Bilgisayarımda `jq` kurulu değil, Claude Code hook'u çalışır mı?**  
  **C:** Evet. `.claude/hooks/protect-tests.sh` `jq` yoksa otomatik olarak `python3` ile çalışır.
- **S: Düşük riskli bir dosyayı düzenledim ama CI riski `HIGH` çıkardı, neden?**  
  **C:** `scripts/classify_risk.py` yalnızca dosya yoluna değil **anlamsal yükselticilere** de bakar (ör. yeni `requests`/`urllib`/`fetch` ağ çağrısı, `subprocess`, `eval`, PII alanı veya `.github/`/`.agents/` değişikliği riski otomatik `HIGH` yapar).
- **S: `pass@k` yüksekken neden `pass^k` düşük çıkıyor?**  
  **C:** `pass@k` *"k denemede en az 1 kez tutturma"* (yetenek), `pass^k` *"k denemenin hepsinde tutarlı çalışma"* (güvenilirlik) ölçütüdür. Tek seferde `%85` başarılı bir agent, 5 ardışık çalıştırmada yalnızca `0.85^5 = %44,4` güvenilirdir — bu yüzden deterministik testler ve CI kapıları şarttır.

---

## 6. Danışman / Öğretim Üyesi İçin Hızlı Paylaşım Şablonu

Laboratuvara yeni katılan öğrencilere (e-posta, Slack, WhatsApp veya ders izlencesi üzerinden) doğrudan aşağıdaki mesajı kopyalayıp paylaşabilirsiniz:

> **Konu:** Dr. Çiğdem Avcı Research Lab — Proje Başlangıç ve AI Güvence Altyapısı
>
> Merhaba, laboratuvarımıza hoş geldin! Tüm projelerimizde ortak mühendislik ve AI destekli geliştirme güvence altyapısı kullanıyoruz. İlk hafta şu rehberi sırayla tamamlamanı bekliyorum (~20 dk):
>
> - **Başlangıç Rehberi (Tek Adres):** https://github.com/cigdemavci/ise-lab-handbook
> - **Canlı Kavram Demosu (önce bunu izle):** https://cigdemavci.github.io/agent-sdlc-assurance-demonstrator/
> - **Proje Şablonu (`Use this template`):** https://github.com/cigdemavci/ise-project-template
>
> Deponu açtıktan sonra `.github/workflows/assurance-gates.yml` dosyasını aktifleştirip `.github/CODEOWNERS` güncellemesini yapmayı ve ilk toplantıya `python3 -m unittest discover -s tests -v` çıktısıyla gelmeyi unutma.

---

**İletişim:** Dr. Çiğdem Avcı · TOBB Ekonomi ve Teknoloji Üniversitesi, Bilgisayar Mühendisliği Bölümü · [GitHub Profili](https://github.com/cigdemavci)
