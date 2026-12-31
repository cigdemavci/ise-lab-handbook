# Video tracker ve ajan destekli geliştirme sisteminin yazılım mimarileri

[English](video-tracker-system-architectures.en.md)

İlk sistem video karelerini işler. İkinci sistem ise takip yazılımının bir sürümünde değişiklik önerir, uygular ve doğrular. İki mimarinin kesiştiği yer aday kod sürümü, gereksinim ve test kanıtıdır.

## 1. Çalışan takip yazılımı

![tracker UML](uml/tracker-architecture/tracker.tr.png)

[PlantUML](uml/tracker-architecture/tracker.tr.puml)

Bileşenler Python kodundaki mantıksal sorumlulukları gösterir. Demo her kareyi `TrackingFacade.process` üzerinden verir. Cephe önce tespiti çalıştırır, sonra tespitleri `Tracker.update` çağrısına geçirir. Olay aboneleri takip güncellemelerini alır.

| Örüntü | Tasarımdaki karar | Testte incelenecek kanıt |
|---|---|---|
| Strategy | Canny/Sobel seçimi değişebilir; tracker nesnesi korunur. | `test_p1_003_switch_preserves_tracks` |
| Flyweight | DescriptorPool aynı tür için tanımlayıcıyı paylaşır. | `test_p2_001_flyweight_identity` |
| Observer | EventBus aboneleri takipçiden ayırır. | `test_p3_002_unsubscribe_stops_delivery` |

[tracking.py](../labs/video-tracking/src/tracking.py) · [test_tracking.py](../labs/video-tracking/tests/test_tracking.py)

## 2. Dıştaki geliştirme ve güvence sistemi

![engineering UML](uml/tracker-architecture/engineering.tr.png)

[PlantUML](uml/tracker-architecture/engineering.tr.puml)

Vaka çalışmasının önerdiği mimaride bir insan gereksinimi ve kilitli test temelini onaylar. Mimarın tasarımını devralan geliştirici bir aday sürüm üretir. CI testleri çalıştırır; bağımsız inceleyici aynı sürümü ve kanıtları değerlendirir. Son kabul insana aittir.

| Mimari ilişki | Katalog eşlemesi |
|---|---|
| Bütün geliştirme sistemi | [AP-15](patterns/AP-15.md) Human-Governed Engineering Workflow |
| Mimardan geliştiriciye sözleşmeli görev devri | [DP-09](patterns/DP-09.md) Handoff |
| İnsan tasarım onayı | [DP-20](patterns/DP-20.md) Human-in-the-Loop |
| Sabit SHA üzerinde bağımsız inceleme | [DP-21](patterns/DP-21.md) Independent Verification |
| Zorunlu kanıta dayanan kabul kararı | [DP-23](patterns/DP-23.md) Evidence-Based Acceptance |

**İki görünümü birlikte okuyun.** Workshop’taki abonelik örneğinde Observer davranışı, abonelik kaldırıldıktan sonra olay sayısının artmamasıyla kontrol edilir. Dış sistem bu testi belirli bir SHA üzerinde çalıştırıp sonucu inceleyiciye sunabilir. Test yalnızca bu davranışı destekler. Vaka çalışmasındaki TRACK-001 örtülme sonrası yeniden tanıma önerisi için ayrıca o gereksinime özgü test gerekir.

[Workshop](../labs/video-tracking-workshop.md) · [Vaka çalışması](multi-agent-sdlc-case-study.md)
