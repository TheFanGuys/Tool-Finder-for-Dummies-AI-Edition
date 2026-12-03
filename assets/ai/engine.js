/*
 * Tool Finder smart-search engine.
 *
 * Runs a small "static embedding" AI model (Model2Vec potion-base-8M by Minish Lab)
 * entirely in the visitor's browser. It turns a sentence into a list of numbers that
 * captures its meaning, then compares it with pre-computed numbers for every catalog
 * entry. Nothing typed by the visitor is sent anywhere.
 *
 * Works in browsers (window.TFEngine) and in Node for the build-time parity test.
 */
(function (root, factory) {
  const api = factory();
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.TFEngine = api;
})(typeof self !== 'undefined' ? self : globalThis, function () {
  'use strict';

  // ---------- BERT-style WordPiece tokenizer (matches Hugging Face `tokenizers`) ----------
  const ASCII_PUNCT = /[!-\/:-@\[-`{-~]/;
  let UNICODE_PUNCT;
  try { UNICODE_PUNCT = new RegExp('\\p{P}', 'u'); } catch (e) { UNICODE_PUNCT = ASCII_PUNCT; }
  let MARK;
  try { MARK = new RegExp('\\p{Mn}', 'gu'); } catch (e) { MARK = /[̀-ͯ]/g; }
  let CONTROL;
  try { CONTROL = new RegExp('^[\\p{Cc}\\p{Cf}]$', 'u'); } catch (e) { CONTROL = /^[\x00-\x1f\x7f]$/; }
  let WHITESPACE;
  try { WHITESPACE = new RegExp('^[\\s\\p{Zs}]$', 'u'); } catch (e) { WHITESPACE = /^\s$/; }

  function isChinese(cp) {
    return (cp >= 0x4e00 && cp <= 0x9fff) || (cp >= 0x3400 && cp <= 0x4dbf) ||
      (cp >= 0x20000 && cp <= 0x2a6df) || (cp >= 0x2a700 && cp <= 0x2b73f) ||
      (cp >= 0x2b740 && cp <= 0x2b81f) || (cp >= 0x2b820 && cp <= 0x2ceaf) ||
      (cp >= 0xf900 && cp <= 0xfaff) || (cp >= 0x2f800 && cp <= 0x2fa1f);
  }

  function normalize(text, cfg) {
    let out = '';
    for (const ch of text) {
      const cp = ch.codePointAt(0);
      if (cfg.cleanText) {
        if (cp === 0 || cp === 0xfffd) continue;
        if (ch === '\t' || ch === '\n' || ch === '\r') { out += ' '; continue; }
        if (CONTROL.test(ch)) continue;
        if (WHITESPACE.test(ch)) { out += ' '; continue; }
      }
      if (cfg.chineseChars && isChinese(cp)) { out += ' ' + ch + ' '; continue; }
      out += ch;
    }
    if (cfg.stripAccents) out = out.normalize('NFD').replace(MARK, '');
    if (cfg.lowercase) out = out.toLowerCase();
    return out;
  }

  function preTokenize(text) {
    const words = [];
    let cur = '';
    for (const ch of text) {
      if (/\s/.test(ch)) { if (cur) words.push(cur); cur = ''; continue; }
      if (ASCII_PUNCT.test(ch) || UNICODE_PUNCT.test(ch)) {
        if (cur) words.push(cur);
        words.push(ch);
        cur = '';
        continue;
      }
      cur += ch;
    }
    if (cur) words.push(cur);
    return words;
  }

  function wordPiece(word, vocab, cfg) {
    const chars = Array.from(word);
    if (chars.length > cfg.maxCharsPerWord) return [cfg.unkId];
    const ids = [];
    let start = 0;
    while (start < chars.length) {
      let end = chars.length, found = -1;
      while (start < end) {
        let piece = chars.slice(start, end).join('');
        if (start > 0) piece = cfg.prefix + piece;
        const id = vocab.get(piece);
        if (id !== undefined) { found = id; break; }
        end--;
      }
      if (found < 0) return [cfg.unkId];
      ids.push(found);
      start = end;
    }
    return ids;
  }

  function tokenize(text, model) {
    const cfg = model.cfg;
    const ids = [];
    for (const w of preTokenize(normalize(String(text || ''), cfg))) {
      for (const id of wordPiece(w, model.vocab, cfg)) {
        if (id !== cfg.unkId && id !== undefined && id !== null) ids.push(id);
        if (ids.length >= cfg.maxTokens) return ids;
      }
    }
    return ids;
  }

  // ---------- Embedding ----------
  function embed(text, model) {
    const dim = model.dim, out = new Float32Array(dim);
    const ids = tokenize(text, model);
    if (!ids.length) return null;
    for (const id of ids) {
      const s = model.scales[id], off = id * dim;
      for (let j = 0; j < dim; j++) out[j] += model.vectors[off + j] * s;
    }
    let norm = 0;
    for (let j = 0; j < dim; j++) norm += out[j] * out[j];
    norm = Math.sqrt(norm) || 1;
    for (let j = 0; j < dim; j++) out[j] /= norm;
    return out;
  }

  // ---------- Catalog search ----------
  function search(qvec, catalog, k) {
    const dim = catalog.dim, n = catalog.count, scores = new Float32Array(n);
    for (let i = 0; i < n; i++) {
      let dot = 0;
      const off = i * dim;
      for (let j = 0; j < dim; j++) dot += qvec[j] * catalog.vectors[off + j];
      scores[i] = dot * catalog.scales[i];
    }
    const idx = Array.from({ length: n }, (_, i) => i);
    idx.sort((a, b) => scores[b] - scores[a]);
    return idx.slice(0, k).map(i => ({ url: catalog.urls[i], score: scores[i] }));
  }

  function buildModel(meta, vocabList, vectorsBuf, scalesBuf) {
    const vocab = new Map();
    vocabList.forEach((t, i) => { if (t !== null && t !== undefined) vocab.set(t, i); });
    return {
      dim: meta.dim,
      vocab,
      vectors: new Int8Array(vectorsBuf),
      scales: new Float32Array(scalesBuf),
      cfg: {
        lowercase: !!meta.tokenizer.lowercase,
        stripAccents: !!meta.tokenizer.stripAccents,
        cleanText: meta.tokenizer.cleanText !== false,
        chineseChars: meta.tokenizer.chineseChars !== false,
        prefix: meta.tokenizer.prefix || '##',
        maxCharsPerWord: meta.tokenizer.maxCharsPerWord || 100,
        unkId: meta.tokenizer.unkId,
        maxTokens: meta.maxTokens || 512
      }
    };
  }

  function buildCatalog(info, vectorsBuf, scalesBuf) {
    return {
      dim: info.dim,
      count: info.urls.length,
      urls: info.urls,
      vectors: new Int8Array(vectorsBuf),
      scales: new Float32Array(scalesBuf)
    };
  }

  return { normalize, preTokenize, tokenize, embed, search, buildModel, buildCatalog };
});
