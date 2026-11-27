# kayit_defteri.py
# GEP1316 Kodlama Okuryazarlığı - Ödev 4
# Kafe Sipariş Kayıt Defteri
#
# Her sipariş bir sözlük (dictionary) olarak saklanır:
#   {"urun": "Latte", "tarih": "2026-11-20", "adet": 3, "birim_fiyat": 85.0}
# Tüm siparişler bu sözlüklerden oluşan bir listede tutulur.

from datetime import datetime


# ---------------------------------------------------------------
# Yardımcı fonksiyonlar: kullanıcıdan güvenli şekilde veri almak
# ---------------------------------------------------------------

def tam_sayi_al(mesaj):
    """Kullanıcı pozitif bir tam sayı girene kadar tekrar sorar."""
    while True:
        giris = input(mesaj).strip()
        if giris.isdigit() and int(giris) > 0:
            return int(giris)
        print("  ! Lütfen pozitif bir tam sayı girin (ör. 3).")


def ondalikli_sayi_al(mesaj):
    """Kullanıcı pozitif bir sayı girene kadar tekrar sorar (85 veya 85,5)."""
    while True:
        giris = input(mesaj).strip().replace(",", ".")
        try:
            sayi = float(giris)
            if sayi > 0:
                return sayi
        except ValueError:
            pass
        print("  ! Lütfen pozitif bir sayı girin (ör. 85 veya 85,5).")


def tarih_al(mesaj):
    """YYYY-AA-GG biçiminde geçerli bir tarih girilene kadar tekrar sorar."""
    while True:
        giris = input(mesaj).strip()
        try:
            datetime.strptime(giris, "%Y-%m-%d")
            return giris
        except ValueError:
            print("  ! Tarih YYYY-AA-GG biçiminde olmalı (ör. 2026-11-20).")


# ---------------------------------------------------------------
# Ana fonksiyonlar (ödevde istenen 4 fonksiyon)
# ---------------------------------------------------------------

def kayit_ekle(kayitlar, urun, tarih, adet, birim_fiyat):
    """Listeye yeni bir sipariş kaydı ekler ve eklenen kaydı döndürür.

    Parametreler:
        kayitlar    : sözlüklerden oluşan sipariş listesi
        urun        : ürün adı (str)
        tarih       : sipariş tarihi, "YYYY-AA-GG" (str)
        adet        : satılan adet (int)
        birim_fiyat : bir adedin fiyatı, TL (float)
    """
    kayit = {
        "urun": urun,
        "tarih": tarih,
        "adet": adet,
        "birim_fiyat": birim_fiyat,
    }
    kayitlar.append(kayit)
    return kayit


def kayitlari_listele(kayitlar):
    """Verilen kayıtları tablo halinde ekrana yazar. Yazılan kayıt sayısını döndürür."""
    if len(kayitlar) == 0:
        print("  (Gösterilecek kayıt yok.)")
        return 0

    print(f"  {'No':<4}{'Ürün':<16}{'Tarih':<13}{'Adet':>5}{'Fiyat':>10}{'Tutar':>11}")
    print("  " + "-" * 59)
    for sira, kayit in enumerate(kayitlar, start=1):
        tutar = kayit["adet"] * kayit["birim_fiyat"]
        print(f"  {sira:<4}{kayit['urun']:<16}{kayit['tarih']:<13}"
              f"{kayit['adet']:>5}{kayit['birim_fiyat']:>10.2f}{tutar:>11.2f}")
    return len(kayitlar)


def tarihten_sonrakileri_bul(kayitlar, baslangic_tarihi):
    """Belirtilen tarihte veya sonrasında verilmiş siparişleri yeni bir liste olarak döndürür.

    Tarihler "YYYY-AA-GG" biçiminde olduğu için metin olarak karşılaştırılabilir.
    """
    sonuc = []
    for kayit in kayitlar:
        if kayit["tarih"] >= baslangic_tarihi:
            sonuc.append(kayit)
    return sonuc


def urune_gore_ara(kayitlar, aranan):
    """Ürün adında aranan kelime geçen siparişleri döndürür (büyük/küçük harf duyarsız)."""
    aranan = aranan.lower()
    return [kayit for kayit in kayitlar if aranan in kayit["urun"].lower()]


def ozet_hesapla(kayitlar):
    """Toplam adet, toplam ciro, sipariş başına ortalama tutar ve
    en çok satılan ürünü hesaplayıp bir sözlük olarak döndürür."""
    if len(kayitlar) == 0:
        return None

    toplam_adet = 0
    toplam_ciro = 0.0
    urun_adetleri = {}          # ör. {"Latte": 5, "Çay": 12}

    for kayit in kayitlar:
        toplam_adet += kayit["adet"]
        toplam_ciro += kayit["adet"] * kayit["birim_fiyat"]
        urun = kayit["urun"]
        urun_adetleri[urun] = urun_adetleri.get(urun, 0) + kayit["adet"]

    en_cok_satan = max(urun_adetleri, key=urun_adetleri.get)

    return {
        "siparis_sayisi": len(kayitlar),
        "toplam_adet": toplam_adet,
        "toplam_ciro": toplam_ciro,
        "ortalama_tutar": toplam_ciro / len(kayitlar),
        "en_cok_satan": en_cok_satan,
        "en_cok_satan_adet": urun_adetleri[en_cok_satan],
    }


# ---------------------------------------------------------------
# Menü
# ---------------------------------------------------------------

def menuyu_goster():
    print()
    print("=========== KAFE SİPARİŞ DEFTERİ ===========")
    print("  1) Yeni sipariş ekle")
    print("  2) Tüm siparişleri listele")
    print("  3) Bir tarihten sonraki siparişleri göster")
    print("  4) Ürün adına göre ara")
    print("  5) Özet (toplam, ortalama, en çok satan)")
    print("  0) Çıkış")
    print("============================================")


def main():
    # Program boş başlamasın diye birkaç örnek kayıt
    siparisler = []
    kayit_ekle(siparisler, "Latte", "2026-11-18", 4, 85.0)
    kayit_ekle(siparisler, "Çay", "2026-11-19", 12, 20.0)
    kayit_ekle(siparisler, "Cheesecake", "2026-11-21", 3, 140.0)

    devam = True
    while devam:
        menuyu_goster()
        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            urun = input("Ürün adı: ").strip()
            if urun == "":
                print("  ! Ürün adı boş olamaz.")
                continue
            tarih = tarih_al("Tarih (YYYY-AA-GG): ")
            adet = tam_sayi_al("Adet: ")
            fiyat = ondalikli_sayi_al("Birim fiyat (TL): ")
            yeni = kayit_ekle(siparisler, urun, tarih, adet, fiyat)
            print(f"  + Eklendi: {yeni['urun']} x{yeni['adet']} ({yeni['tarih']})")

        elif secim == "2":
            print("\n--- Tüm Siparişler ---")
            kayitlari_listele(siparisler)

        elif secim == "3":
            tarih = tarih_al("Başlangıç tarihi (YYYY-AA-GG): ")
            sonuc = tarihten_sonrakileri_bul(siparisler, tarih)
            print(f"\n--- {tarih} ve sonrası: {len(sonuc)} sipariş ---")
            kayitlari_listele(sonuc)

        elif secim == "4":
            aranan = input("Aranacak ürün: ").strip()
            sonuc = urune_gore_ara(siparisler, aranan)
            print(f"\n--- '{aranan}' için {len(sonuc)} sonuç ---")
            kayitlari_listele(sonuc)

        elif secim == "5":
            ozet = ozet_hesapla(siparisler)
            if ozet is None:
                print("  (Henüz sipariş yok.)")
            else:
                print("\n--- Özet ---")
                print(f"  Sipariş sayısı         : {ozet['siparis_sayisi']}")
                print(f"  Toplam satılan adet    : {ozet['toplam_adet']}")
                print(f"  Toplam ciro            : {ozet['toplam_ciro']:.2f} TL")
                print(f"  Sipariş başına ortalama: {ozet['ortalama_tutar']:.2f} TL")
                print(f"  En çok satan ürün      : {ozet['en_cok_satan']} "
                      f"({ozet['en_cok_satan_adet']} adet)")

        elif secim == "0":
            print("Güle güle! Program kapatıldı.")
            devam = False

        else:
            # Menüde olmayan seçenekte program çökmez, uyarı verip menüye döner
            print(f"  ! '{secim}' geçerli bir seçenek değil. Lütfen 0-5 arası bir sayı girin.")


if __name__ == "__main__":
    main()
