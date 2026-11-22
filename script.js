// =========================================================
// script.js – Tüm sayfaların ortak JavaScript dosyası
// Etkileşimler:
//   1) Karanlık / aydınlık mod
//   2) Mobil menü (hamburger)
//   3) Proje filtreleme ve arama (Projeler sayfası)
//   4) Form doğrulama ve geri bildirim mesajı (İletişim sayfası)
//   5) "Yukarı çık" düğmesi
// Hiçbir üçüncü taraf kütüphane veya izleyici kullanılmaz.
// =========================================================

// ---------- 1) KARANLIK MOD ----------
// Tercih tarayıcının localStorage alanında saklanır (yalnızca bu cihazda kalır).
const themeButton = document.querySelector("#theme-toggle");

function applyTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  if (themeButton) {
    const isDark = theme === "dark";
    themeButton.setAttribute("aria-pressed", String(isDark));
    themeButton.setAttribute("aria-label", isDark ? "Aydınlık moda geç" : "Karanlık moda geç");
    themeButton.textContent = isDark ? "☀️" : "🌙";
  }
}

// Kayıtlı tercih yoksa işletim sisteminin ayarına bakılır.
let savedTheme = null;
try { savedTheme = localStorage.getItem("tema"); } catch (e) { /* gizli sekmede erişim olmayabilir */ }
const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
applyTheme(savedTheme || (prefersDark ? "dark" : "light"));

if (themeButton) {
  themeButton.addEventListener("click", () => {
    const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
    applyTheme(next);
    try { localStorage.setItem("tema", next); } catch (e) { /* kaydedilemezse sorun değil */ }
  });
}

// ---------- 2) MOBİL MENÜ ----------
const menuButton = document.querySelector("#menu-toggle");
const siteNav = document.querySelector("#site-nav");

function setMenu(open) {
  siteNav.classList.toggle("open", open);
  menuButton.setAttribute("aria-expanded", String(open));
  menuButton.setAttribute("aria-label", open ? "Menüyü kapat" : "Menüyü aç");
  menuButton.textContent = open ? "✕" : "☰";
}

if (menuButton && siteNav) {
  menuButton.addEventListener("click", () => {
    setMenu(menuButton.getAttribute("aria-expanded") !== "true");
  });
  // Escape tuşu menüyü kapatır ve odağı düğmeye geri verir (klavye kullanıcıları için).
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && siteNav.classList.contains("open")) {
      setMenu(false);
      menuButton.focus();
    }
  });
}

// ---------- 3) PROJE FİLTRELEME VE ARAMA ----------
const filterButtons = document.querySelectorAll(".filter-btn");
const searchInput = document.querySelector("#project-search");
const projectCards = document.querySelectorAll(".project-card");
const resultCount = document.querySelector("#result-count");
const emptyState = document.querySelector("#empty-state");
let activeFilter = "hepsi";

function updateProjects() {
  // Arama metni küçük harfe çevrilir (Türkçe kurallarıyla: İ → i).
  const query = searchInput ? searchInput.value.trim().toLocaleLowerCase("tr") : "";
  let visible = 0;

  projectCards.forEach((card) => {
    const categories = card.dataset.category.split(" ");
    const text = card.textContent.toLocaleLowerCase("tr");
    const matchesFilter = activeFilter === "hepsi" || categories.includes(activeFilter);
    const matchesSearch = query === "" || text.includes(query);
    const show = matchesFilter && matchesSearch;
    card.hidden = !show;
    if (show) visible++;
  });

  if (resultCount) resultCount.textContent = `${projectCards.length} projeden ${visible} tanesi gösteriliyor.`;
  if (emptyState) emptyState.classList.toggle("visible", visible === 0);
}

filterButtons.forEach((button) => {
  button.addEventListener("click", () => {
    activeFilter = button.dataset.filter;
    // aria-pressed, ekran okuyuculara hangi filtrenin seçili olduğunu söyler.
    filterButtons.forEach((b) => b.setAttribute("aria-pressed", String(b === button)));
    updateProjects();
  });
});

if (searchInput) searchInput.addEventListener("input", updateProjects);
if (projectCards.length > 0) updateProjects();

// ---------- 4) FORM DOĞRULAMA VE GERİ BİLDİRİM ----------
const form = document.querySelector("#contact-form");

if (form) {
  const fields = {
    name: form.querySelector("#name"),
    email: form.querySelector("#email"),
    topic: form.querySelector("#topic"),
    message: form.querySelector("#message"),
  };
  const counter = form.querySelector("#message-count");
  const statusBox = document.querySelector("#form-status");
  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  // Her alan için kural: hata varsa hata metnini, yoksa boş metni döndürür.
  const rules = {
    name: (v) => (v.length < 2 ? "Lütfen adınızı yazın (en az 2 karakter)." : ""),
    email: (v) => (!emailPattern.test(v) ? "Geçerli bir e-posta adresi yazın (ör. ad@ornek.com)." : ""),
    topic: (v) => (v === "" ? "Lütfen bir konu seçin." : ""),
    message: (v) => (v.length < 10 ? "Mesajınız en az 10 karakter olmalı." :
                     v.length > 500 ? "Mesajınız en fazla 500 karakter olabilir." : ""),
  };

  function validateField(key) {
    const input = fields[key];
    const error = rules[key](input.value.trim());
    const errorBox = form.querySelector(`#${key}-error`);
    // Hata metni textContent ile yazılır; kullanıcı girdisi asla HTML olarak eklenmez.
    errorBox.textContent = error;
    input.setAttribute("aria-invalid", error ? "true" : "false");
    return error === "";
  }

  // Kullanıcı bir alandan çıkınca o alan kontrol edilir.
  Object.keys(fields).forEach((key) => {
    fields[key].addEventListener("blur", () => validateField(key));
  });

  // Mesaj alanı için canlı karakter sayacı
  fields.message.addEventListener("input", () => {
    counter.textContent = `${fields.message.value.length} / 500`;
  });

  form.addEventListener("submit", (event) => {
    event.preventDefault(); // Sayfa yenilenmesin, veri hiçbir yere gönderilmesin.
    const results = Object.keys(fields).map(validateField);
    const allValid = results.every(Boolean);

    if (!allValid) {
      statusBox.className = "form-status";
      statusBox.textContent = "";
      // İlk hatalı alana odaklan ki kullanıcı (ve ekran okuyucu) nereyi düzelteceğini bilsin.
      const firstInvalid = form.querySelector('[aria-invalid="true"]');
      if (firstInvalid) firstInvalid.focus();
      return;
    }

    const firstName = fields.name.value.trim().split(" ")[0];
    statusBox.className = "form-status success";
    statusBox.textContent = `Teşekkürler ${firstName}! Form doğrulamayı geçti. Bu bir ders projesi olduğu için mesajınız hiçbir sunucuya gönderilmedi ve saklanmadı.`;
    form.reset();
    counter.textContent = "0 / 500";
    Object.values(fields).forEach((input) => input.setAttribute("aria-invalid", "false"));
  });
}

// ---------- 5) YUKARI ÇIK DÜĞMESİ ----------
const toTop = document.querySelector("#to-top");

if (toTop) {
  window.addEventListener("scroll", () => {
    toTop.classList.toggle("visible", window.scrollY > 400);
  });
  toTop.addEventListener("click", () => {
    window.scrollTo({ top: 0 });
    // Odağı sayfanın başındaki "içeriğe geç" bağlantısına taşı.
    document.querySelector(".skip-link").focus();
  });
}

// Alt bilgideki yıl otomatik güncellenir.
const yearSpan = document.querySelector("#year");
if (yearSpan) yearSpan.textContent = new Date().getFullYear();
