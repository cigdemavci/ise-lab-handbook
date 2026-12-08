# Eğitimden Endüstriye — Yazılım Mühendisliği, AI-Native SDLC ve Güvence Rehberi

[English version](industry-guidance.en.md) · [Wiki ana dizini](../WIKI_TOC.md) · [Öğrenci rehberi](../README.md) · [Lab paketi](../labs/README.md)

**Statü:** Eğitsel yönlendirme sayfası · 8 Aralık 2026

> **Kapsam ve sınırlama:** Bu laboratuvarın tutorial, örnek kod, agent rolleri, test politikaları, rubrikleri ve demonstratörleri eğitim ve araştırma amaçlı referans örnekleridir. Endüstriyel standart, sertifikasyon programı, üretime hazır altyapı veya herhangi bir standarda uygunluk beyanı değildir. Gerçek projelerde uygulanabilir standartlar, sözleşmeler, mevzuat, riskler, kritiklik, kurum politikaları ve yetkili uzmanların onayı esas alınır. Lab'daki bir testin geçmesi, endüstriyel uygunluk veya ürün güvenliği kanıtı değildir.

## İçindekiler

- [1. Lab ile endüstri arasındaki fark](#1-lab-ile-endüstri-arasındaki-fark)
- [2. Yaşam döngüsü ve kalite standartları](#2-yaşam-döngüsü-ve-kalite-standartları)
- [3. Açık endüstri rehberleri](#3-açık-endüstri-rehberleri)
- [4. Lab tutorial eşlemesi](#4-lab-tutorial-eşlemesi)
- [5. AI-native test mühendisliği](#5-ai-native-test-mühendisliği)
- [6. Sektöre özgü güvence](#6-sektöre-özgü-güvence)
- [7. Üretime geçişte gerekli ek çalışmalar](#7-üretime-geçişte-gerekli-ek-çalışmalar)
- [8. Önerilen okuma yolu](#8-önerilen-okuma-yolu)

## 1. Lab ile endüstri arasındaki fark

| Lab örneği | Endüstriyel uygulamada ayrıca gerekenler |
|---|---|
| Sentetik senaryo, sınırlı test verisi | Gerçek kullanım koşulları, temsili ve bağımsız veri, veri yönetişimi |
| Agent rolleri ve prompt sözleşmeleri | Kimlik, yetki, araç ve veri erişiminin gerçek ortamda uygulanması ve denetlenmesi |
| Yerel hook ve CI kapısı | Korunan dallar, bağımsız onay, bypass yönetimi, yapılandırma ve değişiklik kontrolü |
| Spec, ADR, GSN ve kanıt örnekleri | Onaylı gereksinim temeli, izlenebilirlik, risk temelli güvence planı ve bağımsız değerlendirme |
| Öğrenci rubriği ve agent'sız savunma | Kuruma özgü yetkinlik ve sorumluluk tanımları, eğitim ve denetim kayıtları |
| Demo ve örnek metrik | Gerçek ölçüm, tekrar edilebilir deney, hata analizi ve operasyonel izleme |

Endüstride tek bir evrensel AI-native SDLC yöntemi yoktur. Takımlar risk ve bağlama göre yöntemlerini seçer. Lab'daki farklı model ailelerinden inceleme, kilitli testler ve otonomi sınıfları yerel eğitim tasarımıdır; evrensel zorunluluk veya bağımsızlık garantisi değildir. CI'nin bağlayıcılığı ancak doğru yapılandırılmış ve yetkisi korunan ortamlarda sağlanır.

## 2. Yaşam döngüsü ve kalite standartları

Aşağıdaki bağlantılar resmî kataloglara yönlendirir. Bazı standartların tam metni ücretli olabilir. Yürürlükteki edisyonu ve sözleşmede istenen sürümü ayrıca kontrol edin.

| Kaynak | Ne öğrenilir? |
|---|---|
| [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html) | Yazılım yaşam döngüsü süreçleri: geliştirme, edinim, işletim, bakım ve emeklilik |
| [IEEE Systems Council — Standards and Best Practices](https://ieeesystemscouncil.org/standards/system-engineering-standards) | SWEBOK, IEEE 730 ve ISO/IEC/IEEE 29119 serisine giriş; test süreçleri, dokümantasyon ve teknikler |
| [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) | Ürün kalite modeli ve ölçülebilir kalite hedefleri |

Bunlar lab dokümanlarının uygunluk matrisi değildir. Gereksinim bazında eşleme, uygulanabilirlik ve kanıt incelemesi ayrı çalışmalardır.

## 3. Açık endüstri rehberleri

| Kaynak / tür | Kullanım amacı |
|---|---|
| [Google Engineering Practices — Code Review](https://google.github.io/eng-practices/review/) — şirket uygulama rehberi | Tasarım, karmaşıklık, testler, bakım ve bağımsız kod incelemesi |
| [NIST SSDF SP 800-218 v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) — açık öneri çerçevesi | Güvenli geliştirme, yazılım bileşenlerinin korunması, zafiyet yönetimi |
| [NIST SSDF proje sayfası](https://csrc.nist.gov/Projects/ssdf) — açık rehber ve profiller | SP 800-218A dahil GenAI ve foundation model geliştirme profilleri; kapsamını coding agent kullanımıyla karıştırmayın |
| [NIST AI RMF GenAI Profile, AI 600-1](https://doi.org/10.6028/NIST.AI.600-1) — gönüllü risk yönetimi rehberi | AI risklerinin belirlenmesi, değerlendirilmesi ve yönetimi |
| [OWASP Securing Agentic Applications Guide 1.0](https://genai.owasp.org/resource/securing-agentic-applications-guide-1-0/) — açık topluluk rehberi | Agent erişim sınırları, araç kullanımı ve güvenlik tasarımı |
| [OWASP AISVS](https://owasp.github.io/www-project-artificial-intelligence-security-verification-standard-aisvs-docs/) — açık doğrulama gereksinimleri kataloğu | AI sistemlerinin test edilebilir güvenlik gereksinimleri |
| [NASA Software Engineering and Assurance Handbook](https://swehb.nasa.gov/) — açık kurum rehberi | Yaşam döngüsü, V&V, assurance ve kanıtların yönetimi |

Bu kaynaklar farklı otoriteler ve amaçlara sahiptir; şirket rehberi veya gönüllü çerçeve, sözleşmesel standartla eşdeğer değildir.

## 4. Lab tutorial eşlemesi

| Lab materyali | Endüstride araştırılacak konu | Başlangıç kaynağı |
|---|---|---|
| [Hafta 1: Prompt injection](../labs/lab-01-prompt-injection.md) | Untrusted input, tool permissions, secrets, threat modeling | OWASP Agentic Guide, AISVS, SSDF |
| [Hafta 2: Test manipulation](../labs/lab-02-test-manipulation.md) | Test bütünlüğü, değişiklik yönetimi, bağımsız inceleme ve CI | Google Code Review, SSDF, 29119 |
| [Hafta 3: Comprehension debt](../labs/lab-03-comprehension-debt.md) | Bakım yapılabilirlik, gereksinim ve tasarım anlaşılabilirliği | ISO 25010, Google Code Review |
| [Hafta 4: pass@k / pass^k](../labs/lab-04-pass-k-eval.md) | Stokastik değerlendirme, tekrarlı deney ve kabul riskleri | NIST AI RMF GenAI Profile |
| [Hafta 5: Agentless debug ve governance](../labs/lab-05-agentless-debug-and-governance.md) | Yetkinlik, güvenlik, veri ve lisans yönetişimi | SSDF, AI RMF |
| [Video Tracking Workshop](../labs/video-tracking-workshop.md) | Gereksinim, regresyon, olay sözleşmesi, test kanıtı | 29119, Google Code Review, NASA SWEHB |
| [Multi-Agent SDLC](multi-agent-sdlc-case-study.en.md) | Rol ayrımı, değişiklik ve doğrulama yönetimi | 12207, NASA SWEHB, OWASP |
| [Capability-Based Agent Design](capability-based-agent-design-tutorial.md) ve [Portable Agent Skills](portable-agent-skills-tutorial.md) | Yetki, değerlendirme, taşınabilirlik ve yapılandırma | OWASP, AI RMF |
| [Human-on-the-Loop](human-on-the-loop-tutorial.md) | İnsan gözetimi, eskalasyon, otonomi ve karar sorumluluğu | AI RMF, OWASP |
| [Agentic Pattern Library](https://github.com/cigdemavci/agentic-pattern-library) | Örüntülerin kanıt düzeyi ve uygulama sınırları | NASA SWEHB, ISO 25010 |

Bu eşleme konu bazlı okuma önerisidir; normatif madde eşlemesi değildir. pass^k örneğindeki p^k hesabı bağımsız ve aynı başarı olasılığına sahip denemeler varsayar; gerçek agent sonuçları korelasyon gösterebilir.

## 5. AI-native test mühendisliği

[İngilizce v2.1](https://drive.google.com/file/d/1t8LEGllnkeiZJuvrgZ4U5RoLkG-GSLWr/view) · [Türkçe v2.1](https://drive.google.com/file/d/1z80HRKoHR1KoS81eKYE9EVor6XnAxOMt/view) — araştırma taslağı.

AI ile yazılım testi üretmek ve AI içeren bir sistemi test etmek farklı işlerdir. Agentic workflow testleri üçüncü bir boyut olarak ele alınabilir. Test mühendisi önce onaylı kabul kriterleri ve bağımsız beklenen sonuçlar belirler; test üretimi, çalıştırma, hata tespiti ve karar yetkisini ayırır. Coverage, mutation score ve başarılı testler ayrı göstergelerdir; hiçbiri tek başına güvence sağlamaz.

Video tracking starter, öğrenilmiş bir nesne tespit modeli değil, sentetik görüntüde renk ve Canny/Sobel tabanlı bir takip örneğidir. Burada nesne kimliği ve olay sözleşmesi öğretilebilir. Gerçek görüntüler, farklı ortamlar, occlusion, yanlış pozitif/negatifler, performans, veri mahremiyeti ve saha validasyonu ayrıca değerlendirilmelidir. TRACK-001 ileri tutorial önerisidir; uygulanmış özellik varsayılmamalıdır.

V2.1'deki yeni testlerin ve mutantların çalıştırılması açık bir doğrulama adımıdır. Önerilen kabul kriterleri de onay gerektirir. Bkz. [Wiki review durumu](../WIKI_TOC.md#ai-native-test-engineering--inceleme-durumu).

## 6. Sektöre özgü güvence

- Uzay: [ECSS-E-ST-40C Rev.1 (2025)](https://ecss.nl/standard/ecss-e-st-40c-rev-1-software-30-april-2025/?template=discovery) ve [ECSS-Q-ST-80C Rev.2 (2025)](https://ecss.nl/standard/ecss-q-st-80c-rev-2-software-product-assurance-30-april-2025/). Yazılım mühendisliği ve ürün güvencesi; projeye özel tailoring gerekir.
- NASA projeleri: [NPR 7150.2D ve NASA-STD-8739.8 kaynakları](https://www.nasa.gov/intelligent-systems-division/software-management-office/nasa-software-engineering-procedural-requirements-standards-and-related-resources/). Uygulanabilirlik sözleşme ve proje sınıfına bağlıdır.
- Sağlık, otomotiv, havacılık, finans ve diğer regüle sektörler: Alanın kendi güvenlik, kalite, veri ve mevzuat gereksinimleri ayrıca belirlenmelidir; uzay standartları bu alanlara otomatik olarak taşınamaz.

Lab'daki EGS-CC/ECSS profili öğretim amaçlı bir uyarlama örneğidir, uzay yazılımı kalifikasyonu değildir. ClinAssure ve diğer araştırma demonstratörleri operasyonel veya klinik validasyon kanıtı değildir.

## 7. Üretime geçişte gerekli ek çalışmalar

1. Sistem sınırlarını, paydaşları, kullanım bağlamını ve kritiklik seviyesini belirleyin.
2. Uygulanabilir standart ve sözleşmeleri seçin; gereksinim bazında tailoring ve uygunluk matrisi oluşturun.
3. Risk, tehdit, güvenlik, gizlilik ve veri yönetişimi planını onaylatın.
4. Gereksinimler, mimari, test oracles, test verisi, model ve araç sürümleri için konfigürasyon temeli kurun.
5. Gerçek erişim kontrollerini, bağımsız test ortamını ve CI/onay mekanizmalarını uygulayıp doğrulayın.
6. Bağımsız V&V, regresyon, hata enjeksiyonu, performans ve gerekli güvenlik değerlendirmelerini yapın; açık bulguları saklamayın.
7. Yetkili kabul ve release kararını belgeleyin; izleme, olay yönetimi, rollback, model/dependency değişikliği ve bakım süreçlerini kurun.

Bunlar önerilen hazırlık adımlarıdır, eksiksiz sertifikasyon kontrol listesi değildir.

## 8. Önerilen okuma yolu

1. **Lisans öğrencisi:** [Lab başlangıç rehberi](../README.md), Google Code Review, Video Tracking Workshop, ISO 29119 kavramları.
2. **Test/QA mühendisi:** ISO 29119, ISO 25010, NIST SSDF, AI-native test kılavuzu ve bağımsız oracle çalışması.
3. **AI/agent geliştiricisi:** OWASP Agentic Guide, AISVS, AI RMF GenAI Profile ve Multi-Agent SDLC.
4. **Assurance araştırmacısı:** NASA SWEHB, ISO 12207, ilgili sektörel standartlar ve lab deney protokolleri.

Kaynakların resmî çevrimiçi açıklamaları 8 Aralık 2026 tarihinde kontrol edilmiştir. Tam ücretli standartların madde bazında incelemesi, kapsamlı endüstri anketi, lab kontrol mekanizmalarının operasyonel denetimi ve uygunluk değerlendirmesi yapılmamıştır. Sayfa eğitim amaçlı okuma haritasıdır.
