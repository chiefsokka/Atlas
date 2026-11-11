/* ATLAS · Midnight Current concept — behaviour. No dependencies. Concept only: nothing here talks to the live app. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var cfg = window.ATLAS || { portal: "student", label: "Student", nav: [], tabs: [], user: { init: "AT" } };
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ── icons ─────────────────────────────────────────────────────────────── */
  var P = {
    home: "M3 11l9-8 9 8M5 10v10h5v-6h4v6h5V10",
    book: "M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2zM4 19V5",
    play: "M8 5l11 7-11 7z",
    cards: "M7 7h12v12H7zM4 4h12",
    check: "M5 12l5 5L20 7",
    chart: "M4 20V10M10 20V4M16 20v-7M22 20H2",
    user: "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0",
    users: "M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM2 20a7 7 0 0 1 14 0M17 4a3.5 3.5 0 0 1 0 7M22 20a7 7 0 0 0-4-6.3",
    spark: "M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z",
    gear: "M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM19 12a7 7 0 0 0-.1-1.2l2-1.5-2-3.4-2.3.9a7 7 0 0 0-2-1.2L14 3h-4l-.6 2.6a7 7 0 0 0-2 1.2l-2.3-.9-2 3.4 2 1.5A7 7 0 0 0 5 12c0 .4 0 .8.1 1.2l-2 1.5 2 3.4 2.3-.9a7 7 0 0 0 2 1.2L10 21h4l.6-2.6a7 7 0 0 0 2-1.2l2.3.9 2-3.4-2-1.5c.1-.4.1-.8.1-1.2z",
    building: "M4 21V5l8-2v18M12 9h8v12M7 9h2M7 13h2M7 17h2M15 13h2M15 17h2M2 21h20",
    file: "M6 3h8l5 5v13H6zM14 3v5h5M9 13h6M9 17h6",
    compass: "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM15.5 8.5l-2 5-5 2 2-5z",
    award: "M12 14a6 6 0 1 0 0-12 6 6 0 0 0 0 12zM8.5 13.5L7 22l5-3 5 3-1.5-8.5",
    bell: "M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 21h4",
    search: "M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM21 21l-5-5",
    sun: "M12 17a5 5 0 1 0 0-10 5 5 0 0 0 0 10zM12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4",
    moon: "M21 13a9 9 0 1 1-10-10 7 7 0 0 0 10 10z",
    menu: "M4 7h16M4 12h16M4 17h16",
    close: "M5 5l14 14M19 5L5 19",
    cal: "M4 6h16v15H4zM4 10h16M8 3v4M16 3v4",
    card: "M3 6h18v12H3zM3 10h18",
    out: "M14 4h6v16h-6M10 8l-4 4 4 4M6 12h10",
    flag: "M5 21V4M5 4h12l-2 4 2 4H5",
    target: "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 12h.01",
    grid: "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"
  };
  function ic(n) { return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + (P[n] || P.spark) + '"/></svg>'; }
  window.ATLAS_IC = ic;

  /* ── theme ─────────────────────────────────────────────────────────────── */
  var theme = "dark";
  try { theme = localStorage.getItem("atlas-concept-theme") || "dark"; } catch (e) {}
  function setTheme(t) {
    theme = t; document.documentElement.setAttribute("data-theme", t);
    try { localStorage.setItem("atlas-concept-theme", t); } catch (e) {}
    $$("[data-theme-btn]").forEach(function (b) { b.innerHTML = ic(t === "dark" ? "sun" : "moon"); b.setAttribute("aria-label", t === "dark" ? "Switch to the white palette" : "Switch to the midnight palette"); });
  }
  document.documentElement.setAttribute("data-theme", theme);

  /* ── atmosphere ────────────────────────────────────────────────────────── */
  var au = document.createElement("div");
  au.className = "aurora"; au.setAttribute("aria-hidden", "true");
  au.innerHTML = "<i></i><i></i><i></i>";
  document.body.prepend(au);
  var gl = document.createElement("div"); gl.className = "gridlines"; gl.setAttribute("aria-hidden", "true"); document.body.prepend(gl);

  /* ── shell ─────────────────────────────────────────────────────────────── */
  function pageHref(it) { return it.href || ("#/" + it.page); }
  function buildShell() {
    var marketing = cfg.portal === "landing";
    var bar = document.createElement("header"); bar.className = "topbar";
    var nav = cfg.nav.map(function (g) {
      if (!g.items) return '<div class="nl"><a class="nb" href="' + pageHref(g) + '" data-page="' + (g.page || "") + '">' + g.label + "</a></div>";
      return '<div class="nl"><button class="nb" type="button" aria-haspopup="true">' + g.label + '<svg class="chev" viewBox="0 0 10 10"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button><div class="menu" role="menu">' +
        g.items.map(function (it) { return '<a role="menuitem" href="' + pageHref(it) + '" data-page="' + (it.page || "") + '"><span class="ic">' + ic(it.icon) + "</span><span><b>" + it.label + "</b>" + (it.d ? '<span class="d">' + it.d + "</span>" : "") + "</span></a>"; }).join("") + "</div></div>";
    }).join("");
    var right = marketing
      ? '<button class="ibtn" data-theme-btn></button><a class="btn plain sm" href="#/login">Sign in</a><a class="btn solid sm" href="#/signup">Start free <span class="arr">→</span></a>'
      : '<button class="cmdk" data-palette aria-label="Search"><span>' + ic("search").replace("<svg", '<svg style="width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:1.8"') + '</span><span class="t">Search</span><kbd>Ctrl K</kbd></button><button class="ibtn" data-theme-btn></button><button class="ibtn" data-toast="3 new things from Pip" aria-label="Notifications">' + ic("bell") + '<span class="dot"></span></button><a class="avatar" href="' + (cfg.profile || "#/dashboard") + '" aria-label="Profile">' + (cfg.user && cfg.user.init || "AT") + "</a>";
    bar.innerHTML = '<div class="pill"><a class="brand" href="' + (marketing ? "#/home" : "#/" + cfg.home) + '"><span class="glyph"></span>Atlas' + (marketing ? "" : "<small>" + cfg.label + "</small>") + '</a><nav class="nav" aria-label="Main">' + nav + '</nav><div class="tools">' + right + '<button class="ibtn burger" data-burger aria-label="Menu">' + ic("menu") + "</button></div></div>";
    document.body.prepend(bar);

    var sheet = document.createElement("div"); sheet.className = "sheet-nav"; sheet.id = "sheetnav";
    var groups = cfg.nav.map(function (g) {
      var its = g.items || [g];
      return (g.items ? "<h5>" + g.label + "</h5>" : "") + its.map(function (it) { return '<a href="' + pageHref(it) + '" data-page="' + (it.page || "") + '">' + (it.icon ? ic(it.icon).replace("<svg", '<svg width="20" height="20" style="fill:none;stroke:currentColor;stroke-width:1.7"') : "") + it.label + "</a>"; }).join("");
    }).join("");
    sheet.innerHTML = '<div class="panel"><div class="row" style="justify-content:space-between;margin-bottom:6px"><b class="display" style="font-size:1.6rem">Menu</b><button class="ibtn" data-burger aria-label="Close">' + ic("close") + "</button></div>" + groups +
      (marketing ? '<div class="row" style="margin-top:18px"><a class="btn ghost" href="#/login">Sign in</a><a class="btn grad" href="#/signup">Start free</a></div>' : '<h5>Palette</h5><a href="#" data-theme-btn-link>Toggle white / midnight</a>') + "</div>";
    document.body.appendChild(sheet);

    if (cfg.tabs && cfg.tabs.length) {
      var tb = document.createElement("nav"); tb.className = "tabbar"; tb.setAttribute("aria-label", "Quick");
      tb.innerHTML = cfg.tabs.map(function (t) { return '<a href="' + pageHref(t) + '" data-page="' + t.page + '">' + ic(t.icon) + t.label + "</a>"; }).join("");
      document.body.appendChild(tb);
    }
    var note = document.createElement("div"); note.className = "concept-note";
    note.innerHTML = '<span class="dot-live"></span>Concept draft · not connected to Atlas · <a href="index.html">all concepts</a>';
    document.body.appendChild(note);
    var th = document.createElement("div"); th.className = "toast-host"; th.id = "toasts"; document.body.appendChild(th);
  }
  buildShell();
  setTheme(theme);
  /* keep the chosen palette even if something else touches the attribute */
  new MutationObserver(function () { if (document.documentElement.getAttribute("data-theme") !== theme) document.documentElement.setAttribute("data-theme", theme); }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

  /* ── router ────────────────────────────────────────────────────────────── */
  var current = "";
  function show(name) {
    var pages = $$(".page");
    var target = pages.filter(function (p) { return p.getAttribute("data-page") === name; })[0] || pages[0];
    if (!target) return;
    name = target.getAttribute("data-page");
    pages.forEach(function (p) { p.classList.toggle("on", p === target); });
    current = name;
    document.body.setAttribute("data-now", name);
    $$("[data-page]").forEach(function (a) {
      if (a.classList.contains("page")) return;
      var on = a.getAttribute("data-page") === name || (a.getAttribute("data-also") || "").split(" ").indexOf(name) > -1;
      if (on) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    });
    $$(".nl").forEach(function (n) { n.classList.toggle("on", !!$(".menu a[aria-current]", n)); });
    window.scrollTo(0, 0);
    $("#sheetnav").classList.remove("open");
    document.title = (target.getAttribute("data-title") || name) + " · Atlas concept";
    $$(".rv", target).forEach(function (el) { el.classList.remove("shown"); });
    animateIn(target);
  }
  function route() { var h = (location.hash || "").replace(/^#\/?/, ""); show(h || cfg.home); }
  window.addEventListener("hashchange", route);

  /* ── in-view animation ─────────────────────────────────────────────────── */
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("shown"); fire(e.target); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }) : null;
  function animateIn(root) {
    $$(".rv, [data-count], [data-bars], [data-ring], [data-prog], [data-spark]", root).forEach(function (el, i) {
      if (el.classList.contains("rv") && !el.style.getPropertyValue("--i")) el.style.setProperty("--i", String(i % 6));
      if (io) { io.unobserve(el); io.observe(el); } else { el.classList.add("shown"); fire(el); }
    });
  }
  function fire(el) {
    if (el.hasAttribute("data-count")) count(el);
    if (el.hasAttribute("data-bars")) bars(el);
    if (el.hasAttribute("data-ring")) ring(el);
    if (el.hasAttribute("data-prog")) { var i = el.firstElementChild || el; setTimeout(function () { i.style.width = el.getAttribute("data-prog") + "%"; }, 80); }
    if (el.hasAttribute("data-spark")) spark(el);
  }
  function count(el) {
    var to = parseFloat(el.getAttribute("data-count")), dec = (el.getAttribute("data-count").split(".")[1] || "").length;
    var pre = el.getAttribute("data-pre") || "", suf = el.getAttribute("data-suf") || "", t0 = null, dur = reduce ? 1 : 1500;
    function step(t) { if (!t0) t0 = t; var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3); el.textContent = pre + (to * e).toFixed(dec).replace(/\B(?=(\d{3})+(?!\d))/g, dec ? "" : ",") + suf; if (p < 1) requestAnimationFrame(step); }
    requestAnimationFrame(step);
  }
  function bars(el) {
    var d = el.getAttribute("data-bars").split(",").map(Number), max = Math.max.apply(null, d), hot = (el.getAttribute("data-hot") || "").split(",");
    if (!el.children.length) el.innerHTML = d.map(function (v, i) { return "<i" + (hot.indexOf(String(i)) > -1 ? ' class="hot"' : "") + "><span>" + v + "</span></i>"; }).join("");
    var h = parseFloat(el.getAttribute("data-h")) || 120; el.style.height = h + "px";
    requestAnimationFrame(function () { $$("i", el).forEach(function (b, i) { setTimeout(function () { b.style.height = (d[i] / max) * 100 + "%"; }, 40 * i); }); });
  }
  function ring(el) {
    var to = parseFloat(el.getAttribute("data-ring")), t0 = null, r = $(".ring", el), lab = $("b", el), suf = el.hasAttribute("data-suf") ? el.getAttribute("data-suf") : "%", show = el.getAttribute("data-show");
    function step(t) { if (!t0) t0 = t; var p = Math.min(1, (t - t0) / (reduce ? 1 : 1300)), e = 1 - Math.pow(1 - p, 3); r.style.setProperty("--v", to * e); if (lab) lab.textContent = show !== null ? show : Math.round(to * e) + suf; if (p < 1) requestAnimationFrame(step); }
    requestAnimationFrame(step);
  }
  function spark(el) {
    var d = el.getAttribute("data-spark").split(",").map(Number), w = 300, h = 60, mx = Math.max.apply(null, d), mn = Math.min.apply(null, d), pts = d.map(function (v, i) { return [(i / (d.length - 1)) * w, h - 6 - ((v - mn) / (mx - mn || 1)) * (h - 14)]; });
    var path = pts.map(function (p, i) { if (!i) return "M" + p[0] + "," + p[1]; var q = pts[i - 1], cx = (q[0] + p[0]) / 2; return "C" + cx + "," + q[1] + " " + cx + "," + p[1] + " " + p[0] + "," + p[1]; }).join(" ");
    el.innerHTML = '<svg class="spark" viewBox="0 0 ' + w + " " + h + '" preserveAspectRatio="none"><defs><linearGradient id="sg" x1="0" x2="1"><stop offset="0" stop-color="#35bbff"/><stop offset="1" stop-color="#ff52b4"/></linearGradient><linearGradient id="sf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0297de" stop-opacity=".35"/><stop offset="1" stop-color="#0297de" stop-opacity="0"/></linearGradient></defs><path class="f" d="' + path + " L" + w + "," + h + " L0," + h + 'Z"/><path class="l" d="' + path + '"/></svg>';
    setTimeout(function () { $(".spark", el).classList.add("go"); }, 60);
  }

  /* ── custom selects ────────────────────────────────────────────────────── */
  function upgradeSelect(s) {
    var wrap = document.createElement("div"); wrap.className = "sel";
    var opts = $$("option", s), cur = opts.filter(function (o) { return o.selected; })[0] || opts[0];
    wrap.innerHTML = '<button type="button" class="sel-btn" aria-haspopup="listbox"><span>' + cur.textContent + '</span><svg viewBox="0 0 12 12"><path d="M2 4l4 4 4-4"/></svg></button><ul class="sel-list" role="listbox">' +
      opts.map(function (o) { return '<li role="option" data-v="' + o.value + '" aria-selected="' + (o === cur) + '">' + o.textContent + "</li>"; }).join("") + "</ul>";
    s.style.display = "none"; s.parentNode.insertBefore(wrap, s); wrap.appendChild(s);
    var btn = $(".sel-btn", wrap);
    btn.addEventListener("click", function (e) { e.stopPropagation(); var o = wrap.classList.contains("open"); $$(".sel.open").forEach(function (x) { x.classList.remove("open"); }); if (!o) wrap.classList.add("open"); });
    $$("li", wrap).forEach(function (li) { li.addEventListener("click", function () { s.value = li.getAttribute("data-v"); $("span", btn).textContent = li.textContent; $$("li", wrap).forEach(function (x) { x.setAttribute("aria-selected", x === li); }); wrap.classList.remove("open"); s.dispatchEvent(new Event("change", { bubbles: true })); }); });
  }
  $$("select.selx").forEach(upgradeSelect);
  document.addEventListener("click", function () { $$(".sel.open").forEach(function (x) { x.classList.remove("open"); }); });

  /* ── global interactions (event delegation) ────────────────────────────── */
  function toast(msg) { var t = document.createElement("div"); t.className = "toast"; t.innerHTML = '<span class="dot-live"></span>' + msg; $("#toasts").appendChild(t); setTimeout(function () { t.style.transition = "all .4s"; t.style.opacity = 0; t.style.transform = "translateY(10px)"; setTimeout(function () { t.remove(); }, 400); }, 2600); }
  window.atlasToast = toast;
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-burger]"); if (t) { $("#sheetnav").classList.toggle("open"); return; }
    if (e.target.closest("[data-theme-btn]")) { setTheme(theme === "dark" ? "light" : "dark"); return; }
    if (e.target.closest("[data-theme-btn-link]")) { e.preventDefault(); setTheme(theme === "dark" ? "light" : "dark"); return; }
    if (e.target.closest("[data-palette]")) { openModal("palette"); return; }
    var o = e.target.closest("[data-open]"); if (o) { e.preventDefault(); openModal(o.getAttribute("data-open")); return; }
    if (e.target.closest("[data-close]") || (e.target.classList && e.target.classList.contains("modal"))) { closeModals(); return; }
    var ts = e.target.closest("[data-toast]"); if (ts) { toast(ts.getAttribute("data-toast")); }
    var seg = e.target.closest(".seg[data-group] button[data-tab]");
    if (seg) { var g = seg.parentNode.getAttribute("data-group"); $$(".seg[data-group='" + g + "'] button").forEach(function (b) { b.classList.toggle("on", b === seg); }); $$(".sub-tab[data-group='" + g + "']").forEach(function (p) { p.classList.toggle("on", p.getAttribute("data-tab") === seg.getAttribute("data-tab")); animateIn(p); }); }
    var chip = e.target.closest(".chips .chip"); if (chip) { var box = chip.parentNode; if (box.classList.contains("single")) { $$(".chip", box).forEach(function (c) { c.classList.toggle("on", c === chip); }); } else { chip.classList.toggle("on"); } if (box.hasAttribute("data-filter-target")) filterCards(box); }
    var sw = e.target.closest(".switch"); if (sw) { sw.setAttribute("aria-checked", sw.getAttribute("aria-checked") !== "true"); }
    var fl = e.target.closest(".flip"); if (fl) fl.classList.toggle("on");
    var op = e.target.closest(".opts .opt"); if (op) { var og = op.parentNode; $$(".opt", og).forEach(function (x) { x.classList.toggle("on", x === op); }); var fb = og.parentNode.querySelector("[data-feedback]"); if (fb) { var ok = op.hasAttribute("data-ok"); fb.innerHTML = ok ? '<span class="badge g">Correct</span> <span class="muted">Nicely done. That is the +1 for method.</span>' : '<span class="badge p">Not quite</span> <span class="muted">Check the mark scheme, then ask Pip to walk through it.</span>'; } }
    var step = e.target.closest("[data-step]"); if (step) { stepTo(step.getAttribute("data-step"), step); }
    var cp = e.target.closest("[data-copy]"); if (cp) { toast("Copied"); }
  });
  function openModal(id) { var m = document.getElementById(id); if (!m) return; m.classList.add("open"); document.body.style.overflow = "hidden"; var i = $("input", m); if (i) setTimeout(function () { i.focus(); }, 60); }
  function closeModals() { $$(".modal.open").forEach(function (m) { m.classList.remove("open"); }); document.body.style.overflow = ""; }
  document.addEventListener("keydown", function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); if ($("#palette")) openModal("palette"); }
    if (e.key === "Escape") { closeModals(); $("#sheetnav").classList.remove("open"); }
  });
  function stepTo(n, el) { var host = el.closest("[data-steps]"); if (!host) return; $$("[data-stepbody]", host).forEach(function (b) { b.classList.toggle("on", b.getAttribute("data-stepbody") === n); b.style.display = b.getAttribute("data-stepbody") === n ? "block" : "none"; }); $$(".steps i", host).forEach(function (i, k) { i.classList.toggle("on", k < Number(n)); }); }
  $$("[data-steps]").forEach(function (h) { stepTo("1", h.firstElementChild); });
  function filterCards(box) { var tgt = document.getElementById(box.getAttribute("data-filter-target")); if (!tgt) return; var on = $$(".chip.on", box).map(function (c) { return c.getAttribute("data-f"); }).filter(Boolean); $$("[data-tags]", tgt).forEach(function (c) { var tags = c.getAttribute("data-tags").split(" "); c.style.display = !on.length || on.every(function (f) { return tags.indexOf(f) > -1; }) ? "" : "none"; }); }
  $$("input[data-filter]").forEach(function (inp) { inp.addEventListener("input", function () { var q = inp.value.toLowerCase(); $$("#" + inp.getAttribute("data-filter") + " [data-row]").forEach(function (r) { r.style.display = r.textContent.toLowerCase().indexOf(q) > -1 ? "" : "none"; }); }); });

  /* ── command palette ───────────────────────────────────────────────────── */
  if (cfg.portal !== "landing") {
    var pal = document.createElement("div"); pal.className = "modal palette"; pal.id = "palette";
    var items = []; cfg.nav.forEach(function (g) { (g.items || [g]).forEach(function (it) { items.push(it); }); });
    pal.innerHTML = '<div class="box"><input class="in" placeholder="Jump to a page, subject or tool…" aria-label="Search"><ul>' + items.map(function (it) { return '<li><a href="' + pageHref(it) + '" data-close><span>' + it.label + '</span><span class="mono">' + (it.d ? it.d.slice(0, 28) : "go") + "</span></a></li>"; }).join("") + "</ul></div>";
    document.body.appendChild(pal);
    $("input", pal).addEventListener("input", function (e) { var q = e.target.value.toLowerCase(); $$("li", pal).forEach(function (li) { li.style.display = li.textContent.toLowerCase().indexOf(q) > -1 ? "" : "none"; }); });
  }

  /* ── pointer effects ───────────────────────────────────────────────────── */
  document.addEventListener("pointermove", function (e) {
    var c = e.target.closest && e.target.closest(".card");
    if (c) { var r = c.getBoundingClientRect(); c.style.setProperty("--mx", e.clientX - r.left + "px"); c.style.setProperty("--my", e.clientY - r.top + "px"); }
    var l = e.target.closest && e.target.closest(".laptop");
    if (l && !reduce) { var b = l.getBoundingClientRect(), x = (e.clientX - b.left) / b.width - 0.5, y = (e.clientY - b.top) / b.height - 0.5; l.style.setProperty("--ry", -10 + x * 10 + "deg"); l.style.setProperty("--rx", 8 - y * 8 + "deg"); }
  }, { passive: true });

  /* ── Pip chat demo ─────────────────────────────────────────────────────── */
  $$("[data-chat]").forEach(function (f) {
    var log = document.getElementById(f.getAttribute("data-chat")), inp = $("input,textarea", f);
    var replies = ["Good question. Start with what the command term wants: <b>explain</b> means a cause and a consequence, not just a fact. Want me to model one?", "Let's break it down in three beats: define it, link it to the context, then evaluate. I'll draft the first line and you finish it.", "Here's a quick memory hook: <b>OIL RIG</b>, oxidation is loss, reduction is gain. Try the next question and I'll check your working."];
    var n = 0;
    f.addEventListener("submit", function (e) {
      e.preventDefault(); var v = inp.value.trim(); if (!v) return;
      var m = document.createElement("div"); m.className = "msg me"; m.textContent = v; log.appendChild(m); inp.value = "";
      var t = document.createElement("div"); t.className = "msg pip typing"; t.innerHTML = "<i></i><i></i><i></i>"; log.appendChild(t); t.scrollIntoView({ block: "nearest", behavior: "smooth" });
      setTimeout(function () { t.className = "msg pip"; t.innerHTML = replies[n++ % replies.length]; t.scrollIntoView({ block: "nearest", behavior: "smooth" }); }, reduce ? 50 : 1200);
    });
    $$("[data-say]").forEach(function (b) { b.addEventListener("click", function () { inp.value = b.getAttribute("data-say"); f.requestSubmit(); }); });
  });

  /* ── timer ─────────────────────────────────────────────────────────────── */
  $$("[data-timer]").forEach(function (el) { var s = Number(el.getAttribute("data-timer")); setInterval(function () { s = Math.max(0, s - 1); el.textContent = String(Math.floor(s / 3600)).padStart(2, "0") + ":" + String(Math.floor((s % 3600) / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); }, 1000); });

  /* ── particle orb (Pip) ── light: one fillStyle per colour group, fillRect dots, ~30fps, paused off-screen ── */
  $$("canvas.orb").forEach(function (cv) {
    var ctx = cv.getContext("2d"), N = Math.min(Number(cv.getAttribute("data-n")) || 900, 1100), pts = [], mx = 0, my = 0, t = 0, w = 0, h = 0, vis = true, last = 0, dpr = 1;
    var cols = ["2,151,222", "216,57,149", "255,122,61"], groups = [[], [], []];
    for (var i = 0; i < N; i++) { var u = Math.random() * 2 - 1, a = Math.random() * Math.PI * 2, r = Math.sqrt(1 - u * u), k = Math.random(); var p = { x: r * Math.cos(a), y: u, z: r * Math.sin(a), s: Math.random() }; groups[k < 0.6 ? 0 : k < 0.9 ? 1 : 2].push(p); }
    function size() { w = Math.max(1, cv.parentNode.clientWidth); h = Math.max(1, cv.parentNode.clientHeight); cv.style.width = w + "px"; cv.style.height = h + "px"; cv.width = w * dpr; cv.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    size(); window.addEventListener("resize", size);
    window.addEventListener("pointermove", function (e) { mx = (e.clientX / innerWidth - 0.5) * 2; my = (e.clientY / innerHeight - 0.5) * 2; }, { passive: true });
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { vis = es[0].isIntersecting; }).observe(cv);
    function draw() {
      ctx.clearRect(0, 0, w, h);
      var R = Math.min(w, h) * (Number(cv.getAttribute("data-r")) || 0.33), cx = w / 2, cy = h / 2, ry = t + mx * 0.4, rx = my * 0.3 + Math.sin(t) * 0.15, cyy = Math.cos(ry), syy = Math.sin(ry), cxx = Math.cos(rx), sxx = Math.sin(rx), boost = theme === "light" ? 1.3 : 1;
      for (var g = 0; g < 3; g++) {
        ctx.fillStyle = "rgb(" + cols[g] + ")"; var arr = groups[g];
        for (var i = 0; i < arr.length; i++) {
          var p = arr[i], wob = 1 + 0.16 * Math.sin(p.x * 3 + t * 6) * Math.cos(p.y * 3 - t * 4), x = p.x * wob, y = p.y * wob, z = p.z * wob;
          var x1 = x * cyy - z * syy, z1 = x * syy + z * cyy, y1 = y * cxx - z1 * sxx, z2 = y * sxx + z1 * cxx, d = 1 / (1.8 - z2 * 0.5), s = (0.9 + p.s * 1.4) * d * 1.3;
          ctx.globalAlpha = Math.min(1, (0.25 + (z2 + 1) * 0.38) * (0.5 + p.s * 0.5) * boost);
          ctx.fillRect(cx + x1 * R * d * 1.6, cy + y1 * R * d * 1.6, s, s);
        }
      }
      ctx.globalAlpha = 1;
    }
    function frame(ts) {
      requestAnimationFrame(frame);
      if (!vis || document.hidden || ts - last < 33) return;
      if (cv.parentNode.clientWidth !== w || cv.parentNode.clientHeight !== h) size();
      last = ts; t += 0.007; draw();
    }
    if (reduce) { t = 1; size(); draw(); window.addEventListener('hashchange', function () { setTimeout(function () { size(); draw(); }, 80); }); } else requestAnimationFrame(frame);
  });

  /* ── boot ──────────────────────────────────────────────────────────────── */
  $$(".words").forEach(function (el) { var i = 0; el.innerHTML = el.innerHTML.replace(/(<em>[\s\S]*?<\/em>)|([^<\s]+)/g, function (m, em, w) { return em ? '<span style="--w:' + i++ + '">' + em + "</span>" : '<span style="--w:' + i++ + '">' + w + "</span>"; }).replace(/<\/span>\s*<span/g, "</span> <span"); });
  route();
})();
