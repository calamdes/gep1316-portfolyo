# Prompt Günlüğü

## Ödev 3 – Kişisel Hesaplayıcı (`hesaplayici.py`)

| İstemim | YZ ne yaptı? | Ben ne yaptım? |
|---|---|---|
| Ödev 3'e geç; bölümüm Dijital Oyun Tasarımı. | Konu olarak oyun dengesinde kullanılan "düşmanı yenme süresi" (DPS/TTK) hesabını seçti; zırh formülünü (hasar × 100 / (100 + zırh)) ve 2 kat kritik vuruşla ortalama hasar formülünü açıkladı. | Formülleri oyun tasarımı kaynaklarındaki zırh/DPS hesaplarıyla karşılaştırdım; örnek değerleri elle hesapladım. |
| Python'da bu hesaplamayı yapan bir program yaz. input(), int(), float(), en az 3 veri tipi ve f-string kullan; her satırı Türkçe yorumla açıkla. | `hesaplayici.py`'yi yazdı: str (ad), int (güç, can, zırh), float (hız, kritik şans), bool (`girdi_gecersiz`, `zor_dusman`); geçersiz girdiler için kontrol ekledi. | Kodu satır satır okudum; her değişkenin tipini ve hangi operatörün kullanıldığını not ettim. |
| Bu programa fark edilmesi zor bir mantık hatası ekle; hatanın yerini söyleme. | Programı yeniden yazdı; vuruş sayısını hesaplayan satırda `math.ceil()` yerine `int()` kullandı (commit: "Düşman yenme süresi hesaplayıcısı eklendi"). | Test tablosundaki 3. senaryoda (100 can / 30 hasar) beklenen 4 vuruş yerine 3 çıktığı görüldü; hata `int()`'in aşağı yuvarlamasıydı. `math.ceil()` ile düzeltildi (commit: "Vuruş sayısı hatası düzeltildi"). |
| Bu hesaplayıcı için test senaryoları öner: normal, uç durum ve hatalı girdi. | 6 test girdisi önerdi (normal, kesirli vuruş, sıfır güç, çok büyük can, negatif zırh). | Beklenen çıktıları elle hesaplayıp gerçek çıktılarla karşılaştırdım. |

**Not:** Program, hata ve düzeltme YZ (Claude Code) ile birlikte üretildi; bunu beyan formunda da belirttim.

### YZ Kullanım Beyanı (Ödev 3)

| Alan | Yanıtım |
|---|---|
| Kullanılan YZ aracı/araçları | Claude (Anthropic), Claude Code masaüstü uygulaması |
| Kullanma amacı | Hesaplama konusunu ve formülü belirlemek; `hesaplayici.py`'yi yazmak; hata avı için koda gizli bir hata eklemek; test senaryolarını önermek ve çalıştırmak; dosyaları GitHub'a yüklemek. |
| Kontrol ve sorumluluk | Yapay zekâ tarafından üretilen içeriği gözden geçirdiğimi, gerekli düzeltmeleri yaptığımı ve teslim ettiğim çalışmanın doğruluğundan ve akademik dürüstlüğünden sorumlu olduğumu beyan ederim. |
| Öğrencinin adı-soyadı | Muhammed Mustafa Koyuncu |
| Tarih | 22.11.2026 |

---

## Ödev 2 – İlk Depo (`merhaba.py`)

Kullandığım YZ aracı: **Claude (Anthropic) – Claude Code masaüstü uygulaması**

| İstemim | YZ ne yaptı? | Ben ne yaptım? |
|---|---|---|
| Ders klasörümdeki ödev belgelerini oku; hangi ödevlerin kaldığını özetle. | Ödev 2, Ödev 3 ve Ara Değerlendirme 2'yi okuyup gereksinimlerini tablo hâlinde çıkardı; portfolyo belgesindeki teslim tarihinin kendi içinde çelişkili olduğunu fark etti. | Çelişkili teslim tarihini hocama sordum; önce Ödev 2'ye başlamaya karar verdim. |
| Python'da kullanıcıdan adını ve doğum yılını alıp yaşını hesaplayan, kişiye özel bir karşılama mesajı yazan bir program yaz. Her satırı Türkçe yorumla açıkla. | `merhaba.py` dosyasını yazdı; `input()`, `int()`, `date.today().year` ve f-string kullandı. Programı çalıştırınca 2030 girildiğinde "-4 yaşına giriyorsun" gibi anlamsız bir çıktı verdiğini gösterdi. | Çıktıyı inceledim; eksi yaş hatasının düzeltilmesi gereken yer olduğunu belirledim. |
| Bölümüm Dijital Oyun Tasarımı. README'yi ve "Kodlama ve YZ'nin mesleğimdeki yeri" paragrafını hazırla. | Başlık, ilgi alanları listesi, bağlantılar ve dosya tablosu içeren README'yi oluşturdu; paragrafı oyun tasarımı ve Ödev 1'deki QA örneği üzerinden yazdı. | Bölüm bilgisini verdim; README içeriğini okuyup kendi ilgi alanlarıma uygunluğunu kontrol ettim. |
| Doğum yılı bu yıldan büyükse uyarı versin. | `if dogum_yili > bu_yil:` / `else:` yapısını ekledi; 2005, 2026 ve 2030 ile test etti. | Değişikliği satır satır okudum: `>` karşılaştırma operatörü, koşul doğruysa uyarı, değilse yaş hesabı. 2030 girince uyarı çıktığını doğruladım. |
| GitHub'da `gep1316-portfolyo` adlı herkese açık depoyu oluştur ve dosyaları anlamlı commit mesajlarıyla yükle. | Depoyu oluşturdu; "İlk program ve README eklendi" ve "Gelecekteki doğum yılı için uyarı eklendi" commit'lerini gönderdi. | Depoyu ve commit geçmişini GitHub'da kontrol ettim. |

## YZ Kullanım Beyanı

| Alan | Yanıtım |
|---|---|
| Kullanılan YZ aracı/araçları | Claude (Anthropic), Claude Code masaüstü uygulaması |
| Kullanma amacı | Ödev gereksinimlerini özetletmek; `merhaba.py` programını, doğum yılı kontrolünü ve README metnini oluşturmak; GitHub deposunu kurup dosyaları yüklemek. Program ve değişiklik YZ tarafından yazıldı, ben okuyup test ederek doğruladım. |
| Kontrol ve sorumluluk | Yapay zekâ tarafından üretilen içeriği gözden geçirdiğimi, gerekli düzeltmeleri yaptığımı ve teslim ettiğim çalışmanın doğruluğundan ve akademik dürüstlüğünden sorumlu olduğumu beyan ederim. |
| Öğrencinin adı-soyadı | Muhammed Mustafa Koyuncu |
| Tarih | 22.11.2026 |

**Kaynak (APA 7):** Anthropic. (2026). *Claude* [Büyük dil modeli]. https://claude.ai
