/*
 * Smart search for the Tool Finder home page.
 * Loads the AI model the first time someone searches, ranks results by meaning,
 * and blends that with the existing keyword search. Runs on the visitor's device.
 */
(function () {
  'use strict';
  const BASE = 'assets/ai/';
  const PREF_KEY = 'toolfinder-smart-search';
  const TOP_K = 250, MIN_SCORE = 0.28;
  let enabled = true;
  try { enabled = localStorage.getItem(PREF_KEY) !== 'off'; } catch (e) {}

  let model = null, catalog = null, loading = null, failed = false;
  const cache = new Map();          // query text -> Map(url -> cosine)
  let pending = null, timer = 0;

  const redraw = () => { if (typeof window.TFRedraw === 'function') window.TFRedraw(); };
  const statusEl = () => document.getElementById('aiStatus');

  function setStatus(state, text) {
    const el = statusEl();
    if (!el) return;
    el.dataset.state = state;
    el.replaceChildren();
    const dot = document.createElement('span');
    dot.className = 'aiDot';
    dot.setAttribute('aria-hidden', 'true');
    const msg = document.createElement('span');
    msg.textContent = text;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'aiToggle';
    btn.textContent = enabled ? 'Turn off' : 'Turn on';
    btn.onclick = () => {
      enabled = !enabled;
      try { localStorage.setItem(PREF_KEY, enabled ? 'on' : 'off'); } catch (e) {}
      redraw();
      idle();
    };
    el.append(dot, msg, btn);
  }

  function idle() {
    if (!enabled) return setStatus('off', 'AI search is off. Results use plain keyword matching.');
    if (failed) return setStatus('error', 'AI search could not load, so these are keyword results.');
    if (model) return setStatus('ready', 'AI search is on. It ranks results by what you mean, right on your device.');
    setStatus('idle', 'AI search ranks results by what you mean. It starts with your first search.');
  }

  async function fetchBuf(path) {
    const r = await fetch(BASE + path);
    if (!r.ok) throw new Error(path + ' ' + r.status);
    return r.arrayBuffer();
  }
  async function fetchJson(path) {
    const r = await fetch(BASE + path);
    if (!r.ok) throw new Error(path + ' ' + r.status);
    return r.json();
  }

  function load() {
    if (loading) return loading;
    setStatus('loading', 'Waking up the AI. This downloads about 10 MB the first time only.');
    loading = (async () => {
      const info = await fetchJson('catalog.json?h=' + Math.floor(Date.now() / 3600000));
      const v = '?v=' + encodeURIComponent(info.hash || info.built || '1');
      const [meta, vocab, vecs, scales, cvecs, cscales] = await Promise.all([
        fetchJson('model/meta.json' + v), fetchJson('model/vocab.json' + v),
        fetchBuf('model/vectors.i8' + v), fetchBuf('model/scales.f32' + v),
        fetchBuf('catalog.i8' + v), fetchBuf('catalog-scales.f32' + v)
      ]);
      model = TFEngine.buildModel(meta, vocab, vecs, scales);
      catalog = TFEngine.buildCatalog(info, cvecs, cscales);
      idle();
    })().catch(err => {
      console.warn('Smart search unavailable:', err);
      failed = true;
      idle();
    });
    return loading;
  }

  function compute(text) {
    const q = TFEngine.embed(text, model);
    const scores = new Map();
    if (q) for (const hit of TFEngine.search(q, catalog, TOP_K)) if (hit.score >= MIN_SCORE) scores.set(hit.url, hit.score);
    cache.set(text, scores);
    if (cache.size > 40) cache.delete(cache.keys().next().value);
    return scores;
  }

  function schedule(text) {
    if (!enabled || failed || pending === text) return;
    pending = text;
    clearTimeout(timer);
    timer = setTimeout(async () => {
      await load();
      if (!model || pending !== text) return;
      const t0 = performance.now();
      const found = compute(text);
      pending = null;
      const ms = Math.max(1, Math.round(performance.now() - t0));
      redraw();
      setStatus('ready', `AI search found ${found.size} close matches in ${ms} ms, right on your device.`);
    }, model ? 250 : 450);
  }

  /*
   * Called by draw(). Takes the keyword scores (url -> score) and returns blended scores.
   * Until the AI has an answer for this text, the keyword scores are returned unchanged.
   */
  function merge(text, keywordScores) {
    text = (text || '').trim();
    if (!enabled || failed || !text) return keywordScores;
    const ai = cache.get(text);
    if (!ai) { schedule(text); return keywordScores; }
    const out = new Map();
    for (const [url, cos] of ai) out.set(url, cos * 100 + Math.min(keywordScores.get(url) || 0, 40) * 0.6);
    for (const [url, kw] of keywordScores) if (!out.has(url)) out.set(url, kw * 0.6);
    return out;
  }

  function prefetch() {
    if (!enabled || model || loading) return;
    const c = navigator.connection;
    if (c && (c.saveData || /2g/.test(c.effectiveType || ''))) return;
    load();
  }

  window.TFSmart = { merge, prefetch, isOn: () => enabled && !!model };
  document.addEventListener('DOMContentLoaded', () => {
    idle();
    document.querySelectorAll('#search,#ideaText').forEach(i => i.addEventListener('focus', prefetch, { once: true }));
  });
  if (document.readyState !== 'loading') idle();
})();
