# hesaplayici.py
# Oyun Tasarımcısı için "Düşmanı Ne Kadar Sürede Yeneriz?" hesaplayıcısı.
# Karakterin saldırı değerlerini ve düşmanın can/zırh değerlerini alır;
# zırh sonrası vuruş hasarını, saniyedeki ortalama hasarı (DPS),
# düşmanı yenme süresini (TTK) ve gereken vuruş sayısını hesaplar.

# math modülü: ceil() fonksiyonu ile bir sayıyı yukarı yuvarlamak için.
import math

# Tasarım hedefimiz: sıradan bir düşman en fazla 10 saniyede yenilebilmeli.
# Bu değeri tek bir yerde tutuyoruz; denge değişirse sadece burayı değiştiririz.
HEDEF_SURE = 10.0  # float (saniye)

print("=== Düşmanı Yenme Süresi Hesaplayıcısı ===")

# --- 1. GİRDİLER ---
# input() her zaman metin (str) döndürür; karakter adı metin olarak kalır.
karakter_adi = input("Karakterin adı: ").strip()

# Saldırı gücü tam sayıdır (ör. 60); int() metni tam sayıya çevirir.
saldiri_gucu = int(input("Saldırı gücü (vuruş başına hasar): "))

# Saldırı hızı ondalıklı olabilir (ör. 1.5 saldırı/saniye); float() kullanıyoruz.
saldiri_hizi = float(input("Saldırı hızı (saniyedeki saldırı sayısı): "))

# Kritik vuruş şansı yüzde olarak girilir (ör. 25 → %25).
kritik_sans = float(input("Kritik vuruş şansı (%): "))

# Düşmanın canı ve zırhı tam sayıdır.
dusman_can = int(input("Düşmanın canı: "))
dusman_zirh = int(input("Düşmanın zırhı: "))

# --- 2. GİRDİ KONTROLÜ ---
# Karşılaştırma operatörleri (<=, <, >) ve "or" ile geçersiz değerleri yakalıyoruz.
# Sonuç True/False olan bir bool değişkende tutulur.
girdi_gecersiz = (saldiri_gucu <= 0 or saldiri_hizi <= 0 or dusman_can <= 0
                  or dusman_zirh < 0 or kritik_sans < 0 or kritik_sans > 100)

if girdi_gecersiz:
    # Sıfır hasar ya da sıfır hız olursa düşman hiç ölmez; sıfıra bölme hatası da oluşurdu.
    print("Hata: Güç, hız ve can 0'dan büyük; zırh negatif olmamalı; kritik şans 0-100 arasında olmalı.")
else:
    # --- 3. HESAPLAMA ---
    # Zırh formülü: hasar çarpanı = 100 / (100 + zırh).
    # Zırh 0 ise çarpan 1 (tam hasar), zırh 100 ise çarpan 0.5 (yarı hasar).
    vurus_hasari = saldiri_gucu * 100 / (100 + dusman_zirh)  # float

    # Kritik vuruş 2 kat hasar verir. Ortalama (beklenen) hasar:
    # normal hasar × (1 + kritik olasılığı). Yüzdeyi 100'e bölerek olasılığa çeviriyoruz.
    ortalama_hasar = vurus_hasari * (1 + kritik_sans / 100)

    # DPS = vuruş başına ortalama hasar × saniyedeki vuruş sayısı.
    dps = ortalama_hasar * saldiri_hizi

    # Yenme süresi (TTK, time to kill) = düşmanın canı / DPS.
    yenme_suresi = dusman_can / dps

    # Hiç kritik gelmezse kaç vuruş gerekir? Kesirli vuruş olmaz;
    # 3,3 vuruş aslında 4 vuruş demektir, bu yüzden YUKARI yuvarlıyoruz.
    vurus_sayisi = math.ceil(dusman_can / vurus_hasari)  # int

    # Düşman tasarım hedefinden uzun sürüyorsa "zor" kabul edilir (bool).
    zor_dusman = yenme_suresi > HEDEF_SURE

    # --- 4. ÇIKTI ---
    # f-string içinde :.1f ve :.2f virgülden sonra kaç basamak gösterileceğini belirler.
    print(f"\n{karakter_adi} için sonuçlar:")
    print(f"  Zırh sonrası vuruş hasarı : {vurus_hasari:.1f}")
    print(f"  Ortalama hasar (kritikli) : {ortalama_hasar:.1f}")
    print(f"  Saniyedeki hasar (DPS)    : {dps:.1f}")
    print(f"  Düşmanı yenme süresi      : {yenme_suresi:.2f} saniye")
    print(f"  Kritiksiz gereken vuruş   : {vurus_sayisi}")
    print(f"  Zor düşman mı? (> {HEDEF_SURE:.0f} sn)  : {zor_dusman}")

    if zor_dusman:
        print("  Öneri: Düşmanın canını/zırhını azaltın ya da oyuncuya daha güçlü bir silah verin.")
    else:
        print("  Denge uygun: Düşman hedef süre içinde yenilebiliyor.")
