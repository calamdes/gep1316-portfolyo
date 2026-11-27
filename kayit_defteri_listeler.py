# kayit_defteri_listeler.py
# KARŞILAŞTIRMA SÜRÜMÜ: Aynı uygulama, sözlük KULLANMADAN yalnızca listelerle.
# Her sipariş bir listedir: [urun, tarih, adet, birim_fiyat]
#   kayit[0] -> ürün, kayit[1] -> tarih, kayit[2] -> adet, kayit[3] -> birim fiyat
# (Tasarım kararı yazısındaki karşılaştırma için YZ'ye yazdırılmıştır.)

from datetime import datetime


def tam_sayi_al(mesaj):
    while True:
        giris = input(mesaj).strip()
        if giris.isdigit() and int(giris) > 0:
            return int(giris)
        print("  ! Lütfen pozitif bir tam sayı girin.")


def ondalikli_sayi_al(mesaj):
    while True:
        giris = input(mesaj).strip().replace(",", ".")
        try:
            sayi = float(giris)
            if sayi > 0:
                return sayi
        except ValueError:
            pass
        print("  ! Lütfen pozitif bir sayı girin.")


def tarih_al(mesaj):
    while True:
        giris = input(mesaj).strip()
        try:
            datetime.strptime(giris, "%Y-%m-%d")
            return giris
        except ValueError:
            print("  ! Tarih YYYY-AA-GG biçiminde olmalı.")


def kayit_ekle(kayitlar, urun, tarih, adet, birim_fiyat):
    kayit = [urun, tarih, adet, birim_fiyat]
    kayitlar.append(kayit)
    return kayit


def kayitlari_listele(kayitlar):
    if len(kayitlar) == 0:
        print("  (Gösterilecek kayıt yok.)")
        return 0
    print(f"  {'No':<4}{'Ürün':<16}{'Tarih':<13}{'Adet':>5}{'Fiyat':>10}{'Tutar':>11}")
    print("  " + "-" * 59)
    for sira, kayit in enumerate(kayitlar, start=1):
        tutar = kayit[2] * kayit[3]
        print(f"  {sira:<4}{kayit[0]:<16}{kayit[1]:<13}"
              f"{kayit[2]:>5}{kayit[3]:>10.2f}{tutar:>11.2f}")
    return len(kayitlar)


def tarihten_sonrakileri_bul(kayitlar, baslangic_tarihi):
    sonuc = []
    for kayit in kayitlar:
        if kayit[1] >= baslangic_tarihi:
            sonuc.append(kayit)
    return sonuc


def urune_gore_ara(kayitlar, aranan):
    aranan = aranan.lower()
    return [kayit for kayit in kayitlar if aranan in kayit[0].lower()]


def ozet_hesapla(kayitlar):
    # Sözlük kullanmadığımız için sonuç da bir liste:
    # [siparis_sayisi, toplam_adet, toplam_ciro, ortalama, en_cok_satan, en_cok_adet]
    if len(kayitlar) == 0:
        return None
    toplam_adet = 0
    toplam_ciro = 0.0
    urun_adlari = []        # ürün sayımı için iki paralel liste
    urun_adetleri = []
    for kayit in kayitlar:
        toplam_adet += kayit[2]
        toplam_ciro += kayit[2] * kayit[3]
        if kayit[0] in urun_adlari:
            i = urun_adlari.index(kayit[0])
            urun_adetleri[i] += kayit[2]
        else:
            urun_adlari.append(kayit[0])
            urun_adetleri.append(kayit[2])
    en_buyuk = max(urun_adetleri)
    en_cok_satan = urun_adlari[urun_adetleri.index(en_buyuk)]
    return [len(kayitlar), toplam_adet, toplam_ciro,
            toplam_ciro / len(kayitlar), en_cok_satan, en_buyuk]


def menuyu_goster():
    print()
    print("=========== KAFE SİPARİŞ DEFTERİ (liste sürümü) ===========")
    print("  1) Yeni sipariş ekle")
    print("  2) Tüm siparişleri listele")
    print("  3) Bir tarihten sonraki siparişleri göster")
    print("  4) Ürün adına göre ara")
    print("  5) Özet")
    print("  0) Çıkış")


def main():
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
            print(f"  + Eklendi: {yeni[0]} x{yeni[2]} ({yeni[1]})")
        elif secim == "2":
            kayitlari_listele(siparisler)
        elif secim == "3":
            tarih = tarih_al("Başlangıç tarihi (YYYY-AA-GG): ")
            kayitlari_listele(tarihten_sonrakileri_bul(siparisler, tarih))
        elif secim == "4":
            aranan = input("Aranacak ürün: ").strip()
            kayitlari_listele(urune_gore_ara(siparisler, aranan))
        elif secim == "5":
            ozet = ozet_hesapla(siparisler)
            if ozet is None:
                print("  (Henüz sipariş yok.)")
            else:
                print(f"  Sipariş sayısı: {ozet[0]}")
                print(f"  Toplam adet   : {ozet[1]}")
                print(f"  Toplam ciro   : {ozet[2]:.2f} TL")
                print(f"  Ortalama      : {ozet[3]:.2f} TL")
                print(f"  En çok satan  : {ozet[4]} ({ozet[5]} adet)")
        elif secim == "0":
            print("Güle güle!")
            devam = False
        else:
            print(f"  ! '{secim}' geçerli bir seçenek değil.")


if __name__ == "__main__":
    main()
