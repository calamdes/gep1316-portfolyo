# Ödev 1 – Playtest Hata Raporlarını Önceliklendirme

**Konu:** Günlük hayattan bir problemin algoritması ve akış şeması.

Oyun stüdyosunda QA test uzmanı olarak her playtest sonrası gelen hata raporlarını önceliklendiren bir algoritma tasarladım.

- **Girdi:** Rapor listesi (açıklama, kategori, bildiren oyuncu sayısı, tekrarlanabilirlik)
- **İşlem:** Açıklaması boş raporları ayıkla. Kalan raporlara aşağıdaki kurallarla P1–P4 önceliği ata. Listeyi önceliğe, eşitlikte oyuncu sayısına göre sırala.
- **Çıktı:** Önceliklendirilmiş hata listesi; kritik hata varsa ekibe acil uyarı

| Öncelik | Kural |
|---|---|
| P1 – Kritik | Kategori Çökme veya İlerleme engeli |
| P2 – Yüksek | P1 değil ve en az 3 oyuncu bildirmiş |
| P3 – Normal | Yukarıdakiler değil ama tekrarlanabilir |
| P4 – Düşük | Diğer tüm raporlar |

## Akış Şeması

![Hata raporu önceliklendirme algoritmasının akış şeması](akis-semasi.png)

Ödevin tam metni (sözde kod ve açıklamalar), MS Teams'e teslim edilen `GEP1316_Odev1_MuhammedMustafaKoyuncu` belgesindedir.
