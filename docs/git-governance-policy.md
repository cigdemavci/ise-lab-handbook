# Git Yönetişim Politikası (SCM Temel Çizgisi)

[English](git-governance-policy.en.md)

Bu belge, laboratuvar depolarında insanların ve yapay zekâ ajanlarının Git'i nasıl kullanacağını tanımlar. Merkezi politika burasıdır. Uygulanabilir betikler ve CI kontrolleri `ise-project-template` deposundadır (SPEC-002). Genelleştirilmiş pattern'ler `agentic-pattern-library` deposundadır.

> **Durum:** Önerildi. Onay, SCM-BASELINE-001 başlıklı GitHub Issue'sunda ve bu belgeyi getiren PR'ın incelemesinde verilir. Bu belge onay durumunu tutmaz.

## 1. Sorumluluk dağılımı

| Depo | Sorumluluk |
| --- | --- |
| `ise-lab-handbook` | Merkezi Git yönetişim politikası (bu belge) |
| `ise-project-template` | Yeniden kullanılabilir Git yapılandırmaları, betikler ve CI kontrolleri |
| `agentic-pattern-library` | Genelleştirilebilir yazılım yapılandırma yönetimi pattern'leri |

## 2. Hangi iş nerede yapılır

| Araç | Ne için kullanılır |
| --- | --- |
| **GitHub Issue** | İnsan onayı gerektiren kararlar. Kararı yalnız sahibi işaretler. |
| **Pull Request** | Önerilen yapılandırma ve politika değişiklikleri. |
| **CI** | Bağımsız teknik doğrulama. CI'ın sonucu onay değildir. |
| **PR incelemesi (native review)** | İnsan onayı. "Approve" düğmesi onayın kendisidir. |
| **Ruleset** | Desteklendiği ve etkinleştirildiği yerde bağlayıcı kontrol. |
| **Markdown** | Politika, teknik belge ve karar gerekçesi. |

Markdown dosyası canlı onay durumunun ikinci bir kopyası olmaz. Bir kararın onaylanıp onaylanmadığı ilgili Issue'dan ve PR incelemesinden okunur. Bir dosyaya "onaylandı" yazılması onay yerine geçmez.

## 3. Temel kurallar

1. `main` dalına doğrudan gönderim (push) ve doğrudan birleştirme yapılmaz. Her değişiklik bir dal ve bir PR ile gelir.
2. Ajan kendi PR'ını onaylayamaz, onay kutularını işaretleyemez, yönetici yetkisiyle kuralları atlayamaz.
3. Ajan kullanıcının yerel `~/.gitconfig` dosyasını değiştirmez.
4. Ruleset bir depoda gerçekten etkin değilse, o depoda kurallar yalnızca davranış kuralıdır; bağlayıcı sayılmaz. Bu durum açıkça yazılır.
5. GitHub Education veya başka bir plan kapsamındaki yetkiler, gerçek hesapta doğrulanmadan etkin kabul edilmez. Örneğin özel depolarda Ruleset desteği plana bağlıdır.

## 4. Güvence gereksinimleri

| ID | Kontrol | Öncelik | Şablondaki karşılığı |
| --- | --- | --- | --- |
| SCM-01 | Worktree bazlı ajan kimliği yalıtımı | Must-have | `scripts/new_agent_worktree.py` |
| SCM-02 | İmza, köken ve insan onayının ayrı tutulması | Must-have | Bölüm 5; `verify_provenance_trailer.py` |
| SCM-03 | Yalnız sona eklenen kayıtların bütünlüğü: benzersiz kimlik, geçmiş kayıtların korunması | Must-have | `scripts/check_append_only_log.py` |
| SCM-04 | GitHub'ın kendi onay akışı (Issue + PR incelemesi + Ruleset) | Must-have | Bölüm 2; `approval-gate.yml` |
| SCM-05 | Boş geçişin (`PASS_VACUOUS`) önlenmesi | Must-have | `run_diff_mutation.py --source-dir` |
| SCM-06 | Güvenli Git yapılandırma temel çizgisi | Should-have | `profiles/git/gitconfig-baseline` |
| SCM-07 | Otomatik worktree oluşturma betiği | Should-have | `scripts/new_agent_worktree.py` |
| SCM-08 | Git kısayolları ve bakım ayarları | Nice-to-have | `profiles/git/gitconfig-baseline` |

## 5. Gereksinimlerin açıklaması

### SCM-01 — Her ajan kendi worktree'sinde çalışır
- Her ajan görevi ayrı bir `git worktree` ve ayrı bir dalda yürür.
- Ajanın adı ve e-postası yalnız o worktree'ye yazılır (`git config --worktree`).
- Böylece ana çalışma kopyasındaki commit'ler sahibin kimliğiyle, ajanın commit'leri ajanın kimliğiyle kalır ve birbirine karışmaz.

### SCM-02 — İmza, köken ve onay ayrı şeylerdir
- **İmza:** Commit'i hangi anahtarın oluşturduğunu gösterir. Onay değildir.
- **Köken:** `Co-Authored-By` gibi satırlar yapay zekânın katkısını kaydeder. İmza değildir.
- **İnsan onayı:** Yalnız PR incelemesi ve onay Issue'sudur.
- İmzalı bir ajan commit'i onaylanmış sayılmaz. Köken satırı olmayan bir commit insan yazımı sayılmaz.

### SCM-03 — Kayıt defterleri yalnız sona eklenir
- Ajan iş kaydı gibi dosyalarda her kaydın benzersiz bir kimliği olur (ör. `LOG-0026`).
- Eski kayıt değiştirilmez, silinmez, yeri değiştirilmez; araya kayıt eklenmez.
- Düzeltme yeni bir kayıtla yapılır ve eski kaydın numarasına atıf verir.
- CI bunu denetler. Korunan dosyaların listesi PR'ın base commit'inden okunur; bir PR kendi kayıt dosyasını korumadan çıkaramaz.

### SCM-04 — Onay GitHub'ın kendi araçlarıyla verilir
- Karar gerektiren konu bir Issue olarak açılır; seçenekler ve gerekçe orada yazılır.
- Değişiklik bir PR ile önerilir; Issue'ya bağlanır.
- Onay, PR'daki inceleme onayıdır. Ruleset etkinse birleştirme bu onaya bağlanır.

### SCM-04a — Tek insanlı lab

Lab'da yalnız bir insan (lab sorumlusu) varsa iki kişi kuralı kurulamaz. Bu bölüm onun yerine geçmez; tek insanla elde
edilebilecek en güçlü düzeni ve bunun sınırını açıkça yazar.

1. **Yazan ile onaylayan ayrılır.** Ajan, lab sorumlusunun hesabıyla değil, kendi GitHub hesabıyla (ayrı bir
   otomasyon hesabı ya da GitHub App) çalışır. Lab sorumlusu yalnız onaylar. Bu sağlanmadan ajanın PR'larına
   verilen onay GitHub'da geçersizdir, çünkü yazar kendi PR'ını onaylayamaz.
2. **Ajanın onayı hiçbir zaman sayılmaz.** Ajan hesabı onay kapısındaki `agent_accounts` listesine yazılır.
3. **İkinci insanın yerine iki ek şart konur (şablon SPEC-003, "tek insan kipi"):**
   - farklı model ailesinden bir bağımsız inceleme ve bunun PR'a `Independent-Review: <commit> <model ailesi>`
     satırıyla kaydı;
   - onay için PR açıldıktan sonra en az 24 saat bekleme.
   Bunlar onay değil, kanıttır. Kip varsayılan olarak kapalıdır; açmak lab sorumlusunun kararıdır.
4. **Lab sorumlusu kendisi kod yazarsa** tek insan kipi uygulanmaz. Ya ikinci bir insan (ortak yazar, öğrenci,
   asistan) inceler ya da Ruleset atlatması kullanılır ve gerekçesi SCM-BASELINE-001 Issue'suna yazılır.
5. **Başka insanların zaten bulunduğu yerlerde ikinci onay onlardan alınır:** makale (ortak yazar), patent ve teknoloji
   transfer belgeleri (teknoloji transfer ofisi).
6. **Açık beyan:** Bu düzen SLSA kaynak izinin en üst seviyesindeki iki kişilik incelemeyi karşılamaz. Lab bunu bir
   alt seviye olarak beyan eder.

### SCM-05 — Hiçbir şeye bakmayan bir kontrol "geçti" sayılmaz
- Bir kapı denetleyeceği şeyi bulamazsa (ör. kaynak klasörü yoksa ya da boşsa) sonuç "geçti" değil, **KANITSIZ**tır ve CI başarısız olur.
- Bu sorun ai-native-os Faz 0 kararında görüldü. Bozma denetimi yalnız `src/` klasörüne bakıyordu, depoda `src/` yoktu ve sonuç "geçti" sayıldı.
- Kaynak klasörü her projede açıkça belirtilir (`MUTATION_SOURCE_DIR`).

### SCM-06 — Güvenli yapılandırma
- Şablondaki `profiles/git/gitconfig-baseline` dosyası isteğe bağlıdır ve **depo düzeyinde** eklenir.
- Nesne bütünlüğü denetimlerini açar, sessiz birleştirme commit'lerini engeller (`pull.ff=only`) ve silinen uzak dalları temizler.
- Bu dosya kimlik, parola veya imzalama anahtarı içermez.

### SCM-07 — Worktree'ler betikle açılır
- `new_agent_worktree.py` korunan dallara (`main`, `master`), var olan bir dala ya da var olan bir klasöre worktree açmayı reddeder.
- E-posta açıkça verilir; betik tahmin etmez.

### SCM-08 — Kısayollar ve bakım
- Yalnız okuma amaçlı kısayollar önerilir; hiçbiri geçmişi yeniden yazmaz.
- `git maintenance start` kullanıcının makinesinde zamanlanmış görev kurar. Bu yüzden yalnız belgelenir, otomatik çalıştırılmaz.

## 6. Uygulama sırası

1. Bu politika ve şablondaki SPEC-002 ayrı PR'larla önerilir; ikisi de incelemede bekler.
2. Sahip, SCM-BASELINE-001 Issue'sundaki kararları işaretler.
3. PR'lar sahibin incelemesiyle birleştirilir.
4. Ruleset'ler, desteklendiği doğrulanan depolarda sahip tarafından etkinleştirilir.
5. Projeler `MUTATION_SOURCE_DIR` değerini ve korunan kayıt dosyalarını kendi depolarında tanımlar.

## 7. Bilinen sınırlar

- CI kapıları, Ruleset etkin değilse yalnız uyarı verir; birleştirmeyi engellemez.
- Worktree kimliği yanlış kullanıma karşı bir kolaylıktır; güvenlik sınırı değildir. Kim olduğunu GitHub hesabı ve inceleme belirler.
- Yalnız sona ekleme denetimi Git geçmişinin yeniden yazılmasını (zorla gönderim) tek başına engellemez. Bunu `main` üzerindeki Ruleset engeller.
