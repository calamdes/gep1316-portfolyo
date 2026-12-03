// =========================================================
// script.js – Dijital kartvizit etkileşimleri (Ödev 6)
//   (a) Karanlık / aydınlık mod düğmesi
//   (b) Gönderimden önce form doğrulama
//   (c) Öğrenme listesi (yapılacaklar listesi)
// Güvenlik kuralım: kullanıcının yazdığı hiçbir şey innerHTML ile
// sayfaya eklenmez; her zaman textContent kullanılır (XSS'e karşı).
// =========================================================


// ---------- (a) KARANLIK / AYDINLIK MOD ----------

const temaDugmesi = document.getElementById("tema-dugmesi");

// Verilen temayı (açık ya da koyu) sayfaya uygular ve düğmenin yazısını
// bir sonraki seçeneği gösterecek şekilde değiştirir.
function temaUygula(tema) {
  if (tema === "dark") {
    document.documentElement.setAttribute("data-theme", "dark");
    temaDugmesi.textContent = "☀ Aydınlık mod";
    temaDugmesi.setAttribute("aria-pressed", "true");
  } else {
    document.documentElement.removeAttribute("data-theme");
    temaDugmesi.textContent = "☾ Karanlık mod";
    temaDugmesi.setAttribute("aria-pressed", "false");
  }
}

// Sayfa açılınca daha önce seçilen tema varsa onu kullanırım. Tarayıcıda
// yalnızca "dark" ya da "light" kelimesi saklanır, kişisel veri saklanmaz.
let kayitliTema = null;
try {
  kayitliTema = localStorage.getItem("tema");
} catch (hata) {
  // Gizli sekmede localStorage kapalı olabilir; o zaman açık temayla devam edilir.
}
temaUygula(kayitliTema === "dark" ? "dark" : "light");

temaDugmesi.addEventListener("click", function () {
  const suAnKoyuMu = document.documentElement.getAttribute("data-theme") === "dark";
  const yeniTema = suAnKoyuMu ? "light" : "dark";
  temaUygula(yeniTema);
  try {
    localStorage.setItem("tema", yeniTema);
  } catch (hata) {
    // Kaydedilemezse tema yine değişir, sadece bir sonraki ziyarette hatırlanmaz.
  }
});


// ---------- (b) FORM DOĞRULAMA ----------

const iletisimFormu = document.getElementById("iletisim-formu");
const formSonuc = document.getElementById("form-sonuc");

// E-postada boşluk olmamasını, bir @ işareti, ondan sonra bir nokta ve
// en az iki harflik bir uzantı (.com, .tr gibi) olmasını kontrol eder.
function epostaGecerliMi(metin) {
  const desen = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  return desen.test(metin);
}

// Bir alanın değerine bakıp sorun varsa kullanıcıya ne yapması gerektiğini
// söyleyen mesajı, sorun yoksa boş metni döndürür.
function alaniKontrolEt(alan) {
  const deger = alan.value.trim();
  if (alan.id === "ad") {
    if (deger === "") return "Lütfen adınızı yazın.";
    if (deger.length < 2) return "Adınız en az 2 harf olmalı.";
  }
  if (alan.id === "eposta") {
    if (deger === "") return "Lütfen e-posta adresinizi yazın.";
    if (!epostaGecerliMi(deger)) {
      return "E-posta eksik görünüyor. Örnek biçim: ad@ornek.com";
    }
  }
  if (alan.id === "mesaj") {
    if (deger === "") return "Lütfen mesajınızı yazın.";
    if (deger.length < 10) return "Mesajınız en az 10 karakter olmalı; biraz daha ayrıntı ekleyin.";
  }
  return "";
}

// Mesajı alanın altındaki kutuya yazar ve alanı hatalı/doğru olarak işaretler.
// aria-invalid sayesinde ekran okuyucu da alanın hatalı olduğunu söyler.
function hataGoster(alan, mesaj) {
  const kutu = document.getElementById(alan.id + "-hata");
  kutu.textContent = mesaj;
  if (mesaj === "") {
    alan.removeAttribute("aria-invalid");
  } else {
    alan.setAttribute("aria-invalid", "true");
  }
}

const formAlanlari = [
  document.getElementById("ad"),
  document.getElementById("eposta"),
  document.getElementById("mesaj"),
];

// Kullanıcı bir alandan çıkınca (blur) o alanı hemen kontrol ederim,
// böylece hatayı formun sonuna gelmeden görür.
formAlanlari.forEach(function (alan) {
  alan.addEventListener("blur", function () {
    if (alan.value !== "") hataGoster(alan, alaniKontrolEt(alan));
  });
});

iletisimFormu.addEventListener("submit", function (olay) {
  olay.preventDefault();               // sayfanın yenilenmesini engeller
  formSonuc.textContent = "";

  let ilkHataliAlan = null;
  formAlanlari.forEach(function (alan) {
    const mesaj = alaniKontrolEt(alan);
    hataGoster(alan, mesaj);
    if (mesaj !== "" && ilkHataliAlan === null) ilkHataliAlan = alan;
  });

  if (ilkHataliAlan !== null) {
    ilkHataliAlan.focus();             // imleç ilk hatalı alana gider
    return;
  }

  // Veriler hiçbir yere gönderilmez ve saklanmaz (bkz. aydınlatma metni).
  // Ad, textContent ile yazıldığı için içine HTML kodu yazılsa bile çalışmaz.
  const ad = document.getElementById("ad").value.trim();
  formSonuc.textContent = "Teşekkürler " + ad + ", mesajınız alındı. Form temizlendi.";
  iletisimFormu.reset();
});


// ---------- (c) ÖĞRENME LİSTESİ ----------

const listeFormu = document.getElementById("liste-formu");
const yeniHedefAlani = document.getElementById("yeni-hedef");
const listeHata = document.getElementById("liste-hata");
const hedefListesi = document.getElementById("hedef-listesi");
const listeSayac = document.getElementById("liste-sayac");
let hedefNumarasi = 0;                 // her hedefin kutusuna farklı bir id vermek için

// Listede kaç hedef olduğunu ve kaçının işaretlendiğini sayıp sayacın
// yazısını günceller; liste boşsa kullanıcıyı ilk hedefi eklemeye çağırır.
function sayaciGuncelle() {
  const toplam = hedefListesi.children.length;
  const biten = hedefListesi.querySelectorAll("li.tamam").length;
  if (toplam === 0) {
    listeSayac.textContent = "Listeniz boş. İlk hedefinizi ekleyin.";
  } else {
    listeSayac.textContent = toplam + " hedeften " + biten + " tanesi tamamlandı.";
  }
}

// Yeni bir hedef satırı (onay kutusu, yazı ve Sil düğmesi) oluşturup listeye ekler.
// Kullanıcının yazdığı metin textContent ile konur, HTML olarak çalıştırılmaz.
function hedefEkle(metin) {
  hedefNumarasi = hedefNumarasi + 1;
  const satir = document.createElement("li");

  const kutu = document.createElement("input");
  kutu.type = "checkbox";
  kutu.id = "hedef-" + hedefNumarasi;

  const etiket = document.createElement("label");
  etiket.htmlFor = kutu.id;
  etiket.textContent = metin;

  const silDugmesi = document.createElement("button");
  silDugmesi.type = "button";
  silDugmesi.className = "sil";
  silDugmesi.textContent = "Sil";
  silDugmesi.setAttribute("aria-label", "Sil: " + metin);

  kutu.addEventListener("change", function () {
    if (kutu.checked) {
      satir.classList.add("tamam");
    } else {
      satir.classList.remove("tamam");
    }
    sayaciGuncelle();
  });

  silDugmesi.addEventListener("click", function () {
    satir.remove();
    sayaciGuncelle();
    yeniHedefAlani.focus();            // silinen düğme kaybolunca odak boşta kalmasın
  });

  satir.append(kutu, etiket, silDugmesi);
  hedefListesi.append(satir);
  sayaciGuncelle();
}

listeFormu.addEventListener("submit", function (olay) {
  olay.preventDefault();
  const metin = yeniHedefAlani.value.trim();
  if (metin === "") {
    listeHata.textContent = "Boş hedef eklenemez. Bir konu yazıp Ekle'ye basın.";
    yeniHedefAlani.setAttribute("aria-invalid", "true");
    return;
  }
  if (hedefListesi.children.length >= 10) {
    listeHata.textContent = "En fazla 10 hedef ekleyebilirsiniz. Önce birini silin.";
    return;
  }
  listeHata.textContent = "";
  yeniHedefAlani.removeAttribute("aria-invalid");
  hedefEkle(metin);
  yeniHedefAlani.value = "";
});

// Sayfa açılırken listede örnek olarak iki hedef bulunur.
hedefEkle("Flexbox Froggy'yi bitirmek");
hedefEkle("Godot'ta basit bir platform oyunu prototipi");
