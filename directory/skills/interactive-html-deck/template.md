# template.md

The starting point of every deck: the stage, the controls and the Sim engine (objects moving between boxes).

Copy everything inside the fenced block into a new `.html` file; the block is the complete page.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Deck title</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>
/* Starter for interactive-html-deck: fixed 1280x720 stage, step builds, one sim slide. Other engines: example.html */
:root{
  --bg:#d9dee6; --stage:#fbfcfe; --surface:#fff; --surface-2:#eaeef4; --ink:#0f1726; --muted:#4a5568; --line:#c3ccd9;
  --accent:#1d5bd6; --accent-soft:#e2ebfc; --amber:#c05a00; --amber-soft:#fff0dd; --ok:#11804a; --ok-soft:#e0f4e9; --bad:#c62828; --bad-soft:#fde6e6;
  --f-body:"Onest",system-ui,sans-serif; --f-mono:"JetBrains Mono",ui-monospace,Menlo,monospace;
  color-scheme:light;
}
*,*::before,*::after{box-sizing:border-box}
html,body{height:100%;overflow:hidden;margin:0}
body{background:var(--bg);color:var(--ink);font-family:var(--f-body);display:flex;flex-direction:column}
.viewport{flex:1;min-height:0;position:relative;overflow:hidden}
.stage{position:absolute;left:50%;top:50%;width:1280px;height:720px;transform:translate(-50%,-50%) scale(var(--sc,1));background:var(--stage);border-radius:14px;box-shadow:0 10px 40px rgba(15,23,38,.18);overflow:hidden}
.bar{display:flex;align-items:center;gap:10px;padding:8px 16px;font:14px var(--f-mono);color:var(--muted)}
.bar .sp{flex:1}
.bar button{font:600 14px var(--f-mono);border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:7px;padding:6px 11px;cursor:pointer}
.prog{position:absolute;left:0;bottom:0;height:4px;background:var(--accent);transition:width .4s}
.notes{display:none;max-height:30vh;overflow:auto;padding:12px 24px;background:var(--amber-soft);font-size:clamp(16px,1.15vw,21px);line-height:1.55;border-top:2px solid var(--amber)}
.notes p{margin:0 0 .4em} .notes ul,.notes ol{margin:0 0 .4em;padding-left:1.3em} .notes li{margin:.1em 0}
body.shownotes .notes{display:block}
body.rec,body.rec *{cursor:none!important}

.slide{position:absolute;inset:0;padding:44px 64px;opacity:0;visibility:hidden;transition:opacity .35s,visibility .35s}
.slide.on{opacity:1;visibility:visible}
.slide aside{display:none}
.eyebrow{font:600 17px var(--f-body);color:var(--accent)}
h1,h2{font-weight:700;letter-spacing:-.01em;text-wrap:balance;margin:0}
h1{font-size:54px;line-height:1.08}
h2{font-size:30px;line-height:1.18;margin-top:8px;max-width:1150px}
.big{font-size:22px;line-height:1.45;color:var(--muted)}
code{font-family:var(--f-mono);font-size:.9em;background:var(--surface-2);padding:1px 6px;border-radius:5px}
[data-step]{opacity:0;transform:translateY(14px);transition:opacity .45s,transform .45s}
[data-step].shown{opacity:1;transform:none}

/* scenario line, stage, narration strip */
.uc{position:absolute;left:64px;right:64px;top:154px;font:500 18px/1.4 var(--f-body);background:var(--accent-soft);border-radius:10px;padding:9px 16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.uc b{color:var(--accent)}
.simbox{position:absolute;left:64px;top:210px;width:1152px;height:340px}
.narr{position:absolute;left:64px;right:64px;top:562px;display:grid;grid-template-columns:190px minmax(0,1fr);gap:26px;border-top:2px solid var(--line);padding-top:16px}
.narr .t b{font-weight:700;color:var(--ink)}
a,.notes code{white-space:nowrap}
.fit{display:block;white-space:nowrap;overflow:hidden}
.narr .k{font:600 16px var(--f-body);color:var(--accent);padding-top:3px}
.narr .t{font-size:20px;line-height:1.45;transition:opacity .2s}
.narr .t.fade{opacity:0}

/* sim: boxes with slots, items move between them */
.box{position:absolute;top:0;border:2.5px solid var(--line);border-radius:16px;background:var(--surface);transition:left .7s cubic-bezier(.3,.7,.2,1),opacity .6s,border-color .4s}
.box .nh{padding:11px 14px 0;font:600 18px var(--f-mono)}
.box.new{border-color:var(--ok)} .box.cordon{border-color:var(--amber);background:var(--amber-soft)} .box.off{opacity:0}
.item{position:absolute;left:0;top:0;height:42px;border-radius:10px;display:flex;justify-content:space-between;align-items:center;padding:0 12px;font:600 16px var(--f-mono);background:var(--accent-soft);color:var(--accent);transition:transform .7s cubic-bezier(.3,.7,.2,1),opacity .5s,background .4s}
.item i{font:500 15px var(--f-body);font-style:normal}
.item.s{background:var(--ok-soft);color:var(--ok)} .item.t{background:var(--bad-soft);color:var(--bad)} .item.p{background:var(--amber-soft);color:var(--amber)}
.item.off{opacity:0}
.health{position:absolute;left:0;font:600 16px var(--f-mono);color:var(--muted)}
.health .c{margin-left:14px;color:var(--ok)} .health .c.bad{color:var(--bad)}

/* type: one scale for a 1280x720 stage; nothing on the stage under 15px (about 22px on a 1080p screen) */
body{font-synthesis:none;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;text-rendering:optimizeLegibility}
.big,.narr .t,.uc,.notes,.ask span,.tile .d{text-wrap:pretty}
#where,.tile .n,.lbl,.health,.hbar{font-variant-numeric:tabular-nums}
/* reduced motion: every step still changes, nothing travels */
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition-duration:0s!important;animation:none!important}.pk{display:none}}
/* print or PDF: one 1280x720 page per slide at its last step (Ctrl+P, or ?print for headless Chrome) */
@page{size:1280px 720px;margin:0}
@media print{
  *{transition:none!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  html,body{height:auto;overflow:visible;display:block;background:#fff}
  .viewport{overflow:visible}
  .stage{position:static;transform:none;width:1280px;height:auto;border-radius:0;box-shadow:none;overflow:visible;background:none}
  .slide{position:relative;inset:auto;width:1280px;height:720px;opacity:1;visibility:visible;overflow:hidden;break-after:page;background:var(--stage)}
  .bar,.prog,.notes{display:none!important}
  .map .ml{opacity:1!important} /* lines fade in on the next frame, which print does not wait for */
}
</style>
</head>
<body>
<div class="viewport" id="vp"><div class="stage" id="stage">

<section class="slide" data-steps="1" data-id="title">
  <div class="eyebrow" style="margin-top:28px">Topic · audience</div>
  <h1 style="margin-top:22px;max-width:760px">The main point of the deck in one sentence</h1>
  <p class="big" style="margin-top:28px;max-width:640px">What changes and what we need from you.</p>
  <p style="position:absolute;left:64px;bottom:44px;font:15px var(--f-mono);color:var(--muted)">→ next step · ← back · N notes · F full screen</p>
  <aside>Speaker notes: detail that does not fit on the slide.</aside>
</section>

<section class="slide" data-steps="3" data-id="demo">
  <div class="eyebrow">Problem · 1 of 3</div>
  <h2>One message per slide</h2>
  <div class="uc"><b>Scenario.</b> One line: what is happening on this slide.</div>
  <div class="simbox" id="d-sim"></div>
  <div class="narr"><div class="k" id="d-k"></div><div class="t" id="d-t"></div></div>
  <aside>Notes for an animated slide.</aside>
</section>

<section class="slide" data-steps="2" data-id="list">
  <div class="eyebrow">Solution</div>
  <h2>Builds without animation: fragments with data-step</h2>
  <p class="big" style="margin-top:40px" data-step="0">Shown at once.</p>
  <p class="big" style="margin-top:20px" data-step="1">Appears at step 2.</p>
  <aside></aside>
</section>

</div></div>
<div class="notes" id="notes"></div>
<div class="bar"><span id="where"></span><span class="sp"></span><button id="prev">←</button><button id="next">→</button></div>
<div class="prog" id="prog"></div>

<script>
(() => {
const $ = s => document.querySelector(s);
const stage = $('#stage'), vp = $('#vp');
const fit = () => stage.style.setProperty('--sc', Math.min(vp.clientWidth / 1280, vp.clientHeight / 720) * .97);
addEventListener('resize', fit); fit();
if (new URLSearchParams(location.search).has('rec')) document.body.classList.add('rec'); // ?rec: hide cursor for recording

/* sim: show(state) where state = [[boxId, label, cls, ['item:st<from', ...]], ...]; every step is a full state */
function Sim(el, W, GAP, slots) {
  const boxes = {}, items = {}, TOP = 52, PITCH = 52;
  const health = document.createElement('div'); health.className = 'health'; el.appendChild(health);
  const mk = (map, id, cls, html) => map[id] || (map[id] = Object.assign(el.appendChild(document.createElement('div')), { className: cls + ' off', innerHTML: html }));
  return (state, want) => {
    const seen = new Set(), tgt = {};
    state.forEach(([id, label, cls, list], i) => {
      seen.add(id); const b = mk(boxes, id, 'box', '<div class="nh"></div>'), x = i * (W + GAP);
      Object.assign(b.style, { left: x + 'px', width: W + 'px', height: TOP + slots * PITCH + 6 + 'px' });
      b.className = 'box ' + (cls || ''); b.querySelector('.nh').textContent = label;
      list.forEach((spec, k) => { const [main, from] = spec.split('<'), [n, st] = main.split(':'); tgt[n] = { x: x + 12, y: TOP + k * PITCH, st, from }; });
    });
    Object.entries(tgt).forEach(([n, t]) => {
      const it = mk(items, n, 'item', '<span></span><i></i>'); it.style.width = W - 24 + 'px';
      if (it.classList.contains('off')) { // new item: fly in from its source, or rise into place
        const src = t.from && items[t.from] && !items[t.from].classList.contains('off') ? items[t.from].dataset.pos : `${t.x}px,${t.y + 24}px`;
        it.style.transition = 'none'; it.style.transform = `translate(${src})`; void it.offsetWidth; it.style.transition = '';
      }
      it.dataset.pos = `${t.x}px,${t.y}px`; it.style.transform = `translate(${it.dataset.pos})`;
      it.className = 'item ' + t.st; it.querySelector('span').textContent = n;
      it.querySelector('i').textContent = { s: 'starting', t: 'Terminating', p: 'Pending' }[t.st] || '';
    });
    Object.keys(boxes).forEach(id => seen.has(id) || boxes[id].classList.add('off'));
    Object.keys(items).forEach(id => tgt[id] || items[id].classList.add('off'));
    health.style.top = TOP + slots * PITCH + 28 + 'px';
    health.innerHTML = 'ready' + Object.entries(want).map(([svc, w]) => {
      const n = Object.entries(tgt).filter(([nm, t]) => nm.split('-')[0] === svc && t.st === 'r').length;
      return `<span class="c${n === 0 ? ' bad' : ''}">${svc} ${Math.min(n, w)}/${w}</span>`;
    }).join('');
  };
}
function narrate(p, k, txt) {
  const t = $(`#${p}-t`); $(`#${p}-k`).textContent = k;
  if (t.dataset.v === txt) return; t.dataset.v = txt; t.classList.add('fade');
  setTimeout(() => { t.innerHTML = t.dataset.v; t.classList.remove('fade'); }, 160);
}
function simSlide(p, W, GAP, slots, want, steps) {
  const show = Sim($(`#${p}-sim`), W, GAP, slots);
  return k => { const s = steps[k]; show(s.n, s.want || want); narrate(p, s.k || `Step ${k + 1} of ${steps.length}`, s.m); };
}

const R = {};
R.title = R.list = () => {};
R.demo = simSlide('d', 360, 36, 4, { app: 2 }, [
  { m: 'Two nodes, service <b>app</b> with 2 replicas.', n: [['A', 'node-A', '', ['app-1:r', 'db-1:r']], ['B', 'node-B', '', ['app-2:r']]] },
  { m: 'node-B is being replaced: pod <code>app-2</code> is Terminating, <b>a new pod starts on node-C</b>.', n: [['A', 'node-A', '', ['app-1:r', 'db-1:r']], ['B', 'node-B', 'cordon', ['app-2:t']], ['C', 'node-C', 'new', ['app-3:s<app-2']]] },
  { m: 'node-B is gone; the service kept <b>at least one ready replica</b> the whole time.', n: [['A', 'node-A', '', ['app-1:r', 'db-1:r']], ['C', 'node-C', '', ['app-3:r']]] }
]);

/* .fit: shrink the font until the line fits its box (links and commands never wrap) */
function fitText(root) {
  root.querySelectorAll('.fit').forEach(el => {
    el.style.fontSize = ''; let f = parseFloat(getComputedStyle(el).fontSize);
    while (el.scrollWidth > el.clientWidth && f > 11) { f -= 0.5; el.style.fontSize = f + 'px'; }
  });
}
document.fonts.ready.then(() => fitText(stage));

/* navigation: renderer R[id](k) rebuilds the whole state for step k */
const slides = [...document.querySelectorAll('.slide')];
let s = 0, k = 0;
function render() {
  slides.forEach((el, i) => el.classList.toggle('on', i === s));
  const el = slides[s], steps = +el.dataset.steps;
  el.querySelectorAll('[data-step]').forEach(f => f.classList.toggle('shown', k >= +f.dataset.step));
  R[el.dataset.id](k);
  $('#where').textContent = `${s + 1}/${slides.length}` + (steps > 1 ? ` · step ${k + 1}/${steps}` : '');
  $('#prog').style.width = (s + (k + 1) / steps) / slides.length * 100 + '%';
  $('#notes').innerHTML = el.querySelector('aside')?.innerHTML || '';
  history.replaceState(null, '', `#s${s + 1}` + (k ? `-${k + 1}` : ''));
}
const next = () => { if (k < +slides[s].dataset.steps - 1) k++; else if (s < slides.length - 1) { s++; k = 0; } render(); };
const prev = () => { if (k > 0) k--; else if (s > 0) { s--; k = +slides[s].dataset.steps - 1; } render(); };
const go = (i, j = 0) => { s = Math.max(0, Math.min(slides.length - 1, i)); k = Math.max(0, Math.min(j, +slides[s].dataset.steps - 1)); render(); };
const notes = () => { document.body.classList.toggle('shownotes'); fit(); };
const fs = () => { try { (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen())?.catch?.(() => {}); } catch (e) {} };
$('#next').onclick = next; $('#prev').onclick = prev;
stage.addEventListener('click', e => { if (!e.target.closest('input,label,button,a')) next(); });
document.addEventListener('keydown', e => {
  if (['ArrowRight', 'PageDown', ' ', 'Enter'].includes(e.key)) { e.preventDefault(); next(); }
  else if (['ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); prev(); }
  else if (e.key === 'Home') go(0); else if (e.key === 'End') go(slides.length - 1);
  else if ('nNтТ'.includes(e.key)) notes(); else if ('fFаА'.includes(e.key)) fs();
});
document.addEventListener('fullscreenchange', fit);
let tx = null; // touch: swipe left = next, swipe right = back, tap = next (the click handler)
stage.addEventListener('touchstart', e => { tx = e.touches[0].clientX; }, { passive: true });
stage.addEventListener('touchend', e => {
  if (tx === null) return; const dx = e.changedTouches[0].clientX - tx; tx = null;
  if (Math.abs(dx) > 50) { e.preventDefault(); (dx < 0 ? next : prev)(); }
});
function printAll() { // draw every slide at its last step and show them all; returns where we were
  const was = [s, k];
  slides.forEach((el, i) => { s = i; k = +el.dataset.steps - 1; render(); });
  slides.forEach(el => el.classList.add('on'));
  return was;
}
let was = null;
addEventListener('beforeprint', () => { was = printAll(); });
addEventListener('afterprint', () => { if (was) go(...was); was = null; });
const m = /^#s(\d+)(?:-(\d+))?$/.exec(location.hash); go(m ? +m[1] - 1 : 0, m && m[2] ? +m[2] - 1 : 0);
if (new URLSearchParams(location.search).has('print')) printAll(); // headless --print-to-pdf
})();
</script>
</body>
</html>
```
