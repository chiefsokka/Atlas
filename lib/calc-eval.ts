/**
 * Scientific-calculator evaluator for the LaTeX that Atlas's calculator rows hold.
 * A small tokenizer + recursive-descent parser (no eval): numbers, + - × ÷ ^ ! %, brackets, |abs|, \frac, \sqrt,
 * trig (RAD/DEG) and inverses, ln/log/exp, mean/stdev/stdevp, round, nPr/nCr, single-letter variables, `ans`.
 */

export type Scope = Record<string, number>;
export interface EvalOpts {
  deg: boolean;
  scope: Scope;
  ans: number | null;
}

type Tok = { t: "num" | "id" | "op" | "fn"; v: string };

const FUNCS = new Set(["sin", "cos", "tan", "asin", "acos", "atan", "ln", "log", "exp", "abs", "round", "mean", "stdev", "stdevp", "sqrt", "total", "floor", "ceil"]);
const INFIX = new Set(["nPr", "nCr"]);

class Fail extends Error {}

function tokenize(src: string): Tok[] {
  let s = src
    .replace(/\\left|\\right|\\!|\\,|\\;|\\:|\\ |\\displaystyle/g, (m) => (m === "\\left" || m === "\\right" ? "" : " "))
    .replace(/\\lvert|\\rvert|\\vert/g, "|")
    .replace(/\\operatorname\{([A-Za-z]+)\}/g, " \\fn:$1 ")
    .replace(/\\mathrm\{([A-Za-z]+)\}/g, " \\fn:$1 ")
    .replace(/\\(sin|cos|tan)\^\{-1\}/g, " \\fn:a$1 ")
    .replace(/\\(sin|cos|tan)\^-1/g, " \\fn:a$1 ")
    .replace(/\\arc(sin|cos|tan)/g, " \\fn:a$1 ")
    .replace(/\\(sin|cos|tan|ln|log|exp)(?![A-Za-z])/g, " \\fn:$1 ")
    .replace(/\\exponentialE/g, " e ")
    .replace(/\\placeholder(\[[^\]]*\])?\{[^}]*\}/g, " \\bad ");
  const out: Tok[] = [];
  for (let i = 0; i < s.length; ) {
    const c = s[i];
    if (c === " " || c === "\t") { i++; continue; }
    if (/[0-9]/.test(c) || (c === "." && /[0-9]/.test(s[i + 1] ?? ""))) {
      let j = i;
      while (j < s.length && /[0-9]/.test(s[j])) j++;
      if (s[j] === ".") { j++; while (j < s.length && /[0-9]/.test(s[j])) j++; }
      // thin-space digit groups from some inputs
      out.push({ t: "num", v: s.slice(i, j) });
      i = j;
      continue;
    }
    if (c === "\\") {
      let j = i + 1;
      if (s.startsWith("fn:", j)) {
        j += 3;
        const st = j;
        while (j < s.length && /[A-Za-z]/.test(s[j])) j++;
        const nm = s.slice(st, j);
        out.push(nm === "ans" ? { t: "id", v: "ans" } : { t: "fn", v: nm });
        i = j;
        continue;
      }
      const st = j;
      while (j < s.length && /[A-Za-z]/.test(s[j])) j++;
      if (j === st) { out.push({ t: "op", v: "\\" + (s[j] ?? "") }); i = j + 1; continue; }
      const name = s.slice(st, j);
      i = j;
      if (name === "pi") out.push({ t: "id", v: "pi" });
      else if (name === "cdot" || name === "times") out.push({ t: "op", v: "*" });
      else if (name === "div") out.push({ t: "op", v: "/" });
      else if (name === "frac" || name === "dfrac" || name === "tfrac") out.push({ t: "op", v: "frac" });
      else if (name === "sqrt") out.push({ t: "op", v: "sqrt" });
      else if (name === "bad") throw new Fail();
      else if (name === "le" || name === "ge" || name === "ne" || name === "lt" || name === "gt") throw new Fail();
      else if (name === "text" || name === "mathrm") { /* skip */ }
      else out.push({ t: "op", v: "\\" + name });
      continue;
    }
    if (/[A-Za-z]/.test(c)) {
      let j = i;
      while (j < s.length && /[A-Za-z]/.test(s[j])) j++;
      const run = s.slice(i, j);
      i = j;
      // split a run of letters into known words and single letters
      let k = 0;
      while (k < run.length) {
        const rest = run.slice(k);
        const word = [...FUNCS, ...INFIX, "ans", "total"].sort((a, b) => b.length - a.length).find((w) => rest.startsWith(w));
        if (word) {
          if (word === "ans") out.push({ t: "id", v: "ans" });
          else out.push({ t: "fn", v: word });
          k += word.length;
        } else {
          out.push({ t: "id", v: rest[0] });
          k += 1;
        }
      }
      continue;
    }
    if (c === "^" && /[0-9]/.test(s[i + 1] ?? "")) {
      // TeX reads an unbraced exponent as ONE digit: x^23 is (x^2)·3
      out.push({ t: "op", v: "^" }, { t: "num", v: s[i + 1] });
      i += 2;
      continue;
    }
    if ("+-*/^()[]{}|!%,=_'".includes(c)) { out.push({ t: "op", v: c }); i++; continue; }
    if (c === "×" || c === "·") { out.push({ t: "op", v: "*" }); i++; continue; }
    if (c === "÷") { out.push({ t: "op", v: "/" }); i++; continue; }
    if (c === "−") { out.push({ t: "op", v: "-" }); i++; continue; }
    if (c === "π") { out.push({ t: "id", v: "pi" }); i++; continue; }
    throw new Fail();
  }
  return out;
}

const fact = (n: number): number => {
  if (!Number.isInteger(n) || n < 0 || n > 170) throw new Fail();
  let r = 1;
  for (let i = 2; i <= n; i++) r *= i;
  return r;
};

class Parser {
  p = 0;
  private toks: Tok[];
  private o: EvalOpts;
  constructor(toks: Tok[], o: EvalOpts) {
    this.toks = toks;
    this.o = o;
  }
  private peek(o = 0) { return this.toks[this.p + o]; }
  private isOp(v: string, o = 0) { const t = this.peek(o); return !!t && t.t === "op" && t.v === v; }
  private eat(v: string) { if (!this.isOp(v)) throw new Fail(); this.p++; }

  done() { return this.p >= this.toks.length; }

  expr(): number {
    let v = this.term();
    while (this.isOp("+") || this.isOp("-")) {
      const op = this.toks[this.p++].v;
      const r = this.term();
      v = op === "+" ? v + r : v - r;
    }
    return v;
  }

  private startsPrimary(): boolean {
    const t = this.peek();
    if (!t) return false;
    if (t.t === "num" || t.t === "id" || t.t === "fn") return !(t.t === "fn" && INFIX.has(t.v));
    if (t.t === "op") return ["(", "[", "{", "|", "frac", "sqrt"].includes(t.v);
    return false;
  }

  term(): number {
    let v = this.unary();
    for (;;) {
      const t = this.peek();
      if (!t) break;
      if (t.t === "op" && (t.v === "*" || t.v === "/")) {
        this.p++;
        const r = this.unary();
        v = t.v === "*" ? v * r : v / r;
      } else if (t.t === "fn" && INFIX.has(t.v)) {
        this.p++;
        const r = this.unary();
        if (!Number.isInteger(v) || !Number.isInteger(r) || r < 0 || v < 0 || r > v) throw new Fail();
        v = t.v === "nPr" ? fact(v) / fact(v - r) : fact(v) / (fact(r) * fact(v - r));
      } else if (this.startsPrimary() && !(t.t === "op" && t.v === "|" && this.absOpen)) {
        v = v * this.unary(); // implicit multiplication
      } else break;
    }
    return v;
  }

  private absOpen = false;

  unary(): number {
    if (this.isOp("-")) { this.p++; return -this.unary(); }
    if (this.isOp("+")) { this.p++; return this.unary(); }
    return this.power();
  }

  power(): number {
    const base = this.postfix();
    if (this.isOp("^")) {
      this.p++;
      const e = this.exponent();
      return Math.pow(base, e);
    }
    return base;
  }

  private exponent(): number {
    if (this.isOp("{")) { this.p++; const v = this.expr(); this.eat("}"); return v; }
    if (this.isOp("-")) { this.p++; return -this.exponent(); }
    return this.postfix();
  }

  postfix(): number {
    let v = this.primary();
    for (;;) {
      if (this.isOp("!")) { this.p++; v = fact(v); }
      else if (this.isOp("%")) { this.p++; v = v / 100; }
      else if (this.isOp("\\%")) { this.p++; v = v / 100; }
      else break;
    }
    return v;
  }

  private group(): number {
    if (this.isOp("{")) { this.p++; const v = this.expr(); this.eat("}"); return v; }
    return this.primary();
  }

  private args(): number[] {
    const open = this.isOp("(") ? "(" : this.isOp("[") ? "[" : null;
    if (open) {
      this.p++;
      const out: number[] = [];
      if (!this.isOp(open === "(" ? ")" : "]")) {
        out.push(this.expr());
        while (this.isOp(",")) { this.p++; out.push(this.expr()); }
      }
      this.eat(open === "(" ? ")" : "]");
      return out;
    }
    return [this.power()]; // sin 30, ln x
  }

  primary(): number {
    const t = this.peek();
    if (!t) throw new Fail();
    if (t.t === "num") { this.p++; return parseFloat(t.v); }
    if (t.t === "id") {
      this.p++;
      if (t.v === "pi") return Math.PI;
      if (t.v === "e" && !(t.v in this.o.scope)) return Math.E;
      if (t.v === "ans") { if (this.o.ans === null) throw new Fail(); return this.o.ans; }
      if (t.v in this.o.scope) return this.o.scope[t.v];
      throw new Fail();
    }
    if (t.t === "fn") {
      if (INFIX.has(t.v)) throw new Fail();
      this.p++;
      // log_b / ln with ^ for inverse already handled in tokenizer
      let a = this.args();
      return this.apply(t.v, a);
    }
    if (t.t === "op") {
      if (t.v === "(" || t.v === "[") {
        this.p++;
        const v = this.expr();
        this.eat(t.v === "(" ? ")" : "]");
        return v;
      }
      if (t.v === "{") { this.p++; const v = this.expr(); this.eat("}"); return v; }
      if (t.v === "|") {
        this.p++;
        const prev = this.absOpen;
        this.absOpen = true;
        const v = this.expr();
        this.absOpen = prev;
        this.eat("|");
        return Math.abs(v);
      }
      if (t.v === "frac") {
        this.p++;
        const a = this.group();
        const b = this.group();
        return a / b;
      }
      if (t.v === "sqrt") {
        this.p++;
        let n = 2;
        if (this.isOp("[")) { this.p++; n = this.expr(); this.eat("]"); }
        const a = this.group();
        if (a < 0 && n % 2 === 0) throw new Fail();
        return a < 0 ? -Math.pow(-a, 1 / n) : Math.pow(a, 1 / n);
      }
    }
    throw new Fail();
  }

  private apply(name: string, a: number[]): number {
    const { deg } = this.o;
    const x = a[0];
    const toRad = (v: number) => (deg ? (v * Math.PI) / 180 : v);
    const fromRad = (v: number) => (deg ? (v * 180) / Math.PI : v);
    const need = (n: number) => { if (a.length < n) throw new Fail(); };
    switch (name) {
      case "sin": need(1); { const r = Math.sin(toRad(x)); return Math.abs(r) < 1e-15 ? 0 : r; }
      case "cos": need(1); { const r = Math.cos(toRad(x)); return Math.abs(r) < 1e-15 ? 0 : r; }
      case "tan": need(1); {
        if (deg && Math.abs(((x % 180) + 180) % 180 - 90) < 1e-12) throw new Fail();
        const r = Math.tan(toRad(x));
        return Math.abs(r) < 1e-15 ? 0 : r;
      }
      case "asin": need(1); if (x < -1 || x > 1) throw new Fail(); return fromRad(Math.asin(x));
      case "acos": need(1); if (x < -1 || x > 1) throw new Fail(); return fromRad(Math.acos(x));
      case "atan": need(1); return fromRad(Math.atan(x));
      case "ln": need(1); if (x <= 0) throw new Fail(); return Math.log(x);
      case "log": need(1); if (x <= 0) throw new Fail(); return a.length > 1 ? Math.log(a[1]) / Math.log(x) : Math.log10(x);
      case "exp": need(1); return Math.exp(x);
      case "abs": need(1); return Math.abs(x);
      case "floor": need(1); return Math.floor(x);
      case "ceil": need(1); return Math.ceil(x);
      case "sqrt": need(1); if (x < 0) throw new Fail(); return Math.sqrt(x);
      case "round": {
        need(1);
        const d = a[1] ?? 0;
        const m = Math.pow(10, d);
        return Math.round(x * m) / m;
      }
      case "mean": case "total": {
        need(1);
        const sum = a.reduce((p, c) => p + c, 0);
        return name === "mean" ? sum / a.length : sum;
      }
      case "stdev": case "stdevp": {
        need(name === "stdev" ? 2 : 1);
        const m = a.reduce((p, c) => p + c, 0) / a.length;
        const ss = a.reduce((p, c) => p + (c - m) * (c - m), 0);
        return Math.sqrt(ss / (name === "stdev" ? a.length - 1 : a.length));
      }
    }
    throw new Fail();
  }
}

export interface RowResult {
  /** numeric value, when the row evaluates to one */
  value: number | null;
  /** text to show on the right ("= 64" side) */
  text: string;
  /** set when the row defines a variable, e.g. a = 5 */
  defines?: string;
}

export function formatNumber(v: number, sig = 12): string {
  if (Object.is(v, -0)) v = 0;
  if (!Number.isFinite(v)) return "undefined";
  const abs = Math.abs(v);
  if (abs !== 0 && (abs >= 1e15 || abs < 1e-9)) {
    const [m, e] = v.toExponential(Math.max(0, sig - 1)).split("e");
    const mant = String(Number(m));
    return `${mant}×10^${Number(e)}`;
  }
  return String(Number(v.toPrecision(sig)));
}

/** Evaluate one row. A row like `a=5` defines a variable; anything else is an expression. */
export function evalRow(latex: string, o: EvalOpts, sig = 12): RowResult {
  const src = latex.trim();
  if (!src) return { value: null, text: "" };
  try {
    const toks = tokenize(src);
    if (!toks.length) return { value: null, text: "" };
    const eqAt = toks.findIndex((t) => t.t === "op" && t.v === "=");
    if (eqAt !== -1) {
      const lhs = toks.slice(0, eqAt);
      if (lhs.length === 1 && lhs[0].t === "id" && lhs[0].v !== "pi" && lhs[0].v !== "ans") {
        const ps = new Parser(toks.slice(eqAt + 1), o);
        const v = ps.expr();
        if (!ps.done()) throw new Fail();
        return { value: v, text: "", defines: lhs[0].v };
      }
      return { value: null, text: "" };
    }
    const ps = new Parser(toks, o);
    const v = ps.expr();
    if (!ps.done()) throw new Fail();
    if (!Number.isFinite(v)) return { value: null, text: "undefined" };
    return { value: v, text: formatNumber(v, sig) };
  } catch {
    return { value: null, text: "" };
  }
}
