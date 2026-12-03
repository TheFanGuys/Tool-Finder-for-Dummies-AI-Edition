// Confirms the browser engine (assets/ai/engine.js) tokenizes and embeds exactly like the Python build.
// Also runs a few sample searches and writes assets/ai/build-report.json.
import { readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const E = require('../../assets/ai/engine.js');

const dir = new URL('../../assets/ai/', import.meta.url);
const buf = p => { const b = readFileSync(new URL(p, dir)); return b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength); };
const json = p => JSON.parse(readFileSync(new URL(p, dir), 'utf8'));

const meta = json('model/meta.json');
const model = E.buildModel(meta, json('model/vocab.json'), buf('model/vectors.i8'), buf('model/scales.f32'));
const info = json('catalog.json');
const catalog = E.buildCatalog(info, buf('catalog.i8'), buf('catalog-scales.f32'));
const fx = JSON.parse(readFileSync('/tmp/ai-fixtures.json', 'utf8'));

let tokenMismatch = 0, worst = 1;
const problems = [];
fx.texts.forEach((t, i) => {
  const mine = E.tokenize(t, model), ref = fx.ids[i].slice(0, 512);
  if (mine.join(',') !== ref.join(',')) {
    tokenMismatch++;
    if (problems.length < 8) problems.push({ text: t.slice(0, 120), js: mine.slice(0, 30), py: ref.slice(0, 30) });
  }
  const v = E.embed(t, model), r = fx.vectors[i];
  if ((v === null) !== (r === null)) { worst = 0; return; }
  if (v) { let d = 0; for (let j = 0; j < v.length; j++) d += v[j] * r[j]; worst = Math.min(worst, d); }
});

const samples = ['I want to make a short video', 'an AI assistant that works offline', 'learn the basics of AI',
  'connect Claude to my GitHub', 'remove the background from a photo', 'write better prompts'];
const results = {};
for (const q of samples) {
  const t0 = performance.now();
  const hits = E.search(E.embed(q, model), catalog, 5);
  console.log(`search "${q}" took ${Math.round(performance.now() - t0)} ms`);
  results[q] = hits.map(h => `${h.score.toFixed(3)} ${h.url}`);
}

const report = { checked: fx.texts.length, tokenMismatch, minCosine: Number(worst.toFixed(6)), problems, samples: results, built: info.built, entries: info.count };
writeFileSync(new URL('build-report.json', dir), JSON.stringify(report, null, 1));
console.log(JSON.stringify(report, null, 1));
if (tokenMismatch > 0 || worst < 0.999) { console.error('Parity FAILED'); process.exit(1); }
console.log('Parity OK');
