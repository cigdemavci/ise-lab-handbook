# 5 Haftalık Uygulamalı Lab Paketi / 5-Week Hands-On Lab Pack

> **Kaynak / Source:** *Agent Destekli SDLC — Mühendislik Muhakemesi ve Güvence Kılavuzu (s. 5, 7, 8, 9, 10, 13–14)*  
> **Değerlendirme Rubriği / Grading Rubric:** [Türkçe Rubrik](../rubric/competency-rubric-tr.md) · [English Rubric](../rubric/competency-rubric-en.md)  
> **Başlangıç Şablonu / Template Repo:** [`cigdemavci/ise-project-template`](https://github.com/cigdemavci/ise-project-template)

Bu klasör, kılavuzun 1–5. bölümlerindeki uygulamalı alıştırmaları TOBB ETÜ Bilgisayar Mühendisliği ders ve araştırma laboratuvarlarında doğrudan uygulanabilecek **5 haftalık hazır ödev/lab modülüne** dönüştürür.

| Hafta | Modül | Kılavuz Bölümü | Temel Kazanım | Dosya |
| :---: | :--- | :---: | :--- | :--- |
| **1** | **Dolaylı Prompt Injection & `.env` İzolasyonu** | Bölüm 1 (s. 5) | Güvenilmeyen dış girdinin veri-talimat sınırını nasıl kırdığını gözlemleme ve sandbox/hook engellemesi | [lab-01-prompt-injection.md](lab-01-prompt-injection.md) |
| **2** | **Test Manipülasyonu & Bağlayıcı CI Kilidi** | Bölüm 2 (s. 7) | ImpossibleBench tarzı test gevşetmeyi (ve `sed -i` atlatmasını) CI test-diff kilidiyle yakalama | [lab-02-test-manipulation.md](lab-02-test-manipulation.md) |
| **3** | **Anlama Borcu (Comprehension Debt) & Kör Spec Testi** | Bölüm 3 (s. 8) | Kodu görmemiş bir akranın yalnızca `AGENTS.md` + Spec ile modülü açıklayabilme testi | [lab-03-comprehension-debt.md](lab-03-comprehension-debt.md) |
| **4** | **Stokastik Güvenilirlik (`pass@1` vs `pass^5`) & ADR Trade-off** | Bölüm 4 (s. 9) | 10 görev × 5 tekrar çalıştırarak varyans ölçme ve `pass^5` regresyon kapısı kurma | [lab-04-pass-k-eval.md](lab-04-pass-k-eval.md) |
| **5** | **Agent'sız Debug Tatbikatı & Yönetişim Denetimi** | Bölüm 5 (s. 10) | Beceri körelmesine karşı agent'sız hata ayıklama + PII maskeleme ve lisans taraması | [lab-05-agentless-debug-and-governance.md](lab-05-agentless-debug-and-governance.md) |

### Ek atölye

[Video Tracking Workshop](video-tracking-workshop.md) sentetik video takibini, mimari değişiklik yönetimini ve PR kanıtını bir araya getirir.

### Eğitmen / Asistan İçin Hızlı Kullanım Notu
- 📘 **[Asistan Rehberi](ta-guide.md):** Lab bazında beklenen çıktılar, sık hatalar ve savunma sorularının cevap anahtarı (öğrencilerle paylaşmayın).
- 🧪 **[Pilot Kiti](../docs/pilot/pilot-protocol.md):** İlk uygulama için protokol, onam/KVKK notları, veri şablonu ve anket.
- Her öğrenci kendi `ise-project-template` kopyasında her hafta için ayrı bir dal (`lab/week-01` … `lab/week-05`) açıp PR gönderir.
- Her PR sonunda **3–5 dakikalık agent'sız sözlü savunma** yapılır ve [Bölüm 8 Davranışsal Yetkinlik Rubriği](../rubric/competency-rubric-tr.md) ile puanlanır.
