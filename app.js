/* Freshly — search, category filter, side menu, product weight chips */
(function () {
  "use strict";

  var WA_NUMBER = "201145252692";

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

  function orderLink(name, weight, price) {
    var msg =
      "أهلاً فريشلي 👋\n" +
      "عايز أطلب: " + name + " — " + weight + " — " + price + " ج.م\n" +
      "الدفع كاش عند الاستلام.";
    return "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(msg);
  }

  /* ---------- side menu ---------- */

  var drawer = document.getElementById("drawer");
  var scrim = document.getElementById("scrim");
  var openBtn = document.getElementById("menu-open");
  var closeBtn = document.getElementById("menu-close");

  if (drawer && openBtn) {
    var openDrawer = function () {
      scrim.hidden = false;
      void drawer.offsetWidth;
      scrim.classList.add("is-open");
      drawer.classList.add("is-open");
      drawer.setAttribute("aria-hidden", "false");
      openBtn.setAttribute("aria-expanded", "true");
      document.body.style.overflow = "hidden";
    };
    var closeDrawer = function () {
      scrim.classList.remove("is-open");
      drawer.classList.remove("is-open");
      drawer.setAttribute("aria-hidden", "true");
      openBtn.setAttribute("aria-expanded", "false");
      document.body.style.overflow = "";
      window.setTimeout(function () {
        scrim.hidden = true;
      }, 240);
    };
    openBtn.addEventListener("click", openDrawer);
    if (closeBtn) closeBtn.addEventListener("click", closeDrawer);
    if (scrim) scrim.addEventListener("click", closeDrawer);
    Array.prototype.forEach.call(document.querySelectorAll("[data-close]"), function (a) {
      a.addEventListener("click", closeDrawer);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && drawer.classList.contains("is-open")) closeDrawer();
    });
  }

  /* ---------- header search shortcut ---------- */

  var jump = document.getElementById("search-jump");
  var searchEl = document.getElementById("search");
  if (jump) {
    jump.addEventListener("click", function () {
      if (!searchEl) return;
      var find = document.getElementById("find");
      if (find) find.scrollIntoView({ behavior: "smooth", block: "center" });
      window.setTimeout(function () {
        searchEl.focus({ preventScroll: true });
      }, 320);
    });
  }

  /* ---------- catalogue ---------- */

  var grid = document.getElementById("grid");
  if (grid && searchEl) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".card"));
    var empty = document.getElementById("empty");
    var countEl = document.getElementById("count");
    var heroCount = document.getElementById("hero-count");
    var fchips = Array.prototype.slice.call(document.querySelectorAll(".fchip"));
    var catLinks = Array.prototype.slice.call(document.querySelectorAll("[data-cat-link]"));
    var state = { q: "", cat: "all" };

    cards.forEach(function (card) {
      card._name = normalize(card.getAttribute("data-name"));
      card._keywords = normalize(card.getAttribute("data-keywords"));
      card._blurb = normalize(card.getAttribute("data-blurb"));
    });

    var matches = function (card, q) {
      if (!q) return true;
      return q.split(" ").every(function (word) {
        return (
          card._name.indexOf(word) > -1 ||
          card._keywords.indexOf(word) > -1 ||
          card._blurb.indexOf(word) > -1
        );
      });
    };

    var render = function () {
      var q = normalize(state.q);
      var shown = 0;
      cards.forEach(function (card) {
        var okCat = state.cat === "all" || (card.getAttribute("data-cats") || card.getAttribute("data-cat") || "")
          .split(/\s+/).indexOf(state.cat) > -1;
        var ok = okCat && matches(card, q);
        card.hidden = !ok;
        if (ok) shown++;
      });
      if (countEl) countEl.textContent = shown + (shown === 1 ? " صنف" : " أصناف");
      if (heroCount) heroCount.textContent = cards.length;
      if (empty) empty.hidden = shown !== 0;
      grid.hidden = shown === 0;
    };

    var setCat = function (cat) {
      state.cat = cat;
      fchips.forEach(function (b) {
        var on = b.getAttribute("data-cat") === cat;
        b.classList.toggle("is-on", on);
        b.setAttribute("aria-pressed", on ? "true" : "false");
        if (on && b.scrollIntoView) b.scrollIntoView({ inline: "center", block: "nearest" });
      });
      render();
    };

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

    render();
  }

  /* ---------- product page: weight chips ---------- */

  var root = document.getElementById("product");
  if (root) {
    var pName = root.getAttribute("data-name");
    var pChips = Array.prototype.slice.call(root.querySelectorAll(".wchip"));
    var pPrice = document.getElementById("p-price");
    var pCta = document.getElementById("p-cta");

    var selectChip = function (chip) {
      pChips.forEach(function (c) {
        var on = c === chip;
        c.classList.toggle("is-on", on);
        c.setAttribute("aria-pressed", on ? "true" : "false");
      });
      var price = chip.getAttribute("data-price");
      if (pPrice) pPrice.textContent = price;
      if (pCta) pCta.href = orderLink(pName, chip.getAttribute("data-weight"), price);
    };

    pChips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        selectChip(chip);
      });
    });
    if (pChips.length) selectChip(pChips[0]);

    /* juice page: bottle count, carried in from the catalogue card */
    var pQty = root.querySelector(".p-qty");
    if (pQty && pPrice && pCta) {
      var qNum = pQty.querySelector(".qty-num");
      var qMinus = pQty.querySelector('[data-step="-1"]');
      var qWord = pQty.getAttribute("data-word") || "زجاجة";
      var qSize = pQty.getAttribute("data-size") || "";
      var unit = parseFloat(pPrice.textContent) || 0;
      var wanted = parseInt((location.search.match(/[?&]qty=(\d+)/) || [])[1], 10);
      var count = wanted >= 1 && wanted <= 20 ? wanted : 1;

      var paintQty = function () {
        var total = Math.round(unit * count * 100) / 100;
        qNum.textContent = count;
        pPrice.textContent = String(total);
        if (count <= 1) qMinus.setAttribute("aria-disabled", "true");
        else qMinus.removeAttribute("aria-disabled");
        pCta.href = orderLink(pName, (count > 1 ? count + " " + qWord : qWord) + (qSize ? " " + qSize : ""), String(total));
      };

      pQty.addEventListener("click", function (e) {
        var btn = e.target.closest(".qty-btn");
        if (!btn) return;
        e.preventDefault();
        var step = parseInt(btn.getAttribute("data-step"), 10) || 0;
        var next = Math.min(20, Math.max(1, count + step));
        if (next === count) return;
        count = next;
        paintQty();
      });

      paintQty();
    }
  }
})();
