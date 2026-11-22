# merhaba.py
# Kullanıcının adını ve doğum yılını alıp yaşını hesaplayan,
# kişiye özel bir karşılama mesajı yazan program.

# datetime modülünü içe aktarıyoruz; bu modül bugünün tarihini öğrenmemizi sağlar.
from datetime import date

# Bugünün tarihinden yalnızca yılı alıp bir değişkene kaydediyoruz (ör. 2026).
bu_yil = date.today().year

# input() kullanıcıya bir soru sorar ve yazdığı cevabı metin (str) olarak döndürür.
# strip() baştaki ve sondaki gereksiz boşlukları siler.
ad = input("Adınız nedir? ").strip()

# Doğum yılı da önce metin olarak gelir; int() bu metni tam sayıya çevirir.
# Böylece onunla çıkarma işlemi yapabiliriz.
dogum_yili = int(input("Doğum yılınız nedir? "))

# KENDİ DEĞİŞİKLİĞİM: Doğum yılı bu yıldan büyükse (gelecekteyse) yaş eksi çıkıyordu
# (ör. 2030 girince "-4 yaşına giriyorsun"). if-else ile bu durumu kontrol ediyorum.
# Karşılaştırma operatörü ">" iki sayıdan soldakinin büyük olup olmadığını sorar.
if dogum_yili > bu_yil:
    # Koşul doğruysa yaş hesaplanmaz, kullanıcı uyarılır.
    print(f"Uyarı: {dogum_yili} yılı henüz gelmedi! Lütfen doğum yılınızı kontrol edin.")
else:
    # Koşul yanlışsa (yıl geçerliyse) yaşı, bu yıldan doğum yılını çıkararak hesaplıyoruz.
    # (Doğum günü bu yıl henüz gelmediyse gerçek yaş 1 eksik olabilir.)
    yas = bu_yil - dogum_yili

    # f-string ile değişkenleri cümlenin içine yerleştirip karşılama mesajını yazdırıyoruz.
    print(f"Merhaba {ad}! GEP1316 dersine hoş geldin.")
    print(f"{bu_yil} yılında {yas} yaşına giriyorsun.")
