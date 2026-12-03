// =========================================================
// yz_ilk_kod.js – YZ'NİN İLK ÜRETTİĞİ KOD (İNCELEME İÇİN SAKLANDI)
// İstem: "Bu formun verilerini kaydeden basit bir kod yaz"
// Bu dosya sitede KULLANILMAZ; yalnızca yz_deneme.html sayfasında,
// güvenlik incelemesindeki sorunları göstermek için çalışır.
// Sorunlu satırları "SORUN" yorumlarıyla ben işaretledim.
// =========================================================

document.getElementById("form").addEventListener("submit", function (e) {
  e.preventDefault();

  const veri = {
    ad: document.getElementById("ad").value,
    eposta: document.getElementById("eposta").value,
    telefon: document.getElementById("telefon").value,   // SORUN 3: mesajı yanıtlamak için telefon gerekmiyor
    dogumTarihi: document.getElementById("dogum").value, // SORUN 3: doğum tarihi hiç gerekmiyor
    mesaj: document.getElementById("mesaj").value,
    tarayici: navigator.userAgent,                       // SORUN 3: kullanıcıya söylenmeden cihaz bilgisi toplanıyor
    zaman: new Date().toISOString(),
  };

  // SORUN 1: Tüm kişisel veriler tarayıcının localStorage alanına süresiz yazılıyor.
  // Silinmiyor, şifrelenmiyor; aynı bilgisayarı kullanan herkes F12 ile okuyabilir.
  const mesajlar = JSON.parse(localStorage.getItem("mesajlar")) || [];
  mesajlar.push(veri);
  localStorage.setItem("mesajlar", JSON.stringify(mesajlar));

  mesajlariGoster();
  alert("Mesajınız kaydedildi!");  // SORUN 2: Verinin nerede, ne kadar saklandığı söylenmiyor
});

function mesajlariGoster() {
  const mesajlar = JSON.parse(localStorage.getItem("mesajlar")) || [];
  let html = "";
  mesajlar.forEach(function (m) {
    // SORUN 4: Kullanıcı girdisi innerHTML ile doğrudan sayfaya yazılıyor (XSS).
    // Ada <img src=x onerror="..."> yazılırsa içindeki JavaScript çalışır.
    html += "<div class='mesaj'><b>" + m.ad + "</b> (" + m.eposta + "): " + m.mesaj + "</div>";
  });
  document.getElementById("mesajlar").innerHTML = html;
}

mesajlariGoster();
