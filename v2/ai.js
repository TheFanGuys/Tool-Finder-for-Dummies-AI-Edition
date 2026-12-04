/* Tool Finder v2 — live AI demos that run on the visitor's own device.
   Uses Transformers.js (free, open source). Models download once from Hugging Face,
   then the browser caches them. No API key, nothing sent to a server. */
const LIB = 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2/dist/transformers.min.js';
let lib = null, device = null;
const pipes = {};

async function getLib() {
  if (!lib) lib = await import(LIB);
  if (!device) {
    device = 'wasm';
    try { if (navigator.gpu && await navigator.gpu.requestAdapter()) device = 'webgpu'; } catch (e) {}
  }
  return lib;
}

const DEMOS = {
  chat: {
    size: 'a few hundred MB, one time',
    model: 'HuggingFaceTB/SmolLM2-360M-Instruct', task: 'text-generation',
    opts: () => ({ dtype: device === 'webgpu' ? 'q4f16' : 'q4', device }),
    note: 'A tiny model, so it makes mistakes. That is part of the lesson: always check AI answers.'
  },
  tag: {
    size: 'about 20 MB, one time',
    model: 'Xenova/mobilevit-small', task: 'image-classification',
    opts: () => ({ device: 'wasm' }),
    note: 'It knows about 1,000 everyday things. Your photo never leaves your device.'
  },
  listen: {
    size: 'about 40–80 MB, one time',
    model: 'onnx-community/whisper-tiny.en', task: 'automatic-speech-recognition',
    opts: () => ({ device: 'wasm' }),
    note: 'English only. Your recording never leaves your device.'
  }
};

const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

async function load(key, ui) {
  if (pipes[key]) return pipes[key];
  const d = DEMOS[key];
  ui.status('Getting the AI library…', 2);
  const { pipeline } = await getLib();
  const files = {};
  ui.status('Downloading the model (' + d.size + ')…', 5);
  pipes[key] = await pipeline(d.task, d.model, {
    ...d.opts(),
    progress_callback: p => {
      if (p.status === 'progress' && p.total) {
        files[p.file] = [p.loaded, p.total];
        let a = 0, b = 0; for (const f in files) { a += files[f][0]; b += files[f][1]; }
        ui.status('Downloading: ' + (a / 1e6).toFixed(0) + ' of ' + (b / 1e6).toFixed(0) + ' MB', Math.max(5, Math.round(a / b * 100)));
      }
    }
  });
  ui.status('Ready. Runs on your ' + (device === 'webgpu' && key === 'chat' ? 'graphics chip' : 'processor') + '.', 100);
  return pipes[key];
}

/* turn any audio file into 16 kHz mono samples, which Whisper needs */
async function toSamples(blob) {
  const buf = await blob.arrayBuffer();
  const AC = window.AudioContext || window.webkitAudioContext;
  const ac = new AC();
  const audio = await new Promise((res, rej) => ac.decodeAudioData(buf, res, rej));
  ac.close && ac.close();
  const len = Math.ceil(audio.duration * 16000);
  const off = new OfflineAudioContext(1, len, 16000);
  const src = off.createBufferSource(); src.buffer = audio; src.connect(off.destination); src.start();
  const out = await off.startRendering();
  return out.getChannelData(0);
}

export function mountDemos(root) {
  const host = root.querySelector('#demo');
  const tabs = [...root.querySelectorAll('[data-demo]')];
  let current = 'chat';

  function frame(key, body) {
    host.innerHTML = body + `<div class="bar" aria-hidden="true"><i></i></div><p class="note" aria-live="polite" data-status>${pipes[key] ? 'Ready.' : 'Not loaded yet. Download size: ' + DEMOS[key].size + '.'}</p><p class="note">${esc(DEMOS[key].note)}</p>`;
    const bar = host.querySelector('.bar i'), st = host.querySelector('[data-status]');
    if (pipes[key]) bar.style.width = '100%';
    return { status: (t, pct) => { st.textContent = t; if (pct != null) bar.style.width = pct + '%'; } };
  }
  function fail(ui, e) {
    console.error(e);
    const m = (e && e.message) || '';
    if (/fetch|network|load failed|404|403/i.test(m)) ui.status('Could not download the model. Check your connection and try again.', 0);
    else ui.status('Sorry, this device could not run it (' + m.slice(0, 100) + '). Try a newer browser or a computer.', 0);
  }

  const views = {
    chat() {
      const ui = frame('chat', `<div class="out" data-out><span class="me">Ask anything short, like "What is a VFD, in one sentence?"</span></div>
        <form class="row" data-f><label class="sr" for="chatIn">Your message</label><input id="chatIn" type="text" maxlength="300" placeholder="Type a question" required><button class="btn dark" type="submit">${pipes.chat ? 'Send' : 'Start + send'}</button></form>`);
      const out = host.querySelector('[data-out]'), f = host.querySelector('[data-f]'), inp = f.querySelector('input'), btn = f.querySelector('button');
      const history = [{ role: 'system', content: 'You are a friendly helper for beginners. Answer in plain English, in 3 short sentences or fewer.' }];
      f.addEventListener('submit', async e => {
        e.preventDefault();
        const q = inp.value.trim(); if (!q) return;
        inp.value = ''; btn.disabled = true;
        if (out.querySelector('.me') && history.length === 1) out.innerHTML = '';
        out.insertAdjacentHTML('beforeend', `<div class="me">You: ${esc(q)}</div>`);
        const ans = document.createElement('div'); ans.style.marginBottom = '12px'; ans.textContent = 'AI: …'; out.append(ans);
        try {
          const gen = await load('chat', ui); btn.textContent = 'Send';
          history.push({ role: 'user', content: q });
          const { TextStreamer } = await getLib();
          let text = '';
          const streamer = new TextStreamer(gen.tokenizer, { skip_prompt: true, skip_special_tokens: true, callback_function: t => { text += t; ans.textContent = 'AI: ' + text; out.scrollTop = out.scrollHeight; } });
          const r = await gen(history.slice(-7), { max_new_tokens: 160, do_sample: false, streamer });
          const final = r[0].generated_text.at(-1).content || text;
          ans.textContent = 'AI: ' + final.trim();
          history.push({ role: 'assistant', content: final });
        } catch (err) { ans.textContent = 'AI: (could not answer)'; fail(ui, err); }
        btn.disabled = false; out.scrollTop = out.scrollHeight;
      });
    },
    tag() {
      const ui = frame('tag', `<div class="out" data-out><span class="me">Choose a photo. The AI will guess what is in it.</span></div>
        <div class="row"><label class="btn dark" for="tagIn" style="cursor:pointer">Choose a photo</label><input id="tagIn" type="file" accept="image/*" class="sr"></div>`);
      const out = host.querySelector('[data-out]');
      host.querySelector('#tagIn').addEventListener('change', async e => {
        const file = e.target.files[0]; if (!file) return;
        const url = URL.createObjectURL(file);
        out.innerHTML = `<img src="${url}" alt="Your photo" style="max-height:180px;border-radius:10px;margin-bottom:10px"><div data-r>Thinking…</div>`;
        try {
          const clf = await load('tag', ui);
          const r = await clf(url, { top_k: 5 });
          out.querySelector('[data-r]').innerHTML = '<b>I see:</b><br>' + r.map(x => `<span class="chip">${esc(x.label.split(',')[0])} · ${Math.round(x.score * 100)}%</span>`).join('');
        } catch (err) { out.querySelector('[data-r]').textContent = '(could not tag this photo)'; fail(ui, err); }
      });
    },
    listen() {
      const canRec = !!(navigator.mediaDevices && window.MediaRecorder);
      const ui = frame('listen', `<div class="out" data-out><span class="me">Record up to 15 seconds, or choose a voice memo. The AI will type out what was said.</span></div>
        <div class="row">${canRec ? '<button class="btn hot" type="button" data-rec>Record</button>' : ''}<label class="btn dark" for="audIn" style="cursor:pointer">Choose an audio file</label><input id="audIn" type="file" accept="audio/*,video/*" class="sr"></div>`);
      const out = host.querySelector('[data-out]');
      async function run(blob) {
        out.innerHTML = '<div data-r>Listening…</div>';
        try {
          const asr = await load('listen', ui);
          const samples = await toSamples(blob);
          ui.status('Typing it out…');
          const r = await asr(samples, { chunk_length_s: 30 });
          out.querySelector('[data-r]').textContent = '"' + (r.text || '').trim() + '"';
          ui.status('Done. Ran on your device.', 100);
        } catch (err) { out.querySelector('[data-r]').textContent = '(could not read this audio)'; fail(ui, err); }
      }
      host.querySelector('#audIn').addEventListener('change', e => { const f = e.target.files[0]; if (f) run(f); });
      const rec = host.querySelector('[data-rec]');
      if (rec) {
        let mr = null, timer = null;
        rec.addEventListener('click', async () => {
          if (mr && mr.state === 'recording') { mr.stop(); return; }
          try {
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            const chunks = []; mr = new MediaRecorder(stream);
            mr.ondataavailable = e => chunks.push(e.data);
            mr.onstop = () => { clearTimeout(timer); stream.getTracks().forEach(t => t.stop()); rec.textContent = 'Record'; run(new Blob(chunks, { type: mr.mimeType })); };
            mr.start(); rec.textContent = 'Stop'; out.innerHTML = '<div>Recording… tap Stop when done.</div>';
            timer = setTimeout(() => mr.state === 'recording' && mr.stop(), 15000);
            load('listen', ui).catch(() => {});
          } catch (err) { ui.status('Microphone not allowed. You can choose an audio file instead.', 0); }
        });
      }
    }
  };

  function open(key) {
    current = key;
    tabs.forEach(t => t.setAttribute('aria-selected', t.dataset.demo === key));
    views[key]();
  }
  tabs.forEach(t => t.addEventListener('click', () => open(t.dataset.demo)));
  const want = new URLSearchParams(location.search).get('demo');
  open(DEMOS[want] ? want : current);
}
