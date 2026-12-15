/* Freshly — فريشلي: search, category filter, weight chips, WhatsApp order links */
(function () {
  "use strict";

  var WA_NUMBER = "201145252692";
  var cards = Array.prototype.slice.call(document.querySelectorAll(".card"));
  var grid = document.getElementById("grid");
  var empty = document.getElementById("empty");
  var countEl = document.getElementById("count");
  var heroCount = document.getElementById("hero-count");
  var searchEl = document.getElementById("search");
  var fchips = Array.prototype.slice.call(document.querySelectorAll(".fchip"));
  var catLinks = Array.prototype.slice.call(document.querySelectorAll("[data-cat-link]"));
  var state = { q: "", cat: "all" };

  function normalize(text) {
    return (text || "")
      .toLowerCase()
      .replace(/[\u064B-\u0652\u0670\u0640]/g, "")
      .replace(/[أإآٱ]/g, "ا")
      .replace(/ى/g, "ي")
      .replace(/ؤ/g, "و")
      .replace(/ئ/g, "ي")
      .replace(/ة/g, "ه")
      .replace(/پ/g, "ب")
      .replace(/[^\w\u0600-\u06FF\s]/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }

  cards.forEach(function (card) {
    card._name = normalize(card.getAttribute("data-name"));
    card._keywords = normalize(card.getAttribute("data-keywords"));
    card._blurb = normalize(card.getAttribute("data-blurb"));
  });

  function matches(card, q) {
    if (!q) return true;
    return q.split(" ").every(function (word) {
      return (
        card._name.indexOf(word) > -1 ||
        card._keywords.indexOf(word) > -1 ||
        card._blurb.indexOf(word) > -1
      );
    });
  }

  function render() {
    var q = normalize(state.q);
    var shown = 0;
    cards.forEach(function (card) {
      var okCat = state.cat === "all" || card.getAttribute("data-cat") === state.cat;
      var ok = okCat && matches(card, q);
      card.hidden = !ok;
      if (ok) shown++;
    });
    countEl.textContent = shown + (shown === 1 ? " صنف" : " أصناف");
    if (heroCount) heroCount.textContent = cards.length;
    empty.hidden = shown !== 0;
    grid.hidden = shown === 0;
  }

  function setCat(cat) {
    state.cat = cat;
    fchips.forEach(function (b) {
      var on = b.getAttribute("data-cat") === cat;
      b.classList.toggle("is-on", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
    render();
  }

  searchEl.addEventListener("input", function () {
    state.q = searchEl.value;
    render();
  });

  fchips.forEach(function (b) {
    b.addEventListener("click", function () {
      setCat(b.getAttribute("data-cat"));
    });
  });

  catLinks.forEach(function (a) {
    a.addEventListener("click", function () {
      setCat(a.getAttribute("data-cat-link"));
    });
  });

  function orderLink(card, weight, price) {
    var name = card.getAttribute("data-name");
    var msg =
      "أهلاً فريشلي 👋\n" +
      "عايز أطلب: " + name + " — " + weight + " — " + price + " ج.م\n" +
      "الدفع كاش عند الاستلام.";
    return "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(msg);
  }

  /* product detail sheet */
  var modal = document.getElementById("modal");
  var mImg = document.getElementById("modal-img");
  var mName = document.getElementById("modal-name");
  var mBlurb = document.getElementById("modal-blurb");
  var mPrice = document.getElementById("modal-price");
  var mWa = document.getElementById("modal-wa");
  var mChips = Array.prototype.slice.call(modal.querySelectorAll(".wchip"));
  var current = null;

  function priceOf(card, i) {
    return card.getAttribute(i === 0 ? "data-p200" : "data-p500");
  }

  function applyChip(chip) {
    mChips.forEach(function (c) {
      var on = c === chip;
      c.classList.toggle("is-on", on);
      c.setAttribute("aria-pressed", on ? "true" : "false");
    });
    var price = priceOf(current, mChips.indexOf(chip));
    mPrice.textContent = price;
    mWa.href = orderLink(current, chip.getAttribute("data-weight"), price);
  }

  function openModal(card) {
    current = card;
    var name = card.getAttribute("data-name");
    mImg.src = card.getAttribute("data-img");
    mImg.alt = name;
    mName.textContent = name;
    mBlurb.textContent = card.getAttribute("data-blurb");
    mChips.forEach(function (chip, i) {
      chip.querySelector("[data-price-label]").textContent = "\u00b7 " + priceOf(card, i) + " \u062c.\u0645";
    });
    applyChip(mChips[0]);
    modal.hidden = false;
    document.body.style.overflow = "hidden";
    document.getElementById("modal-close").focus();
  }

  function closeModal() {
    modal.hidden = true;
    document.body.style.overflow = "";
    current = null;
  }

  mChips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      if (current) applyChip(chip);
    });
  });

  document.getElementById("modal-close").addEventListener("click", closeModal);
  modal.addEventListener("click", function (e) {
    if (e.target === modal) closeModal();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !modal.hidden) closeModal();
  });

  cards.forEach(function (card) {
    card.addEventListener("click", function () {
      openModal(card);
    });
    card.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        openModal(card);
      }
    });
  });

  /* drawer */
  var drawer = document.getElementById("drawer");
  var scrim = document.getElementById("scrim");
  var openBtn = document.getElementById("menu-open");
  var closeBtn = document.getElementById("menu-close");

  function openDrawer() {
    scrim.hidden = false;
    void drawer.offsetWidth;
    scrim.classList.add("is-open");
    drawer.classList.add("is-open");
    drawer.setAttribute("aria-hidden", "false");
    openBtn.setAttribute("aria-expanded", "true");
    document.body.style.overflow = "hidden";
  }

  function closeDrawer() {
    scrim.classList.remove("is-open");
    drawer.classList.remove("is-open");
    drawer.setAttribute("aria-hidden", "true");
    openBtn.setAttribute("aria-expanded", "false");
    document.body.style.overflow = "";
    window.setTimeout(function () {
      scrim.hidden = true;
    }, 240);
  }

  openBtn.addEventListener("click", openDrawer);
  closeBtn.addEventListener("click", closeDrawer);
  scrim.addEventListener("click", closeDrawer);
  Array.prototype.forEach.call(document.querySelectorAll("[data-close]"), function (a) {
    a.addEventListener("click", closeDrawer);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && drawer.classList.contains("is-open")) closeDrawer();
  });

  /* header search shortcut */
  document.getElementById("search-jump").addEventListener("click", function () {
    document.getElementById("find").scrollIntoView({ behavior: "smooth", block: "center" });
    window.setTimeout(function () {
      searchEl.focus({ preventScroll: true });
    }, 320);
  });

  render();
})();
