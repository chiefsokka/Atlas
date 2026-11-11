/* Atlas · LUX layer behaviours: intro curtain, page wipe, cursor comet, magnetic buttons, armillary globe, lens, stacked salons, seals, sparkles, scramble. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = window.matchMedia && matchMedia("(hover:hover) and (pointer:fine)").matches;
  var root = document.documentElement;
  function mk(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html) e.innerHTML = html; return e; }
  function lerp(a, b, t) { return a + (b - a) * t; }

  /* ── intro curtain (once per session) ───────────────────────────────── */
  var seen = false; try { seen = sessionStorage.getItem("lux-intro") === "1"; } catch (e) {}
  if (/[?&]intro/.test(location.search)) seen = false;
  if (!seen && !reduce) {
    root.classList.add("lux-hold");
    var st = document.createElement("style"); st.textContent = ".lux-hold .words span{animation-play-state:paused!important}"; document.head.appendChild(st);
    var intro = mk("div", "lux-intro", '<div class="half t"></div><div class="half b"></div><div class="mid"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="54"/><circle cx="60" cy="60" r="54" transform="scale(1 .42)" style="transform-origin:60px 60px"/><circle cx="60" cy="60" r="54" transform="scale(.42 1)" style="transform-origin:60px 60px"/></svg><b>ATLAS</b><i id="luxpct">0%</i></div>');
    document.body.appendChild(intro);
    var pct = $("#luxpct", intro), p0 = performance.now();
    (function tick(now) {
      var k = Math.min(1, (now - p0) / 1500); pct.textContent = Math.round(k * k * (3 - 2 * k) * 100) + "%";
      if (k < 1) requestAnimationFrame(tick); else {
        intro.classList.add("go"); root.classList.remove("lux-hold"); st.remove();
        setTimeout(function () { intro.remove(); }, 1300);
        try { sessionStorage.setItem("lux-intro", "1"); } catch (e) {}
      }
    })(p0);
  }

  /* ── scroll progress ───────────────────────────────────────────────── */
  var prog = mk("div", "lux-prog"); document.body.appendChild(prog);

  /* ── page wipe on route change ─────────────────────────────────────── */
  var wipe = mk("div", "lux-wipe"); document.body.appendChild(wipe);
  var firstHash = true;
  window.addEventListener("hashchange", function () {
    if (reduce) return;
    wipe.classList.remove("run"); void wipe.offsetWidth; wipe.classList.add("run");
    setTimeout(function () { enhance(); }, 60);
  });

  /* ── cursor comet ──────────────────────────────────────────────────── */
  if (fine && !reduce) {
    var cur = mk("div", "lux-cur"), dot = mk("div", "lux-dot"), trail = [], tc = ["#35bbff", "#ff52b4", "#ff7a3d", "#f3dcae"];
    document.body.appendChild(cur); document.body.appendChild(dot);
    for (var i = 0; i < 9; i++) { var t = mk("div", "lux-trail"); t.style.background = tc[i % 4]; t.style.boxShadow = "0 0 10px " + tc[i % 4]; document.body.appendChild(t); trail.push({ el: t, x: 0, y: 0 }); }
    var mx = -100, my = -100, cx = -100, cy = -100;
    window.addEventListener("pointermove", function (e) { mx = e.clientX; my = e.clientY; cur.classList.add("on"); dot.classList.add("on"); dot.style.transform = "translate(" + mx + "px," + my + "px)"; }, { passive: true });
    document.addEventListener("pointerleave", function () { cur.classList.remove("on"); dot.classList.remove("on"); });
    document.addEventListener("pointerover", function (e) { cur.classList.toggle("hov", !!(e.target.closest && e.target.closest("a,button,.btn,summary,.chip,.flip,select,input,textarea,.sel-btn"))); });
    (function loop() {
      cx = lerp(cx, mx, 0.2); cy = lerp(cy, my, 0.2); cur.style.transform = "translate(" + cx + "px," + cy + "px)";
      var px = cx, py = cy;
      for (var i = 0; i < trail.length; i++) {
        var tr = trail[i]; tr.x = lerp(tr.x, px, 0.34 - i * 0.02); tr.y = lerp(tr.y, py, 0.34 - i * 0.02); px = tr.x; py = tr.y;
        var s = 1 - i / trail.length; tr.el.style.opacity = cur.classList.contains("on") ? (0.55 * s).toFixed(2) : 0; tr.el.style.transform = "translate(" + tr.x + "px," + tr.y + "px) scale(" + s.toFixed(2) + ")";
      }
      requestAnimationFrame(loop);
    })();
  }

  /* ── magnetic buttons ──────────────────────────────────────────────── */
  if (fine && !reduce) document.addEventListener("pointermove", function (e) {
    var b = e.target.closest && e.target.closest(".btn.lg, .btn.grad, .btn.solid");
    $$(".btn.mag").forEach(function (m) { if (m !== b) { m.classList.remove("mag"); m.style.translate = ""; } });
    if (!b) return; var r = b.getBoundingClientRect();
    b.classList.add("mag"); b.style.translate = ((e.clientX - r.left - r.width / 2) * 0.22).toFixed(1) + "px " + ((e.clientY - r.top - r.height / 2) * 0.32).toFixed(1) + "px";
  }, { passive: true });

  /* ── foil cards ────────────────────────────────────────────────────── */
  document.addEventListener("pointermove", function (e) {
    var c = e.target.closest && e.target.closest(".foil"); if (!c) return;
    var r = c.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
    c.style.setProperty("--mx", x + "px"); c.style.setProperty("--my", y + "px"); c.style.setProperty("--fa", Math.round(x / r.width * 360));
  }, { passive: true });

  /* ── enhancers (idempotent; rerun on route) ────────────────────────── */
  var SEAL = '<svg viewBox="0 0 124 124"><defs><path id="sl%ID%" d="M62,62 m-47,0 a47,47 0 1,1 94,0 a47,47 0 1,1 -94,0"/></defs><text><textPath href="#sl%ID%">Atlas · IB MYP · Revision atelier · Est. 2026 ·</textPath></text></svg>';
  var sid = 0;
  var sc = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
  function scramble(el) {
    if (el._sc || reduce) return; el._sc = 1; var txt = el.textContent, n = 0, L = txt.length;
    var iv = setInterval(function () {
      n += Math.max(1, Math.ceil(L / 16)); var out = "";
      for (var i = 0; i < L; i++) out += i < n || txt[i] === " " ? txt[i] : sc[Math.floor(Math.random() * sc.length)];
      el.textContent = out; if (n >= L) { clearInterval(iv); el.textContent = txt; }
    }, 40);
  }
  var sio = "IntersectionObserver" in window ? new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { scramble(e.target); sio.unobserve(e.target); } }); }, { threshold: 0.6 }) : null;
  function enhance() {
    $$(".page .head").forEach(function (h) { if (!$(".seal", h)) { var s = mk("div", "seal", SEAL.replace(/%ID%/g, ++sid)); h.appendChild(s); } });
    $$(".card.glow, .card[class*='fill-'], .card.foil-on").forEach(function (c) { if (!c.classList.contains("foil")) { c.classList.add("foil"); c.appendChild(mk("span", "foil-s")); } });
    if (sio) $$(".eyebrow").forEach(function (e) { if (!e._so && !e.children.length) { e._so = 1; sio.observe(e); } });
    $$(".seal[data-auto]").forEach(function (s) { if (!s.firstChild) s.innerHTML = SEAL.replace(/%ID%/g, ++sid); });
  }

  /* ── sparkles ──────────────────────────────────────────────────────── */
  $$("[data-sparkle]").forEach(function (h) {
    var n = Number(h.getAttribute("data-sparkle")) || 14;
    for (var i = 0; i < n; i++) { var s = mk("i", "spk"); s.style.left = (Math.random() * 96 + 2) + "%"; s.style.top = (Math.random() * 90 + 4) + "%"; s.style.animationDelay = (Math.random() * 3.4) + "s"; s.style.animationDuration = (2.6 + Math.random() * 2.6) + "s"; var z = 8 + Math.random() * 12; s.style.width = s.style.height = z + "px"; h.appendChild(s); }
  });

  /* ── floating cards parallax ───────────────────────────────────────── */
  var fls = $$(".fl");
  if (fls.length && fine && !reduce) window.addEventListener("pointermove", function (e) {
    var x = e.clientX / innerWidth - 0.5, y = e.clientY / innerHeight - 0.5;
    fls.forEach(function (f, i) { var k = (i % 2 ? -1 : 1) * (18 + i * 6); f.style.transform = "translate(" + (x * k).toFixed(1) + "px," + (y * k * 0.8).toFixed(1) + "px) rotate(" + (x * (i % 2 ? -3 : 3)).toFixed(2) + "deg)"; });
  }, { passive: true });

  /* ── armillary globe ───────────────────────────────────────────────── */
  $$("canvas.arm").forEach(function (cv) {
    var ctx = cv.getContext("2d"), w = 0, h = 0, dpr = Math.min(window.devicePixelRatio || 1, 2), vis = true, last = 0, t = 0, px = 0, py = 0, tx = 0, ty = 0;
    var labels = (cv.getAttribute("data-labels") || "Mathematics,Sciences,Language,Design,Humanities,Arts,Pip,Criterion D").split(",");
    var rings = [
      { rx: 1.2, ry: 0, rz: 0.2, R: 1, col: "243,220,174", a: 0.85 }, { rx: 0.3, ry: 0.9, rz: 0, R: 1, col: "53,187,255", a: 0.7 },
      { rx: 1.5, ry: 2.1, rz: 0.8, R: 1, col: "255,82,180", a: 0.6 }, { rx: 0.15, ry: 0, rz: 0, R: 1.1, col: "243,220,174", a: 0.22 }
    ];
    var beads = [{ ring: 0, sp: 0.9, ph: 0, c: "#f3dcae" }, { ring: 1, sp: -0.7, ph: 2, c: "#35bbff" }, { ring: 2, sp: 1.1, ph: 4, c: "#ff52b4" }, { ring: 0, sp: -0.5, ph: 3.2, c: "#ff7a3d" }, { ring: 3, sp: 0.4, ph: 1, c: "#ffffff" }, { ring: 1, sp: 0.6, ph: 5, c: "#ff52b4" }];
    function size() { w = Math.max(1, cv.parentNode.clientWidth); h = Math.max(1, cv.parentNode.clientHeight); cv.width = w * dpr; cv.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    size(); window.addEventListener("resize", size);
    window.addEventListener("pointermove", function (e) { tx = (e.clientX / innerWidth - 0.5) * 2; ty = (e.clientY / innerHeight - 0.5) * 2; }, { passive: true });
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { vis = es[0].isIntersecting; }).observe(cv);
    function P(r, a, gy, gx) {
      var x = Math.cos(a) * r.R, y = Math.sin(a) * r.R, z = 0, c, s, t1;
      c = Math.cos(r.rz); s = Math.sin(r.rz); t1 = x * c - y * s; y = x * s + y * c; x = t1;
      c = Math.cos(r.rx); s = Math.sin(r.rx); t1 = y * c - z * s; z = y * s + z * c; y = t1;
      c = Math.cos(r.ry + gy); s = Math.sin(r.ry + gy); t1 = x * c + z * s; z = -x * s + z * c; x = t1;
      c = Math.cos(gx); s = Math.sin(gx); t1 = y * c - z * s; z = y * s + z * c; y = t1;
      return [x, y, z];
    }
    function scr(p, S, cx, cy) { var d = 1 / (1.8 - p[2] * 0.5); return [cx + p[0] * S * d, cy + p[1] * S * d, d, p[2]]; }
    function draw() {
      ctx.clearRect(0, 0, w, h); px = lerp(px, tx, 0.04); py = lerp(py, ty, 0.04);
      var S = Math.min(w, h) * 0.58, cx = w / 2, cy = h * 0.47, gy = t * 0.45 + px * 0.5, gx = 0.35 + py * 0.25;
      ctx.lineWidth = 1;
      rings.forEach(function (r) {
        var fr = new Path2D(), bk = new Path2D(), N = 72, prev = null;
        for (var i = 0; i <= N; i++) {
          var q = scr(P(r, i / N * 6.2832, gy, gx), S, cx, cy);
          if (prev) { var path = q[3] > 0 ? fr : bk; path.moveTo(prev[0], prev[1]); path.lineTo(q[0], q[1]); }
          prev = q;
        }
        ctx.strokeStyle = "rgba(" + r.col + "," + (r.a * 0.28) + ")"; ctx.stroke(bk);
        ctx.strokeStyle = "rgba(" + r.col + "," + r.a + ")"; ctx.stroke(fr);
      });
      beads.forEach(function (b) {
        var r = rings[b.ring];
        for (var k = 11; k >= 0; k--) {
          var q = scr(P(r, t * b.sp * 1.6 + b.ph - k * 0.045 * Math.sign(b.sp), gy, gx), S, cx, cy), al = (1 - k / 12) * (0.35 + 0.65 * (q[3] + 1) / 2);
          ctx.globalAlpha = k === 0 ? 0.18 * al : 0.55 * al; ctx.fillStyle = b.c;
          ctx.beginPath(); ctx.arc(q[0], q[1], k === 0 ? 9 : 2.4 * (1 - k / 14) * q[2] * 1.8, 0, 6.2832); ctx.fill();
          if (k === 0) { ctx.globalAlpha = 1; ctx.beginPath(); ctx.arc(q[0], q[1], 2.8 * q[2] * 1.8, 0, 6.2832); ctx.fill(); }
        }
      });
      ctx.globalAlpha = 1;
      var LR = { rx: 1.38, ry: 0.15, rz: -0.15, R: 1.34 };
      ctx.textAlign = "center"; ctx.textBaseline = "middle";
      var n = labels.length;
      for (var i = 0; i < n; i++) {
        var q = scr(P(LR, i / n * 6.2832 + t * 0.55, gy * 0.6, gx * 0.8), S, cx, cy), al = 0.18 + 0.82 * (q[3] + 1.35) / 2.7;
        ctx.globalAlpha = Math.max(0.08, Math.min(1, al)); var fs = Math.round(10 + q[2] * 7);
        ctx.font = "500 " + fs + "px 'JetBrains Mono', monospace"; ctx.fillStyle = q[3] > 0 ? "#f3dcae" : "#7f96a6";
        ctx.fillText(labels[i].toUpperCase().split("").join(String.fromCharCode(8202)), q[0], q[1]);
        ctx.fillStyle = q[3] > 0 ? "#ff52b4" : "#4a6070"; ctx.beginPath(); ctx.arc(q[0], q[1] - fs * 1.4, 1.6, 0, 6.2832); ctx.fill();
      }
      ctx.globalAlpha = 1;
    }
    function frame(ts) { requestAnimationFrame(frame); if (!vis || document.hidden || ts - last < 33) return; if (cv.parentNode.clientWidth !== w || cv.parentNode.clientHeight !== h) size(); last = ts; t += 0.011; draw(); }
    if (reduce) { t = 1; size(); draw(); } else requestAnimationFrame(frame);
  });

  /* ── lens ──────────────────────────────────────────────────────────── */
  $$(".lens").forEach(function (L) {
    var tx = 0, ty = 0, x = 0, y = 0, r = 0, tr = 0, run = false;
    function set() { L.style.setProperty("--lx", x + "px"); L.style.setProperty("--ly", y + "px"); L.style.setProperty("--lr", r + "px"); }
    function loop() { x = lerp(x, tx, 0.22); y = lerp(y, ty, 0.22); r = lerp(r, tr, 0.12); set(); if (L.classList.contains("on") || r > 1) requestAnimationFrame(loop); else run = false; }
    L.addEventListener("pointermove", function (e) { var b = L.getBoundingClientRect(); tx = e.clientX - b.left; ty = e.clientY - b.top; if (!L.classList.contains("on")) { x = tx; y = ty; } L.classList.add("on"); tr = 170; if (!run) { run = true; requestAnimationFrame(loop); } });
    L.addEventListener("pointerleave", function () { L.classList.remove("on"); tr = 0; });
    set();
  });

  /* ── stacked salons + progress ─────────────────────────────────────── */
  var chaps = $$(".chap"), tick = false;
  function onScroll() {
    tick = false;
    var max = document.documentElement.scrollHeight - innerHeight; prog.style.transform = "scaleX(" + (max > 0 ? Math.min(1, scrollY / max) : 0).toFixed(4) + ")";
    for (var i = 0; i < chaps.length - 1; i++) {
      var a = chaps[i], b = chaps[i + 1]; if (!a.offsetParent) continue;
      var ar = a.getBoundingClientRect(), br = b.getBoundingClientRect(), k = Math.max(0, Math.min(1, 1 - (br.top - ar.top) / ar.height));
      a.style.transform = "scale(" + (1 - k * 0.06).toFixed(4) + ")";
    }
  }
  window.addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(onScroll); } }, { passive: true });
  window.addEventListener("hashchange", function () { setTimeout(function () { chaps = $$(".chap"); onScroll(); }, 80); });

  enhance(); onScroll();
})();
