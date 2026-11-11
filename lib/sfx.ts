/**
 * Atlas sound: everything is synthesised with Web Audio, so there are no audio files to load or license.
 * Browsers only allow sound after a click, tap or key press, so nothing plays until `unlock()` is called from one.
 * The listener's choice (on/off) is remembered. Quiet by design: a low ambient bed, soft transitions and ticks.
 */
const KEY = "atlas-sound";
const PENTA = [0, 2, 4, 7, 9, 12, 14, 16];

type Listener = () => void;

class Sfx {
  private ctx: AudioContext | null = null;
  private master!: GainNode;
  private bus!: GainNode;       // dry + echo
  private amb: { gain: GainNode; lp: BiquadFilterNode; wind: BiquadFilterNode; nodes: AudioNode[] } | null = null;
  private lastP = -1;
  private noiseBuf: AudioBuffer | null = null;
  private listeners = new Set<Listener>();
  muted = (() => { try { return localStorage.getItem(KEY) === "off"; } catch { return false; } })();

  get ready() { return !!this.ctx && this.ctx.state === "running"; }
  get live() { return this.ready && !this.muted; }
  subscribe(l: Listener) { this.listeners.add(l); return () => { this.listeners.delete(l); }; }
  private emit() { this.listeners.forEach((l) => l()); }

  /** Call from a user gesture. Safe to call repeatedly. */
  unlock() {
    if (typeof window === "undefined") return;
    if (!this.ctx) {
      const AC = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
      if (!AC) return;
      this.ctx = new AC();
      this.master = this.ctx.createGain(); this.master.gain.value = this.muted ? 0 : 0.9; this.master.connect(this.ctx.destination);
      this.bus = this.ctx.createGain(); this.bus.connect(this.master);
      // a soft echo gives every sound some room
      const d = this.ctx.createDelay(1), fb = this.ctx.createGain(), lp = this.ctx.createBiquadFilter(), wet = this.ctx.createGain();
      d.delayTime.value = 0.27; fb.gain.value = 0.34; lp.type = "lowpass"; lp.frequency.value = 2200; wet.gain.value = 0.38;
      this.bus.connect(d); d.connect(lp); lp.connect(fb); fb.connect(d); lp.connect(wet); wet.connect(this.master);
      document.addEventListener("visibilitychange", () => { if (!this.ctx) return; if (document.hidden) void this.ctx.suspend(); else void this.ctx.resume(); });
    }
    void this.ctx.resume().then(() => { this.emit(); });
    this.emit();
  }

  setMuted(m: boolean) {
    this.muted = m;
    try { localStorage.setItem(KEY, m ? "off" : "on"); } catch { /* private mode */ }
    if (this.ctx) this.master.gain.setTargetAtTime(m ? 0 : 0.9, this.ctx.currentTime, 0.08);
    this.emit();
  }

  private noise() {
    if (!this.ctx) return null;
    if (!this.noiseBuf) {
      const len = this.ctx.sampleRate * 2, b = this.ctx.createBuffer(1, len, this.ctx.sampleRate), d = b.getChannelData(0);
      let last = 0; for (let i = 0; i < len; i++) { const w = Math.random() * 2 - 1; last = (last + 0.04 * w) / 1.04; d[i] = last * 3.2; } // pink-ish
      this.noiseBuf = b;
    }
    const s = this.ctx.createBufferSource(); s.buffer = this.noiseBuf; s.loop = true; return s;
  }

  /** The low, slow bed under the landing page. */
  startAmbient() {
    if (!this.ctx || this.amb) return;
    const c = this.ctx, g = c.createGain(), lp = c.createBiquadFilter(), wind = c.createBiquadFilter(), nodes: AudioNode[] = [];
    g.gain.value = 0; g.gain.linearRampToValueAtTime(0.2, c.currentTime + 4);
    lp.type = "lowpass"; lp.frequency.value = 380; lp.Q.value = 0.6;
    [[55, "sine", 0, 0.5], [82.4, "sine", 6, 0.3], [110, "triangle", -9, 0.16], [164.8, "sine", 4, 0.07]].forEach(([f, t, det, v]) => {
      const o = c.createOscillator(), og = c.createGain(); o.type = t as OscillatorType; o.frequency.value = f as number; o.detune.value = det as number; og.gain.value = v as number;
      o.connect(og); og.connect(lp); o.start(); nodes.push(o);
    });
    const lfo = c.createOscillator(), lg = c.createGain(); lfo.frequency.value = 0.07; lg.gain.value = 90; lfo.connect(lg); lg.connect(lp.frequency); lfo.start(); nodes.push(lfo);
    const n = this.noise(); if (n) { const ng = c.createGain(); ng.gain.value = 0.12; wind.type = "bandpass"; wind.frequency.value = 520; wind.Q.value = 0.7; n.connect(wind); wind.connect(ng); ng.connect(g); n.start(); nodes.push(n); }
    lp.connect(g); g.connect(this.bus);
    this.amb = { gain: g, lp, wind, nodes };
  }
  stopAmbient() {
    if (!this.ctx || !this.amb) return;
    const a = this.amb; this.amb = null; a.gain.gain.cancelScheduledValues(this.ctx.currentTime); a.gain.gain.setTargetAtTime(0, this.ctx.currentTime, 0.4);
    window.setTimeout(() => a.nodes.forEach((n) => { try { (n as OscillatorNode).stop?.(); } catch { /* already stopped */ } }), 2500);
  }
  /** 0..1 scroll progress: the bed opens up as you go deeper. */
  setProgress(p: number) {
    if (!this.ctx || !this.amb || Math.abs(p - this.lastP) < 0.003) return; this.lastP = p;
    const t = this.ctx.currentTime;
    this.amb.lp.frequency.setTargetAtTime(380 + p * 1500, t, 0.3); this.amb.wind.frequency.setTargetAtTime(520 + p * 900, t, 0.3);
  }

  private env(g: GainNode, t: number, a: number, peak: number, d: number) { g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(peak, t + a); g.gain.exponentialRampToValueAtTime(0.0001, t + a + d); }

  /** Air moving past: noise through a sweeping band. */
  whoosh(dur = 0.8, up = true, level = 0.32) {
    if (!this.live || !this.ctx) return; const c = this.ctx, t = c.currentTime, n = this.noise(); if (!n) return;
    const f = c.createBiquadFilter(), g = c.createGain(); f.type = "bandpass"; f.Q.value = 1.1;
    f.frequency.setValueAtTime(up ? 250 : 3200, t); f.frequency.exponentialRampToValueAtTime(up ? 3200 : 250, t + dur);
    this.env(g, t, dur * 0.4, level, dur * 0.6); n.connect(f); f.connect(g); g.connect(this.bus); n.start(t); n.stop(t + dur + 0.2);
  }
  /** A clean bell-like note; `i` picks a step of a pentatonic scale so the eight parts form a little melody. */
  ping(i: number, level = 0.2) {
    if (!this.live || !this.ctx) return; const c = this.ctx, t = c.currentTime, base = 220 * Math.pow(2, PENTA[((i % 8) + 8) % 8] / 12);
    [[1, 1], [2.005, 0.3], [3.01, 0.1]].forEach(([m, v]) => {
      const o = c.createOscillator(), g = c.createGain(); o.type = "sine"; o.frequency.value = base * m; this.env(g, t, 0.012, level * v, 1.7); o.connect(g); g.connect(this.bus); o.start(t); o.stop(t + 1.9);
    });
  }
  tick(level = 0.05) {
    if (!this.live || !this.ctx) return; const c = this.ctx, t = c.currentTime, o = c.createOscillator(), g = c.createGain();
    o.type = "sine"; o.frequency.setValueAtTime(2400, t); o.frequency.exponentialRampToValueAtTime(1500, t + 0.03); this.env(g, t, 0.002, level, 0.05); o.connect(g); g.connect(this.bus); o.start(t); o.stop(t + 0.1);
  }
  /** Text scrambling in: a short run of digital ticks. */
  scan() { for (let i = 0; i < 4; i++) window.setTimeout(() => this.tick(0.035), i * 55); }
  /** Rising tension (the first-visit intro). */
  riser(dur = 9) {
    if (!this.live || !this.ctx) return; const c = this.ctx, t = c.currentTime, n = this.noise(); if (!n) return;
    const f = c.createBiquadFilter(), g = c.createGain(); f.type = "bandpass"; f.Q.value = 2.2; f.frequency.setValueAtTime(180, t); f.frequency.exponentialRampToValueAtTime(5200, t + dur);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.34, t + dur * 0.96); g.gain.linearRampToValueAtTime(0, t + dur + 0.05);
    n.connect(f); f.connect(g); g.connect(this.bus); n.start(t); n.stop(t + dur + 0.2);
    const o = c.createOscillator(), og = c.createGain(); o.type = "sawtooth"; o.frequency.setValueAtTime(55, t); o.frequency.exponentialRampToValueAtTime(330, t + dur);
    const lp = c.createBiquadFilter(); lp.type = "lowpass"; lp.frequency.setValueAtTime(200, t); lp.frequency.exponentialRampToValueAtTime(2600, t + dur);
    og.gain.setValueAtTime(0.0001, t); og.gain.exponentialRampToValueAtTime(0.1, t + dur * 0.95); og.gain.linearRampToValueAtTime(0, t + dur + 0.05); o.connect(lp); lp.connect(og); og.connect(this.bus); o.start(t); o.stop(t + dur + 0.2);
  }
  /** The impact when the intro lands. */
  hit() {
    if (!this.live || !this.ctx) return; const c = this.ctx, t = c.currentTime, o = c.createOscillator(), g = c.createGain();
    o.type = "sine"; o.frequency.setValueAtTime(90, t); o.frequency.exponentialRampToValueAtTime(34, t + 1.1); this.env(g, t, 0.01, 0.75, 1.4); o.connect(g); g.connect(this.bus); o.start(t); o.stop(t + 1.6);
    const n = this.noise(); if (n) { const f = c.createBiquadFilter(), ng = c.createGain(); f.type = "lowpass"; f.frequency.value = 1400; this.env(ng, t, 0.005, 0.4, 0.5); n.connect(f); f.connect(ng); ng.connect(this.bus); n.start(t); n.stop(t + 0.7); }
    this.whoosh(1.2, false, 0.25); [0, 4, 7].forEach((s, k) => window.setTimeout(() => this.ping(s, 0.12), 250 + k * 140));
  }
  chime() { [0, 2, 4, 7].forEach((s, k) => window.setTimeout(() => this.ping(s + 3, 0.16), k * 120)); }

  // ---------- Atlas Plaza: a quiet engine, road hiss, night insects, arrivals ----------
  private eng: { osc: OscillatorNode[]; f: BiquadFilterNode; g: GainNode; road: GainNode; roadF: BiquadFilterNode; nodes: AudioNode[] } | null = null;
  private bugs = 0;
  private lastSp = -1;
  startEngine() {
    if (!this.ctx || this.eng) return; const c = this.ctx, g = c.createGain(), f = c.createBiquadFilter(), road = c.createGain(), roadF = c.createBiquadFilter(), nodes: AudioNode[] = [], osc: OscillatorNode[] = [];
    g.gain.value = 0.0001; road.gain.value = 0.0001; f.type = "lowpass"; f.frequency.value = 180; f.Q.value = 0.8; roadF.type = "bandpass"; roadF.frequency.value = 260; roadF.Q.value = 0.6;
    [["sawtooth", 38, 0.35], ["sine", 76, 0.5], ["triangle", 114, 0.12]].forEach(([t, fr, v]) => { const o = c.createOscillator(), og = c.createGain(); o.type = t as OscillatorType; o.frequency.value = fr as number; og.gain.value = v as number; o.connect(og); og.connect(f); o.start(); osc.push(o); nodes.push(o); });
    f.connect(g); g.connect(this.bus);
    const n = this.noise(); if (n) { n.connect(roadF); roadF.connect(road); road.connect(this.bus); n.start(); nodes.push(n); }
    this.eng = { osc, f, g, road, roadF, nodes };
  }
  /** 0..1 of top speed. Idle hum when stopped, deeper and louder as the car speeds up. */
  setEngine(sp: number) {
    if (!this.ctx || !this.eng || Math.abs(sp - this.lastSp) < 0.008) return; this.lastSp = sp; const t = this.ctx.currentTime, e = this.eng;
    e.osc[0].frequency.setTargetAtTime(38 + sp * 46, t, 0.15); e.osc[1].frequency.setTargetAtTime(76 + sp * 92, t, 0.15); e.osc[2].frequency.setTargetAtTime(114 + sp * 140, t, 0.15);
    e.f.frequency.setTargetAtTime(170 + sp * 520, t, 0.2); e.g.gain.setTargetAtTime(0.05 + sp * 0.13, t, 0.2);
    e.roadF.frequency.setTargetAtTime(240 + sp * 700, t, 0.2); e.road.gain.setTargetAtTime(sp * sp * 0.22, t, 0.25);
  }
  stopEngine() {
    if (!this.ctx || !this.eng) return; const e = this.eng; this.eng = null; this.lastSp = -1; const t = this.ctx.currentTime;
    e.g.gain.setTargetAtTime(0, t, 0.3); e.road.gain.setTargetAtTime(0, t, 0.3); window.setTimeout(() => e.nodes.forEach((n) => { try { (n as OscillatorNode).stop?.(); } catch { /* stopped */ } }), 2000);
  }
  // ---------- Pip in flight: wind that rises with speed, and a soft whump for each wing beat ----------
  private wind: { g: GainNode; f: BiquadFilterNode; n: AudioBufferSourceNode } | null = null;
  private lastW = -1;
  startWind() {
    if (!this.ctx || this.wind) return; const c = this.ctx, n = this.noise(); if (!n) return; const f = c.createBiquadFilter(), g = c.createGain();
    f.type = "bandpass"; f.frequency.value = 300; f.Q.value = 0.5; g.gain.value = 0.0001; n.connect(f); f.connect(g); g.connect(this.bus); n.start(); this.wind = { g, f, n };
  }
  setWind(sp: number) {
    if (!this.ctx || !this.wind || Math.abs(sp - this.lastW) < 0.008) return; this.lastW = sp; const t = this.ctx.currentTime;
    this.wind.f.frequency.setTargetAtTime(280 + sp * 900, t, 0.25); this.wind.g.gain.setTargetAtTime(0.015 + sp * sp * 0.2, t, 0.3);
  }
  stopWind() { if (!this.ctx || !this.wind) return; const w = this.wind; this.wind = null; this.lastW = -1; w.g.gain.setTargetAtTime(0, this.ctx.currentTime, 0.3); window.setTimeout(() => { try { w.n.stop(); } catch { /* stopped */ } }, 2000); }
  flap() {
    if (!this.live || !this.ctx) return; const c = this.ctx, t = c.currentTime, n = this.noise(); if (!n) return; const f = c.createBiquadFilter(), g = c.createGain();
    f.type = "lowpass"; f.frequency.setValueAtTime(900, t); f.frequency.exponentialRampToValueAtTime(180, t + 0.16); this.env(g, t, 0.03, 0.1, 0.15); n.connect(f); f.connect(g); g.connect(this.bus); n.start(t); n.stop(t + 0.3);
  }
  /** Night insects: little bursts of high chirps at random, spread across the stereo field. */
  startNight() {
    if (!this.ctx || this.bugs) return; const c = this.ctx;
    const chirp = () => {
      if (!this.live) return; const t0 = c.currentTime, pan = c.createStereoPanner(), base = 3900 + Math.random() * 1400; pan.pan.value = Math.random() * 2 - 1; pan.connect(this.bus);
      const n = 3 + Math.floor(Math.random() * 3);
      for (let i = 0; i < n; i++) { const o = c.createOscillator(), g = c.createGain(), t = t0 + i * 0.07; o.type = "sine"; o.frequency.value = base; this.env(g, t, 0.01, 0.012, 0.035); o.connect(g); g.connect(pan); o.start(t); o.stop(t + 0.1); }
    };
    this.bugs = window.setInterval(() => { if (Math.random() < 0.7) chirp(); }, 900);
  }
  stopNight() { if (this.bugs) { window.clearInterval(this.bugs); this.bugs = 0; } }
  /** Pulling up at a place: air-brake hiss, a settling thud, then that place's note. */
  arrive(i: number) {
    if (!this.live || !this.ctx) return; this.whoosh(0.9, false, 0.18);
    const c = this.ctx, t = c.currentTime, o = c.createOscillator(), g = c.createGain(); o.type = "sine"; o.frequency.setValueAtTime(70, t); o.frequency.exponentialRampToValueAtTime(40, t + 0.4); this.env(g, t + 0.3, 0.01, 0.4, 0.45); o.connect(g); g.connect(this.bus); o.start(t + 0.3); o.stop(t + 1);
    window.setTimeout(() => { this.ping(i + 2, 0.2); this.ping(i + 4, 0.1); }, 450);
  }
  depart() { this.whoosh(1.1, true, 0.16); this.tick(0.07); }
  /** The tour's end. */
  finale() { this.hit(); window.setTimeout(() => this.chime(), 600); }
}

export const sfx = new Sfx();
