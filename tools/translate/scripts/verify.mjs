// Patched vs original: same code everywhere, every non-ui string unchanged.
import { readFileSync } from 'node:fs';
const P = await import(process.argv[2]);
const a = P.parseIpo(new Uint8Array(readFileSync(process.argv[3]))), b = P.parseIpo(new Uint8Array(readFileSync(process.argv[4])));
const usage = JSON.parse(readFileSync(process.argv[5], 'utf8'));
const code = (f) => {
  const out = [];
  const fn = (x) => x && out.push(x.instructions.map((i) => `${i.opcode},${i.operand1},${i.operand2}`).join(';'));
  for (const x of f.functions.values()) fn(x);
  for (const s of f.screens.values()) { fn(s.allocFunc); fn(s.initFunc); for (const l of s.lines) { fn(l.func); l.controls.forEach((c) => fn(c.func)); } }
  for (const m of f.menus.values()) { fn(m.func); m.items.forEach((i) => fn(i.func)); }
  for (const sm of f.stateMachines.values()) { fn(sm.func); sm.states.forEach((s) => fn(s.func)); }
  return out.join('|');
};
const ui = new Set(usage.patches.map((p) => p.index));
let changedNonUi = 0;
a.constants.values.forEach((c, i) => { if (!ui.has(i) && String(c.value) !== String(b.constants.values[i].value)) changedNonUi++; });
console.log('code identical:', code(a) === code(b), '| constants', a.constants.values.length, b.constants.values.length, '| non-ui changed:', changedNonUi);
