// Flags the two things that make an API slow: `await` inside a loop, and 4+ awaits in a row that look independent.
// Usage: node scripts/check-perf-rules.cjs   (exit 1 when it finds something). Heuristic: read each hit before acting.
const fs = require("fs"), path = require("path");
const roots = ["app/api", "lib"];
const skip = /(^|\/)(cron|_archive)(\/|$)/;
let hits = 0;
function walk(d, out = []) {
  for (const f of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, f.name);
    if (f.isDirectory()) { if (!skip.test(p)) walk(p, out); } else if (/\.tsx?$/.test(f.name)) out.push(p);
  }
  return out;
}
for (const r of roots) {
  for (const file of walk(r)) {
    const lines = fs.readFileSync(file, "utf8").split(/\r?\n/);
    let loopDepth = [];
    let run = [];
    lines.forEach((ln, i) => {
      const open = (ln.match(/\{/g) || []).length, close = (ln.match(/\}/g) || []).length;
      if (/^\s*(for|while)\s*\(/.test(ln) || /\bfor await\b/.test(ln) === false && /\.(forEach)\(\s*async/.test(ln)) loopDepth.push(open - close);
      else if (loopDepth.length) { loopDepth[loopDepth.length - 1] += open - close; if (loopDepth[loopDepth.length - 1] <= 0) loopDepth.pop(); }
      if (loopDepth.length && /\bawait\b/.test(ln) && !/Promise\.all|reader\.read|seq-ok/.test(ln)) { console.log(`LOOP-AWAIT  ${file}:${i + 1}  ${ln.trim().slice(0, 90)}`); hits++; }
      if (/^\s*(const|let)\s.*=\s*await\s+prisma\./.test(ln) || /^\s*await\s+prisma\./.test(ln)) run.push(i + 1); else if (ln.trim() && !/^\s*(\/\/|\*)/.test(ln)) run = [];
      if (run.length === 4) { console.log(`SERIAL-DB   ${file}:${run[0]}-${run[3]}  4 awaited queries in a row: independent ones belong in Promise.all`); hits++; run = []; }
    });
  }
}
console.log(hits ? `\n${hits} thing(s) to look at.` : "Clean.");
process.exit(hits ? 1 : 0);
