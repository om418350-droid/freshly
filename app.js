/* Freshly — search, category filter, side menu, product weight chips */
(function () {
  "use strict";

  var WA_NUMBER = "201145252692";

  /* ---------- opening screen: first load in the session only ---------- */

  (function opening() {
    window.__freshlySplash = 1;
    var el = document.getElementById("splash");
    if (!el) return;
    var KEY = "freshly-splash-v1";
    try {
      if (sessionStorage.getItem(KEY) === "1") return;
      sessionStorage.setItem(KEY, "1");
    } catch (e) {
      /* storage blocked: still show once for this page view */
    }

    var mark = document.getElementById("splash-mark");
    var word = el.querySelector(".splash-word");
    var tag = el.querySelector(".splash-tag");
    var brand = document.querySelector(".brand-script");
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    var drop = function () {
      if (el.parentNode) el.parentNode.removeChild(el);
    };

    var reveal = function () {
      el.classList.add("is-ready");
    };

    if (reduce || !mark || !word || !brand) {
      reveal();
      setTimeout(function () {
        el.classList.add("is-out");
        setTimeout(drop, 260);
      }, 900);
      return;
    }

    var start = function () {
      var w = word.getBoundingClientRect();
      var m = mark.getBoundingClientRect();
      var b = brand.getBoundingClientRect();
      if (w.width && b.width && b.top > -60) {
        var s = b.width / w.width;
        var dx = b.left + b.width / 2 - (w.left + w.width / 2);
        var dy = b.top + b.height / 2 - (w.top + w.height / 2);
        mark.style.transformOrigin =
          (w.left + w.width / 2 - m.left) + "px " + (w.top + w.height / 2 - m.top) + "px";
        if (tag) {
          tag.style.transition = "opacity .18s ease";
          tag.style.opacity = "0";
        }
        mark.style.transition = "transform .62s cubic-bezier(.42,0,.24,1)";
        mark.style.transform = "translate(" + dx + "px," + dy + "px) scale(" + s + ")";
      }
      el.classList.add("is-out");
      setTimeout(drop, 950);
    };

    /* hold the splash from the moment the wordmark is actually drawn */
    var begun = false;
    var begin = function () {
      if (begun) return;
      begun = true;
      reveal();
      setTimeout(start, 1500);
    };
    var fontsIn = (document.fonts && document.fonts.load)
      ? Promise.all([
          document.fonts.load('400 4rem Lobster'),
          document.fonts.load('700 1rem "El Messiri"')
        ]).then(function () { return document.fonts.ready; })
      : Promise.resolve();
    fontsIn.then(begin).catch(begin);
    setTimeout(begin, 400);
  })();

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

  if (location.hash === "#find" && searchEl) {
    window.setTimeout(function () {
      searchEl.focus({ preventScroll: true });
    }, 300);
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

  /* ---------- cart ---------- */

  var CART_KEY = "freshly-cart-v1";

  function money(n) {
    var v = Math.round((parseFloat(n) || 0) * 100) / 100;
    return v % 1 === 0 ? String(v) : v.toFixed(2);
  }

  function cartRead() {
    try {
      var raw = JSON.parse(localStorage.getItem(CART_KEY) || "[]");
      return Object.prototype.toString.call(raw) === "[object Array]" ? raw : [];
    } catch (e) {
      return [];
    }
  }

  function cartWrite(items) {
    try {
      localStorage.setItem(CART_KEY, JSON.stringify(items));
    } catch (e) {}
    cartBadge();
  }

  function cartCount(items) {
    return items.reduce(function (n, it) {
      return n + (parseFloat(it.qty) || 0);
    }, 0);
  }

  function cartBadge() {
    var el = document.getElementById("cart-count");
    if (!el) return;
    var n = cartCount(cartRead());
    if (n > 0) {
      el.textContent = n > 99 ? "99+" : String(n);
      el.hidden = false;
    } else {
      el.hidden = true;
    }
  }

  function cartAdd(item) {
    var items = cartRead();
    var found = null;
    items.forEach(function (it) {
      if (it.slug === item.slug && it.weight === item.weight) found = it;
    });
    if (found) {
      found.qty = Math.min(99, (parseFloat(found.qty) || 0) + item.qty);
      found.unit = item.unit;
    } else {
      items.push(item);
    }
    cartWrite(items);
  }

  cartBadge();

  /* ---------- product page: weight chips ---------- */

  var root = document.getElementById("product");
  if (root) {
    var pName = root.getAttribute("data-name");
    var pSlug = root.getAttribute("data-slug") || "";
    var pImg = root.getAttribute("data-img") || "";
    var pChips = Array.prototype.slice.call(root.querySelectorAll(".wchip"));
    var pPrice = document.getElementById("p-price");
    var pCta = document.getElementById("p-cta");
    var pAdd = document.getElementById("p-add");
    var pick = { weight: "", unit: parseFloat(pPrice ? pPrice.textContent : "0") || 0, qty: 1 };

    var selectChip = function (chip) {
      pChips.forEach(function (c) {
        var on = c === chip;
        c.classList.toggle("is-on", on);
        c.setAttribute("aria-pressed", on ? "true" : "false");
      });
      var price = chip.getAttribute("data-price");
      if (pPrice) pPrice.textContent = price;
      pick.weight = chip.getAttribute("data-weight") || "";
      pick.unit = parseFloat(price) || 0;
      pick.qty = 1;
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
        pick.weight = qWord + (qSize ? " " + qSize : "");
        pick.unit = unit;
        pick.qty = count;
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

    /* add the current pick (weight or size + count) to the cart */
    if (pAdd) {
      pAdd.addEventListener("click", function () {
        if (!pSlug) return;
        cartAdd({
          slug: pSlug,
          name: pName,
          img: pImg,
          weight: pick.weight,
          unit: pick.unit,
          qty: pick.qty
        });
        var was = pAdd.textContent;
        pAdd.textContent = "اتضافت للسلة ✓";
        pAdd.classList.add("is-added");
        window.setTimeout(function () {
          pAdd.textContent = was;
          pAdd.classList.remove("is-added");
        }, 1600);
      });
    }
  }

  /* ---------- cart page ---------- */

  var cartLines = document.getElementById("cart-lines");
  if (cartLines) {
    var cartEmpty = document.getElementById("cart-empty");
    var cartFoot = document.getElementById("cart-foot");
    var cartTotalEl = document.getElementById("cart-total");
    var cartWa = document.getElementById("cart-wa");
    var cartBack = document.getElementById("cart-back");

    var cartWaLink = function (items, total) {
      var lines = items.map(function (it, i) {
        var q = parseFloat(it.qty) || 0;
        var lt = Math.round((parseFloat(it.unit) || 0) * q * 100) / 100;
        var head = (i + 1) + ") " + it.name;
        var mid = it.weight ? q + " × " + it.weight : String(q);
        return head + " — " + mid + " — " + money(lt) + " ج.م";
      });
      var msg =
        "أهلاً فريشلي 👋\n" +
        "عايز أطلب:\n" + lines.join("\n") + "\n" +
        "الإجمالي: " + money(total) + " ج.م\n" +
        "الدفع كاش عند الاستلام.";
      return "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(msg);
    };

    var qtyBox = function (qty) {
      var box = document.createElement("div");
      box.className = "qty-box cl-qty";
      box.setAttribute("role", "group");
      box.setAttribute("aria-label", "الكمية");
      var minus = document.createElement("button");
      minus.type = "button";
      minus.className = "qty-btn";
      minus.setAttribute("data-act", "minus");
      minus.setAttribute("aria-label", "قلّل الكمية");
      minus.textContent = "−";
      var num = document.createElement("span");
      num.className = "qty-num";
      num.textContent = String(qty);
      var plus = document.createElement("button");
      plus.type = "button";
      plus.className = "qty-btn";
      plus.setAttribute("data-act", "plus");
      plus.setAttribute("aria-label", "زوّد الكمية");
      plus.textContent = "+";
      box.appendChild(minus);
      box.appendChild(num);
      box.appendChild(plus);
      return box;
    };

    var renderCart = function () {
      var items = cartRead();
      cartLines.textContent = "";
      var has = items.length > 0;
      if (cartEmpty) cartEmpty.hidden = has;
      if (cartFoot) cartFoot.hidden = !has;
      if (cartBack) cartBack.hidden = has;
      if (!has) return;

      var total = 0;
      items.forEach(function (it) {
        var qty = parseFloat(it.qty) || 0;
        var unit = parseFloat(it.unit) || 0;
        var lineTotal = Math.round(unit * qty * 100) / 100;
        total += lineTotal;

        var li = document.createElement("li");
        li.className = "cart-line";

        var media = document.createElement("a");
        media.className = "cl-media";
        media.href = "p/" + it.slug + ".html";
        var img = document.createElement("img");
        img.src = it.img || "";
        img.alt = it.name || "";
        img.loading = "lazy";
        media.appendChild(img);

        var body = document.createElement("div");
        body.className = "cl-body";
        var nameEl = document.createElement("a");
        nameEl.className = "cl-name";
        nameEl.href = "p/" + it.slug + ".html";
        nameEl.textContent = it.name || "";
        var meta = document.createElement("p");
        meta.className = "cl-meta";
        meta.textContent = (it.weight ? it.weight + " · " : "") + money(unit) + " ج.م للواحد";
        body.appendChild(nameEl);
        body.appendChild(meta);
        body.appendChild(qtyBox(qty));

        var end = document.createElement("div");
        end.className = "cl-end";
        var lineEl = document.createElement("b");
        lineEl.className = "cl-total";
        lineEl.textContent = money(lineTotal) + " ج.م";
        var rm = document.createElement("button");
        rm.type = "button";
        rm.className = "cl-remove";
        rm.setAttribute("data-act", "remove");
        rm.textContent = "امسح";
        end.appendChild(lineEl);
        end.appendChild(rm);

        li.appendChild(media);
        li.appendChild(body);
        li.appendChild(end);
        cartLines.appendChild(li);
      });

      if (cartTotalEl) cartTotalEl.textContent = money(total);
      if (cartWa) cartWa.href = cartWaLink(items, total);
    };

    cartLines.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-act]");
      if (!btn) return;
      var li = btn.closest(".cart-line");
      var idx = Array.prototype.indexOf.call(cartLines.children, li);
      var items = cartRead();
      if (idx < 0 || !items[idx]) return;
      var act = btn.getAttribute("data-act");
      var q = parseFloat(items[idx].qty) || 0;
      if (act === "plus") items[idx].qty = Math.min(99, q + 1);
      else if (act === "minus") items[idx].qty = Math.max(1, q - 1);
      else if (act === "remove") items.splice(idx, 1);
      cartWrite(items);
      renderCart();
    });

    renderCart();
  }
})();
