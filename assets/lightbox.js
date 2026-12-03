/*
 * Tap-to-zoom screenshot viewer for Tool Finder.
 * Opens real page screenshots in a floating viewer.
 * Phones/tablets: pinch to zoom, drag to move, double-tap to zoom in/out.
 * Computers: scroll wheel or trackpad pinch to zoom, drag to move, double-click, +/- and 0 keys.
 * Close with the X button, Escape, or a tap outside the picture.
 */
(function () {
  'use strict';
  const SELECTOR = '.realCapture img, .visual.shot img, img[data-zoom]';
  const MIN = 1, MAX = 6;
  let box, stage, img, caption, zoomLabel, lastFocus = null;
  let scale = 1, tx = 0, ty = 0;
  const pointers = new Map();
  let pinchStart = null, panStart = null, lastTap = 0, moved = false, lastType = 'mouse';

  function css() {
    const s = document.createElement('style');
    s.textContent = `
      .tf-lb{position:fixed;inset:0;z-index:2147483000;display:none;flex-direction:column;background:rgba(6,14,18,.94);
        -webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
      .tf-lb.open{display:flex}
      .tf-lb-bar{display:flex;align-items:center;gap:8px;padding:max(10px,env(safe-area-inset-top)) 12px 10px;color:#e8f3e4;
        font:600 14px/1.3 ui-sans-serif,-apple-system,system-ui,sans-serif}
      .tf-lb-cap{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
      .tf-lb-btn{min-width:44px;height:44px;border-radius:22px;border:1px solid #9BC79F88;background:#0F271A;color:#e8f3e4;
        font:700 20px/1 ui-sans-serif,system-ui,sans-serif;cursor:pointer;padding:0 12px}
      .tf-lb-btn:focus-visible{outline:3px solid #9BC79F;outline-offset:2px}
      .tf-lb-zoom{min-width:52px;text-align:center;font-size:13px;opacity:.85}
      .tf-lb-stage{flex:1;position:relative;overflow:hidden;touch-action:none;cursor:zoom-in;user-select:none;-webkit-user-select:none}
      .tf-lb-stage.zoomed{cursor:grab}
      .tf-lb-stage.dragging{cursor:grabbing}
      .tf-lb-img{position:absolute;left:50%;top:50%;max-width:96%;max-height:96%;transform-origin:0 0;will-change:transform;
        border-radius:6px;box-shadow:0 10px 40px #000a;-webkit-user-drag:none;user-select:none;pointer-events:none}
      .tf-lb-hint{padding:8px 12px max(12px,env(safe-area-inset-bottom));text-align:center;color:#c9d8cc;
        font:13px/1.4 ui-sans-serif,-apple-system,system-ui,sans-serif}
      @media (prefers-reduced-motion:no-preference){.tf-lb-img.ease{transition:transform .18s ease-out}}
      ${SELECTOR.split(',').map(s => s.trim() + '{cursor:zoom-in}').join('')}`;
    document.head.appendChild(s);
  }

  function build() {
    css();
    box = document.createElement('div');
    box.className = 'tf-lb';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'true');
    box.setAttribute('aria-label', 'Screenshot viewer');
    box.innerHTML = `<div class="tf-lb-bar"><span class="tf-lb-cap"></span>
        <button type="button" class="tf-lb-btn" data-act="out" aria-label="Zoom out">−</button>
        <span class="tf-lb-zoom" aria-live="polite">100%</span>
        <button type="button" class="tf-lb-btn" data-act="in" aria-label="Zoom in">+</button>
        <button type="button" class="tf-lb-btn" data-act="close" aria-label="Close viewer">✕</button></div>
      <div class="tf-lb-stage"><img class="tf-lb-img" alt=""></div>
      <div class="tf-lb-hint"></div>`;
    document.body.appendChild(box);
    stage = box.querySelector('.tf-lb-stage');
    img = box.querySelector('.tf-lb-img');
    caption = box.querySelector('.tf-lb-cap');
    zoomLabel = box.querySelector('.tf-lb-zoom');
    const touch = matchMedia('(pointer:coarse)').matches;
    box.querySelector('.tf-lb-hint').textContent = touch
      ? 'Pinch to zoom · drag to move · double-tap to zoom · tap outside to close'
      : 'Scroll or pinch to zoom · drag to move · double-click to zoom · Esc to close';

    box.querySelector('[data-act=close]').onclick = close;
    box.querySelector('[data-act=in]').onclick = () => zoomAt(scale * 1.6, center(), true);
    box.querySelector('[data-act=out]').onclick = () => zoomAt(scale / 1.6, center(), true);
    stage.addEventListener('pointerdown', down);
    stage.addEventListener('pointermove', move);
    stage.addEventListener('pointerup', up);
    stage.addEventListener('pointercancel', up);
    stage.addEventListener('wheel', wheel, { passive: false });
    // Touch double-taps are handled in up(); browsers may also send dblclick for them, so only mice use dblclick.
    stage.addEventListener('dblclick', e => { e.preventDefault(); if (lastType === 'mouse') toggleAt({ x: e.clientX, y: e.clientY }); });
    // Stop iOS Safari from zooming the whole page underneath.
    ['gesturestart', 'gesturechange', 'gestureend'].forEach(t => box.addEventListener(t, e => e.preventDefault()));
    document.addEventListener('keydown', e => { if (box.classList.contains('open')) key(e); });
    window.addEventListener('resize', () => { if (box.classList.contains('open')) apply(false); });
  }

  function center() {
    const r = stage.getBoundingClientRect();
    return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
  }

  // Image is centered with translate(-50%,-50%) then our pan/zoom; compute in stage coords.
  function base() {
    const r = stage.getBoundingClientRect();
    return { cx: r.left + r.width / 2, cy: r.top + r.height / 2, w: img.offsetWidth, h: img.offsetHeight, sw: r.width, sh: r.height };
  }

  function clamp() {
    const b = base();
    const maxX = Math.max(0, (b.w * scale - b.sw) / 2 + 20), maxY = Math.max(0, (b.h * scale - b.sh) / 2 + 20);
    tx = Math.min(maxX, Math.max(-maxX, tx));
    ty = Math.min(maxY, Math.max(-maxY, ty));
  }

  function apply(ease) {
    if (scale <= MIN + 0.001) { scale = MIN; tx = 0; ty = 0; }
    clamp();
    img.classList.toggle('ease', !!ease);
    const b = base();
    img.style.transform = `translate(${tx - (b.w * scale) / 2}px, ${ty - (b.h * scale) / 2}px) scale(${scale})`;
    stage.classList.toggle('zoomed', scale > 1);
    zoomLabel.textContent = Math.round(scale * 100) + '%';
  }

  function zoomAt(next, pt, ease) {
    next = Math.min(MAX, Math.max(MIN, next));
    const b = base();
    // Keep the point under the finger/cursor still.
    const px = pt.x - b.cx, py = pt.y - b.cy;
    tx = px - (px - tx) * (next / scale);
    ty = py - (py - ty) * (next / scale);
    scale = next;
    apply(ease);
  }

  function toggleAt(pt) {
    if (scale > 1.05) { scale = 1; tx = 0; ty = 0; apply(true); }
    else zoomAt(2.5, pt, true);
  }

  function down(e) {
    lastType = e.pointerType || 'mouse';
    stage.setPointerCapture(e.pointerId);
    pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
    moved = false;
    if (pointers.size === 2) {
      const [a, b] = [...pointers.values()];
      pinchStart = { d: Math.hypot(a.x - b.x, a.y - b.y), s: scale, tx, ty, mid: { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 } };
      panStart = null;
    } else if (pointers.size === 1) {
      panStart = { x: e.clientX, y: e.clientY, tx, ty };
    }
  }

  function move(e) {
    if (!pointers.has(e.pointerId)) return;
    pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (pointers.size === 2 && pinchStart) {
      const [a, b] = [...pointers.values()];
      const d = Math.hypot(a.x - b.x, a.y - b.y);
      const mid = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
      scale = pinchStart.s; tx = pinchStart.tx; ty = pinchStart.ty;
      zoomAt(pinchStart.s * (d / pinchStart.d), pinchStart.mid, false);
      tx += mid.x - pinchStart.mid.x;
      ty += mid.y - pinchStart.mid.y;
      apply(false);
      moved = true;
    } else if (pointers.size === 1 && panStart) {
      const dx = e.clientX - panStart.x, dy = e.clientY - panStart.y;
      if (Math.abs(dx) + Math.abs(dy) > 6) moved = true;
      if (scale > 1) {
        stage.classList.add('dragging');
        tx = panStart.tx + dx; ty = panStart.ty + dy;
        apply(false);
      }
    }
  }

  function up(e) {
    pointers.delete(e.pointerId);
    stage.classList.remove('dragging');
    if (pointers.size < 2) pinchStart = null;
    if (pointers.size === 1) {
      const p = [...pointers.values()][0];
      panStart = { x: p.x, y: p.y, tx, ty };
      return;
    }
    if (pointers.size === 0 && !moved && e.type === 'pointerup') {
      const now = Date.now();
      if (e.pointerType !== 'mouse' && now - lastTap < 300) { toggleAt({ x: e.clientX, y: e.clientY }); lastTap = 0; return; }
      lastTap = now;
      // A single tap outside the picture closes the viewer.
      const r = img.getBoundingClientRect();
      const outside = e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
      if (outside && scale <= 1.01) setTimeout(() => { if (lastTap === now) close(); }, 310);
    }
    panStart = null;
  }

  function wheel(e) {
    e.preventDefault();
    const factor = Math.exp(-e.deltaY * (e.ctrlKey ? 0.01 : 0.0025));
    zoomAt(scale * factor, { x: e.clientX, y: e.clientY }, false);
  }

  function key(e) {
    if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === '+' || e.key === '=') zoomAt(scale * 1.6, center(), true);
    else if (e.key === '-') zoomAt(scale / 1.6, center(), true);
    else if (e.key === '0') { scale = 1; apply(true); }
    else if (e.key === 'Tab') {
      const f = [...box.querySelectorAll('button')];
      const i = f.indexOf(document.activeElement);
      e.preventDefault();
      f[(i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus();
    }
  }

  function open(src, label) {
    if (!box) build();
    lastFocus = document.activeElement;
    scale = 1; tx = 0; ty = 0;
    img.alt = label || 'Screenshot';
    caption.textContent = label || 'Screenshot';
    img.onload = () => apply(false);
    img.src = src;
    box.classList.add('open');
    document.documentElement.style.overflow = 'hidden';
    apply(false);
    box.querySelector('[data-act=close]').focus();
  }

  function close() {
    if (!box) return;
    box.classList.remove('open');
    document.documentElement.style.overflow = '';
    pointers.clear();
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  function label(el) {
    const card = el.closest('article');
    const h = card && card.querySelector('h2, h3');
    return h ? h.textContent.trim() + ' — screenshot' : (el.alt || 'Screenshot');
  }

  document.addEventListener('click', e => {
    const el = e.target.closest && e.target.closest(SELECTOR);
    if (!el || !el.currentSrc && !el.src) return;
    e.preventDefault();
    e.stopPropagation();
    open(el.currentSrc || el.src, label(el));
  }, true);

  // Keyboard users: make zoomable screenshots focusable and open with Enter/Space.
  document.addEventListener('keydown', e => {
    if ((e.key === 'Enter' || e.key === ' ') && e.target.matches && e.target.matches(SELECTOR)) {
      e.preventDefault();
      open(e.target.currentSrc || e.target.src, label(e.target));
    }
  });
  const mark = root => (root.querySelectorAll ? root.querySelectorAll(SELECTOR) : []).forEach(i => {
    if (!i.hasAttribute('tabindex')) { i.tabIndex = 0; i.setAttribute('role', 'button'); i.setAttribute('aria-label', 'Zoom: ' + (i.alt || 'screenshot')); }
  });
  new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(n => n.nodeType === 1 && mark(n)))).observe(document.documentElement, { childList: true, subtree: true });
  document.addEventListener('DOMContentLoaded', () => mark(document));

  window.TFLightbox = { open, close };
})();
