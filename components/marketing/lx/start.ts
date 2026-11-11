// @ts-nocheck
/* eslint-disable */
import { attachTilt } from "@/lib/tilt";
/**
 * Behaviour for the landing v2 markup (.lx). Ported from landing-redesign/index.html.
 * Everything is scoped to the root and fully torn down by the returned cleanup function.
 * The page is complete and readable without it (content is server-rendered).
 */
export function startLandingV2(root: HTMLElement): () => void {
  const $ = (s, r?) => (r || root).querySelector(s);
  const $$ = (s, r?) => Array.prototype.slice.call((r || root).querySelectorAll(s));
  const doc = document.documentElement;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const cleanups = [];
  const on = (el, type, fn, opt?) => { el.addEventListener(type, fn, opt); cleanups.push(() => el.removeEventListener(type, fn, opt)); };
  const observe = (o) => { cleanups.push(() => o.disconnect()); return o; };
  let alive = true;
  cleanups.push(() => { alive = false; });

  /* reveal once */
  const io = observe(new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px 45% 0px" }));
  $$(".rv").forEach((el, i) => { el.style.transitionDelay = (i % 4) * 40 + "ms"; io.observe(el); });
  $$("#subs .rv").forEach((el, i) => { el.style.transitionDelay = i * 40 + "ms"; });

  /* tools tabs */
  const tabs = $$("#tabs button"), panes = $$("#stage .pane");
  const show = (i) => { tabs.forEach((t, j) => { t.setAttribute("aria-selected", String(j === i)); t.tabIndex = j === i ? 0 : -1; }); panes.forEach((p, j) => p.classList.toggle("on", j === i)); };
  tabs.forEach((t, i) => {
    on(t, "click", () => show(i));
    on(t, "keydown", (e) => { const k = e.key === "ArrowDown" ? 1 : e.key === "ArrowUp" ? -1 : 0; if (k) { e.preventDefault(); const n = (i + k + tabs.length) % tabs.length; show(n); tabs[n].focus(); } });
  });
  if (tabs.length) show(0);

  /* 6,850 counter (once) */
  const fig = $("#fig");
  if (fig) {
    const fio = observe(new IntersectionObserver((es) => {
      if (!es[0].isIntersecting) return; fio.disconnect(); if (reduce) return;
      const t0 = performance.now(), to = 6850;
      const f = (t) => { if (!alive) return; const k = Math.min(1, (t - t0) / 1100), v = Math.round(to * (1 - Math.pow(1 - k, 4))); fig.textContent = v.toLocaleString("en-US"); if (k < 1) requestAnimationFrame(f); };
      requestAnimationFrame(f);
    }));
    fio.observe(fig);
  }

  /* planner */
  const w = $("#weeks"), h = $("#hours"), n = $("#n");
  if (w && h && n) {
    const fmt = (x) => { const m = Math.round(x * 60), H = Math.floor(m / 60), M = m % 60; return H ? H + " h" + (M ? " " + M + " min" : "") : M + " min"; };
    const calc = () => {
      const W = +w.value, Hh = +h.value, N = +n.value, t = W * Hh;
      $("#o-weeks").textContent = W; $("#o-hours").textContent = Hh; $("#o-n").textContent = N;
      $("#tot").textContent = t + " h"; $("#per").textContent = fmt(Hh / N);
      [0.35, 0.3, 0.2, 0.15].forEach((f, i) => { const el = $("#l" + (i + 1)); if (el) el.textContent = fmt(t * f); });
    };
    [w, h, n].forEach((e) => on(e, "input", calc)); calc();
  }

  /* faq */
  const faq = $("#faq");
  if (faq) on(faq, "click", (e) => { const b = e.target.closest(".q>button"); if (!b) return; const q = b.parentNode, o = !q.classList.contains("open"); q.classList.toggle("open", o); b.setAttribute("aria-expanded", String(o)); });

  /* ATLAS footer: each letter rolls through the alphabet and settles (once, on view) */
  const mega = $("#mega");
  if (mega && !mega.childElementCount) {
    const word = "ATLAS", A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    word.split("").forEach((L, i) => {
      const cnt = 9 + i * 3; let s = "";
      for (let k = 0; k < cnt; k++) s += "<i>" + A[(Math.random() * 26) | 0] + "</i>";
      s += "<i>" + L + "</i>";
      const ch = document.createElement("span"); ch.className = "ch"; ch.setAttribute("aria-hidden", "true");
      ch.innerHTML = '<span class="col" style="--dl:' + i * 130 + "ms;--d:" + (1500 + i * 220) + 'ms">' + s + "</span>";
      mega.appendChild(ch);
    });
    const cols = $$(".col", mega);
    const go = () => cols.forEach((c) => { const k = c.children.length - 1; c.style.transform = "translateY(calc(-" + k + " * 1em))"; });
    if (reduce) { cols.forEach((c) => (c.style.transition = "none")); go(); }
    else {
      const mio = observe(new IntersectionObserver((es) => { if (es[0].isIntersecting) { mio.disconnect(); requestAnimationFrame(() => requestAnimationFrame(go)); } }, { threshold: 0.35 }));
      mio.observe(mega);
    }
  }

  /* ═════════ The question orb ═════════ */
  const cv = $("#orb");
  if (cv) {
    const ctx = cv.getContext("2d"), hint = $("#hint"), solvedEl = $("#solved");
    const probe = document.createElement("i"); probe.style.cssText = "position:absolute;visibility:hidden;pointer-events:none"; root.appendChild(probe);
    cleanups.push(() => probe.remove());
    const col = (v) => { probe.style.color = "var(" + v + ")"; return getComputedStyle(probe).color; };
    const rgba = (c, a) => { const m = (c.match(/[\d.]+/g) || [0, 0, 0]); return "rgba(" + m[0] + "," + m[1] + "," + m[2] + "," + a + ")"; };
    let C = {};
    const readCols = () => { C = { a: col("--lx-a"), a2: col("--lx-a2"), a3: col("--lx-a3"), ink: col("--lx-ink"), bg: col("--lx-bg"), b1: col("--lx-b1") }; };
    readCols();
    const mo = observe(new MutationObserver(() => { setTimeout(readCols, 60); setTimeout(readCols, 1100); }));
    mo.observe(doc, { attributes: true, attributeFilter: ["data-palette", "class"] });

    let W = 0, H = 0, dpr = 1;
    const size = () => { const r = cv.getBoundingClientRect(); dpr = Math.min(devicePixelRatio || 1, 2); W = r.width; H = r.height; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); };
    size(); on(window, "resize", size);

    const LABELS = ["Sodium · 11", "[3 marks]", "Criterion B", "x² + 2x − 8", "H₂O", "6,850", "Sciences", "Design", "Mathematics", "Arts", "C₆H₁₂O₆", "Investigating", "sin θ", "Humanities", "Mass no. 23", "Reflecting", "Flashcards", "Language & Lit", "y = mx + c", "Knowing", "PE & Health", "Isotope", "Topical Qs", "Video solution", "Level 7", "a² + b² = c²", "Languages", "Plan: 80 h", "π", "Mark scheme", "Atomic no.", "Processing", "AI tutor", "Coursework"];
    const N = LABELS.length, pts = [], ga = Math.PI * (3 - Math.sqrt(5));
    for (let i = 0; i < N; i++) { const y = 1 - (i / (N - 1)) * 2, r = Math.sqrt(1 - y * y), th = ga * i; pts.push({ x: Math.cos(th) * r, y, z: Math.sin(th) * r, l: LABELS[i], k: i % 3, ph: Math.random() * 6.28 }); }

    let ay = 0.6, ax = -0.25, vy = reduce ? 0 : 0.004, vx = 0, drag = false, lx = 0, ly = 0, tx = 0, ty = 0, inView = true, t0 = performance.now(), solveT = -1, solved = 0, moved = 0, raf = 0;
    const floaters = [], sparks = [];

    const solve = (n) => {
      if (solveT >= 0) return; solveT = 0; solved += n; solvedEl.textContent = solved;
      solvedEl.classList.add("pop"); setTimeout(() => solvedEl.classList.remove("pop"), 220);
      hint.textContent = n === 3 ? "Full marks, first try." : "Got there, +" + n + ". Try another.";
      for (let i = 0; i < 26; i++) { const a = Math.random() * 6.28, s = 1.5 + Math.random() * 3.5; sparks.push({ x: 0, y: 0, vx: Math.cos(a) * s, vy: Math.sin(a) * s, l: 1, c: i % 3 }); }
      floaters.push({ t: 0, txt: "+" + n });
    };

    const Q = [
      { s: "Sciences · Atomic structure", q: "An atom of sodium has atomic number 11 and mass number 23. How many neutrons does it have?", o: ["11", "12", "23"], a: 1, why: "Neutrons = mass number − atomic number = 23 − 11 = 12." },
      { s: "Mathematics · Algebra", q: "Solve x² + 2x − 8 = 0.", o: ["x = 2 or x = −4", "x = −2 or x = 4", "x = 8 or x = −1"], a: 0, why: "(x − 2)(x + 4) = 0, so x = 2 or x = −4." },
      { s: "Mathematics · Graphs", q: "What is the gradient of y = 3x + 5?", o: ["5", "3", "8"], a: 1, why: "In y = mx + c, the gradient is m, so 3." },
      { s: "Sciences · Chemistry", q: "Which particle in an atom carries a negative charge?", o: ["Proton", "Neutron", "Electron"], a: 2, why: "Electrons are negative; protons are positive; neutrons are neutral." },
      { s: "Individuals & Societies · Economics", q: "What does GDP measure?", o: ["Total value of goods and services produced", "The number of people in work", "The price of imports"], a: 0, why: "Gross domestic product is the total value of goods and services a country produces." },
    ];
    let qi = -1, tries = 0, open = false;
    const qEl = $("#quiz"), qo = $("#qo"), qf = $("#qf");
    const closeQ = () => { qEl.removeAttribute("data-on"); setTimeout(() => { qEl.hidden = true; open = false; }, 220); };
    const answer = (b, i) => {
      const q = Q[qi];
      if (i === q.a) {
        b.classList.add("ok"); Array.prototype.forEach.call(qo.children, (x) => (x.disabled = true));
        const pts = tries === 0 ? 3 : 1; qf.innerHTML = "<b>+" + pts + " marks.</b> " + q.why; solve(pts); setTimeout(closeQ, 2400);
      } else { tries++; b.classList.remove("no"); void b.offsetWidth; b.classList.add("no"); b.disabled = true; qf.textContent = "Not quite. Have another look."; }
    };
    const openQ = () => {
      if (open) return; open = true; qi = (qi + 1) % Q.length; const q = Q[qi]; tries = 0;
      $("#qs").textContent = q.s; $("#qt").textContent = q.q; qf.innerHTML = ""; qo.innerHTML = "";
      q.o.forEach((txt, i) => { const b = document.createElement("button"); b.type = "button"; b.textContent = txt; b.addEventListener("click", () => answer(b, i)); qo.appendChild(b); });
      qEl.hidden = false; requestAnimationFrame(() => { qEl.setAttribute("data-on", ""); qo.firstChild.focus({ preventScroll: true }); });
      hint.textContent = "Pick an answer";
    };
    on(document, "keydown", (e) => { if (e.key === "Escape" && open) closeQ(); });
    on(document, "pointerdown", (e) => { if (open && !qEl.contains(e.target) && e.target !== cv) closeQ(); });

    on(cv, "pointerdown", (e) => { drag = true; moved = 0; lx = e.clientX; ly = e.clientY; try { cv.setPointerCapture(e.pointerId); } catch (_) {} });
    on(cv, "pointermove", (e) => {
      const r = cv.getBoundingClientRect(); tx = ((e.clientX - r.left) / r.width - 0.5) * 2; ty = ((e.clientY - r.top) / r.height - 0.5) * 2;
      if (drag) { const dx = e.clientX - lx, dy = e.clientY - ly; lx = e.clientX; ly = e.clientY; moved += Math.abs(dx) + Math.abs(dy); ay += dx * 0.006; ax = Math.max(-1.1, Math.min(1.1, ax + dy * 0.006)); vy = dx * 0.0018; vx = dy * 0.0012; }
    });
    on(cv, "pointerup", () => { drag = false; if (moved < 6) openQ(); });
    on(cv, "pointercancel", () => { drag = false; });
    on(cv, "pointerleave", () => { tx = 0; ty = 0; });
    on(cv, "keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openQ(); } });
    const vio = observe(new IntersectionObserver((es) => { inView = es[0].isIntersecting; })); vio.observe(cv);

    const rr2 = (x, y, w2, h2, r) => { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w2, y, x + w2, y + h2, r); ctx.arcTo(x + w2, y + h2, x, y + h2, r); ctx.arcTo(x, y + h2, x, y, r); ctx.arcTo(x, y, x + w2, y, r); ctx.closePath(); };
    const frame = (now) => {
      raf = requestAnimationFrame(frame);
      if (!inView || document.hidden || !W) return;
      const R = Math.min(W, H) * 0.34, cx = W / 2, cy = H / 2, dt = Math.min(32, now - t0); t0 = now;
      if (!drag) { ay += vy; ax += vx; vx *= 0.95; if (!reduce) vy += (0.0036 - vy) * 0.02; }
      const pulse = solveT >= 0 ? Math.sin(Math.min(1, solveT) * Math.PI) : 0;
      if (solveT >= 0) { solveT += dt / 1150; if (solveT >= 1) solveT = -1; }
      const par = reduce ? 0 : 1, px = tx * par * 0.1, py = ty * par * 0.08, cA = Math.cos(ay + px), sA = Math.sin(ay + px), cX = Math.cos(ax + py), sX = Math.sin(ax + py);
      ctx.clearRect(0, 0, W, H);
      const rr = R * (1 - 0.16 * pulse);
      const g = ctx.createRadialGradient(cx, cy, rr * 0.7, cx, cy, rr * 1.9); g.addColorStop(0, rgba(C.a, 0.22 + 0.25 * pulse)); g.addColorStop(0.5, rgba(C.a2, 0.07)); g.addColorStop(1, rgba(C.a, 0)); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      const gb = ctx.createRadialGradient(cx - rr * 0.35, cy - rr * 0.4, rr * 0.05, cx, cy, rr * 1.02); gb.addColorStop(0, rgba(C.a3, 0.55)); gb.addColorStop(0.38, rgba(C.a2, 0.2)); gb.addColorStop(0.8, rgba(C.b1, 0.3)); gb.addColorStop(1, rgba(C.a, 0.28));
      ctx.beginPath(); ctx.arc(cx, cy, rr, 0, 6.283); ctx.fillStyle = gb; ctx.fill(); ctx.lineWidth = 1.2; ctx.strokeStyle = rgba(C.ink, 0.22); ctx.stroke();
      const rim = ctx.createLinearGradient(cx - rr, cy - rr, cx + rr, cy + rr); rim.addColorStop(0, rgba(C.ink, 0.55)); rim.addColorStop(0.35, rgba(C.ink, 0)); rim.addColorStop(1, rgba(C.a2, 0.4)); ctx.beginPath(); ctx.arc(cx, cy, rr - 1, 0, 6.283); ctx.lineWidth = 2; ctx.strokeStyle = rim; ctx.stroke();
      ctx.save(); ctx.beginPath(); ctx.arc(cx, cy, rr, 0, 6.283); ctx.clip(); ctx.strokeStyle = rgba(C.ink, 0.07); ctx.lineWidth = 1;
      for (let q = -2; q <= 2; q++) { ctx.beginPath(); ctx.ellipse(cx, cy + q * rr * 0.36 * cX, rr * Math.sqrt(Math.max(0, 1 - Math.pow(q * 0.36, 2))), rr * 0.16 * Math.abs(sX) + 1, 0, 0, 6.283); ctx.stroke(); }
      ctx.restore();
      const out = [];
      for (let i = 0; i < N; i++) {
        const p = pts[i], bob = Math.sin(now * 0.0009 + p.ph) * 0.03;
        const x1 = p.x * cA + p.z * sA, z1 = -p.x * sA + p.z * cA, y1 = p.y * cX - z1 * sX, z2 = p.y * sX + z1 * cX, s = 1 + bob + (solveT >= 0 ? pulse * 0.35 : 0);
        out.push({ x: cx + x1 * rr * 1.12 * s, y: cy + y1 * rr * 1.12 * s, z: z2, l: p.l, k: p.k });
      }
      out.sort((a, b) => a.z - b.z);
      ctx.textAlign = "center"; ctx.textBaseline = "middle";
      // keep labels readable: walk front to back and hide any label that would sit on top of one already placed
      const placed = [];
      for (let i = N - 1; i >= 0; i--) {
        const o = out[i];
        if (o.z <= -0.15) continue;
        const d0 = (o.z + 1) / 2, fs0 = Math.round(12.5 * (0.72 + d0 * 0.5) * (W < 420 ? 0.9 : 1));
        ctx.font = "500 " + fs0 + "px Jost,system-ui,sans-serif";
        const bw = ctx.measureText(o.l).width + fs0 * 1.3, bh = fs0 * 2;
        o.hide = placed.some((b) => Math.abs(b.x - o.x) < (b.w + bw) / 2 + 3 && Math.abs(b.y - o.y) < (b.h + bh) / 2 + 2);
        if (!o.hide) placed.push({ x: o.x, y: o.y, w: bw, h: bh });
      }
      for (let i = 0; i < N; i++) {
        const o = out[i], d = (o.z + 1) / 2;
        if (o.hide) continue;
        if (o.z <= -0.15) { ctx.beginPath(); ctx.arc(o.x, o.y, 2 + d * 2, 0, 6.283); ctx.fillStyle = rgba(C.ink, 0.12 + 0.1 * d); ctx.fill(); continue; }
        const sc = 0.72 + d * 0.5, fs = Math.round(12.5 * sc * (W < 420 ? 0.9 : 1)); ctx.font = "500 " + fs + "px Jost,system-ui,sans-serif";
        const w2 = ctx.measureText(o.l).width + fs * 1.3, h2 = fs * 2; ctx.globalAlpha = Math.min(1, 0.25 + d * 0.95);
        const hot = o.k === 0 ? C.a : o.k === 1 ? C.a2 : C.ink;
        rr2(o.x - w2 / 2, o.y - h2 / 2, w2, h2, h2 / 2); ctx.fillStyle = rgba(C.bg, 0.55 + 0.3 * d); ctx.fill(); ctx.lineWidth = 1; ctx.strokeStyle = rgba(hot, 0.35 + 0.4 * d); ctx.stroke();
        ctx.fillStyle = o.k === 2 ? C.ink : hot; ctx.fillText(o.l, o.x, o.y + 0.5); ctx.globalAlpha = 1;
      }
      if (pulse > 0) { const gc = ctx.createRadialGradient(cx, cy, 0, cx, cy, rr * (0.4 + 0.9 * pulse)); gc.addColorStop(0, rgba(C.a3, 0.65 * pulse)); gc.addColorStop(1, rgba(C.a3, 0)); ctx.fillStyle = gc; ctx.fillRect(0, 0, W, H); }
      for (let i = sparks.length - 1; i >= 0; i--) {
        const sp = sparks[i]; sp.x += sp.vx; sp.y += sp.vy; sp.vx *= 0.96; sp.vy *= 0.96; sp.l -= 0.02; if (sp.l <= 0) { sparks.splice(i, 1); continue; }
        ctx.beginPath(); ctx.arc(cx + sp.x * rr * 0.18, cy + sp.y * rr * 0.18, 2.4 * sp.l + 0.6, 0, 6.283); ctx.fillStyle = rgba(sp.c === 0 ? C.a : sp.c === 1 ? C.a2 : C.a3, sp.l); ctx.fill();
      }
      for (let i = floaters.length - 1; i >= 0; i--) {
        const f = floaters[i]; f.t += dt / 1100; if (f.t >= 1) { floaters.splice(i, 1); continue; }
        ctx.globalAlpha = 1 - f.t; ctx.fillStyle = C.a; ctx.font = "300 " + Math.round(rr * 0.42) + "px Jost,system-ui"; ctx.fillText(f.txt, cx, cy - rr * 0.15 - f.t * rr * 0.5); ctx.globalAlpha = 1;
      }
    };
    raf = requestAnimationFrame(frame);
    cleanups.push(() => cancelAnimationFrame(raf));
  }

  /* Glass tilt on the large panels */
  cleanups.push(attachTilt(root, ".stage, .stat, .sub, .out, .tier", { max: 5, lift: 3 }));

  return () => cleanups.forEach((fn) => { try { fn(); } catch (_) {} });
}
