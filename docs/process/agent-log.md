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
