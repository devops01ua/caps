# example.md

A 6-slide example deck with the Graph, MeaningMap, Lists, Terminal and bar engines. Every number and every line of output in it is illustrative.

Copy everything inside the fenced block into a new `.html` file; the block is the complete page.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hybrid search example</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#d9dee6; --stage:#fbfcfe; --surface:#fff; --surface-2:#eaeef4; --ink:#0f1726; --muted:#4a5568; --line:#c3ccd9; --edge:#9aa7ba;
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
.notes b{color:var(--amber)}
body.shownotes .notes{display:block}

.slide{position:absolute;inset:0;padding:44px 64px;opacity:0;visibility:hidden;transition:opacity .35s,visibility .35s}
.slide.on{opacity:1;visibility:visible}
.slide aside{display:none}
.eyebrow{font:600 17px var(--f-body);color:var(--accent)}
h1,h2{font-weight:700;letter-spacing:-.01em;text-wrap:balance;margin:0}
h1{font-size:54px;line-height:1.08}
h2{font-size:30px;line-height:1.18;margin-top:8px;max-width:1150px}
.big{font-size:22px;line-height:1.45;color:var(--muted)}
code{font-family:var(--f-mono);font-size:.88em;background:var(--surface-2);padding:1px 6px;border-radius:5px}
[data-step]{opacity:0;transform:translateY(14px);transition:opacity .45s,transform .45s}
[data-step].shown{opacity:1;transform:none}

.uc{position:absolute;left:64px;right:64px;top:154px;font:500 18px/1.4 var(--f-body);background:var(--accent-soft);border-radius:10px;padding:9px 16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.uc b{color:var(--accent)}
.narr .t b,.big b{font-weight:700;color:var(--ink)}
.ask span b,.ask li b{display:inline;font:inherit;font-weight:700;color:var(--ink)}
.simbox{position:absolute;left:64px;top:210px;width:1152px;height:340px}
.narr{position:absolute;left:64px;right:64px;top:562px;display:grid;grid-template-columns:190px minmax(0,1fr);gap:26px;border-top:2px solid var(--line);padding-top:16px}
.narr .k{font:600 16px var(--f-body);color:var(--accent);padding-top:3px}
.narr .t{font-size:20px;line-height:1.45;transition:opacity .2s}
.narr .t.fade{opacity:0}
.src{position:absolute;left:64px;bottom:22px;font:15px var(--f-mono);color:var(--muted)}

/* graph engine */
.g{position:absolute}
.g svg{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}
.g path.e{fill:none;stroke:var(--edge);stroke-width:2.2;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .8s cubic-bezier(.3,.7,.2,1),stroke .3s}
.g path.e.on{stroke-dashoffset:0}
.g path.e.hot{stroke:var(--accent);stroke-width:3}
.g path.e.bad{stroke:var(--bad);stroke-width:3}
.gn{position:absolute;display:flex;flex-direction:column;justify-content:center;border:2px solid var(--line);border-radius:12px;background:var(--surface);padding:7px 12px;opacity:0;transform:translateY(10px) scale(.97);transition:opacity .5s,transform .6s cubic-bezier(.3,.7,.2,1),border-color .35s,background .35s}
.gn.on{opacity:1;transform:none}
.gn b{display:block;font:600 16px/1.25 var(--f-mono)}
.gn span{display:block;font:15px/1.3 var(--f-body);color:var(--muted);margin-top:3px}
.gn.hi{border-color:var(--accent);background:var(--accent-soft)} .gn.hi b{color:var(--accent)}
.gn.ok{border-color:var(--ok);background:var(--ok-soft)} .gn.ok b{color:var(--ok)}
.gn.bad{border-color:var(--bad);background:var(--bad-soft)} .gn.bad b{color:var(--bad)}
.gn.warn{border-color:var(--amber);background:var(--amber-soft)} .gn.warn b{color:var(--amber)}
.gn.on.dim{opacity:.32}
.gn.ic{flex-direction:row;justify-content:flex-start;gap:10px;align-items:center;padding:7px 10px}
.gn.ic img{width:40px;height:40px;flex:none}
.gn.ic b{font-size:15px} .gn.ic span{font-size:15px}
.grp{position:absolute;border:2px solid;font:600 12.5px var(--f-body);padding:0}
.grp .gl{position:absolute;left:0;top:0;display:flex;align-items:center;gap:6px;padding-right:8px}
.grp .gl img{width:26px;height:26px}
.grp.cloud{border-color:#232F3E} .grp.cloud .gl{color:#232F3E}
.grp.region{border-color:#00A4A6;border-style:dashed} .grp.region .gl{color:#00A4A6}
.grp.acct{border-color:#E7157B} .grp.acct .gl{color:#E7157B}
.grp.zone{border-color:#8a94a6;border-style:dashed} .grp.zone .gl{color:#4a5568} /* neutral group: cluster, network, data centre, any provider */
.gn.lane{border:none;background:none;padding:0} .gn.lane b{font:600 15px var(--f-body);color:var(--muted);letter-spacing:.06em;text-transform:uppercase}
.pk{position:absolute;left:0;top:0;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 4px rgba(29,91,214,.18);offset-rotate:0deg;offset-anchor:center;animation:fl 1.7s linear infinite}
.pk.b{background:var(--bad);box-shadow:0 0 0 4px rgba(198,40,40,.18)}
@keyframes fl{from{offset-distance:0%}to{offset-distance:100%}}
.elab{position:absolute;font:600 15px var(--f-mono);color:var(--accent);background:var(--stage);padding:1px 5px;border-radius:4px;transform:translate(-50%,-50%);opacity:0;transition:opacity .4s}
.elab.on{opacity:1}

/* tiles */
.tiles{position:absolute;left:64px;right:64px;display:grid;gap:18px}
.tile{background:var(--surface);border:2px solid var(--line);border-radius:14px;padding:16px 20px}
.tile .n{font:700 44px/1 var(--f-body);color:var(--accent);letter-spacing:-.02em}
.tile .n small{font-size:20px;font-weight:600;color:var(--muted);margin-left:6px}
.tile .l{font:600 17px var(--f-body);margin-top:8px}
.tile .d{font:16px/1.4 var(--f-body);color:var(--muted);margin-top:5px}
.tile.ok .n{color:var(--ok)} .tile.warn .n{color:var(--amber)} .tile.bad .n{color:var(--bad)}

/* bars */
.hbar{height:30px;border-radius:7px;background:var(--surface-2);position:relative;overflow:hidden}
.hbar i{position:absolute;top:0;bottom:0;border-radius:7px;width:0;transition:width 1s cubic-bezier(.3,.7,.2,1),left 1s cubic-bezier(.3,.7,.2,1)}
.lbl{font:600 16px var(--f-mono)}

/* code block for entry anatomy */
pre.entry{position:absolute;left:64px;top:154px;width:760px;height:392px;margin:0;padding:14px 16px;background:#0f1726;color:#c9d4e5;border-radius:12px;font:15px/1.5 var(--f-mono);overflow:hidden;white-space:pre-wrap}
pre.entry .ln{display:block;border-radius:4px;padding:0 6px;transition:background .35s,color .35s;opacity:.5}
pre.entry .ln.hl{background:rgba(29,91,214,.45);color:#fff;opacity:1}
pre.entry .ln.k0{opacity:1}
.side{position:absolute;left:850px;top:154px;width:366px;height:392px;display:flex;flex-direction:column;gap:10px}
.chip{border:2px solid var(--line);border-radius:10px;padding:8px 12px;background:var(--surface);font:16px/1.35 var(--f-body);color:var(--muted);transition:border-color .35s,background .35s,color .35s}
.chip b{display:block;color:var(--ink);font:600 16px var(--f-mono)}
.chip.hi{border-color:var(--accent);background:var(--accent-soft);color:var(--ink)}

/* query demo */
.qbox{position:absolute;left:0;top:0;width:1152px;font:600 20px var(--f-mono)}
.tok{display:inline-block;padding:6px 12px;border-radius:8px;background:var(--surface-2);margin-right:10px;transition:background .35s,color .35s}
.tok.ok{background:var(--ok-soft);color:var(--ok)} .tok.bad{background:var(--bad-soft);color:var(--bad)}
.doc{position:absolute;border:2px solid var(--line);border-radius:12px;background:var(--surface);padding:12px 16px;font:16px/1.5 var(--f-body);transition:border-color .35s,background .35s}
.doc mark{background:none;color:inherit;border-radius:4px;padding:0 2px;transition:background .35s}
.doc.lit mark.m{background:var(--ok-soft);color:var(--ok);font-weight:600}
.doc.lit mark.x{background:var(--amber-soft);color:var(--amber);font-weight:600}
.verdict{position:absolute;font:700 22px var(--f-body);opacity:0;transition:opacity .4s}
.verdict.on{opacity:1}

.ask{display:grid;grid-template-columns:52px 1fr;gap:14px;align-items:start;background:var(--surface);border:2px solid var(--line);border-radius:14px;padding:16px 18px}
.ask .no{font:700 30px/1 var(--f-body);color:var(--accent)}
.ask b{font:600 19px var(--f-body);display:block}
.ask span{font:17px/1.45 var(--f-body);color:var(--muted);display:block;margin-top:5px}
.map .cl{position:absolute;border-radius:50%;background:rgba(29,91,214,.06);border:1.5px dashed #b9c6dc}
.map .cl span{position:absolute;left:50%;top:-22px;transform:translateX(-50%);white-space:nowrap;font:600 15px var(--f-body);color:var(--muted)}
.map svg{position:absolute;left:0;top:0;pointer-events:none}
.map .ml{stroke:var(--accent);stroke-width:2.5;stroke-dasharray:6 5;opacity:0;transition:opacity .5s}
.map .ml.on{opacity:1} .map .ml.ok{stroke:var(--ok)} .map .ml.bad{stroke:var(--bad)}
.pt{position:absolute;left:0;top:0;opacity:0;transition:transform .8s cubic-bezier(.3,.7,.2,1),opacity .5s}
.pt.on{opacity:1}
.pt i{position:absolute;left:-8px;top:-8px;width:16px;height:16px;border-radius:50%;background:#8a98b0;transition:background .4s,box-shadow .4s}
.pt b{position:absolute;left:20px;top:-11px;white-space:nowrap;font:500 15px var(--f-body);color:var(--muted)}
.pt b.r{left:auto;right:20px}
.pt.q i{background:var(--amber);box-shadow:0 0 0 6px rgba(192,90,0,.18)} .pt.q b{color:var(--amber);font-weight:700}
.pt.ok i{background:var(--ok);box-shadow:0 0 0 6px rgba(17,128,74,.18)} .pt.ok b{color:var(--ok);font-weight:600}
.pt.bad i{background:var(--bad)} .pt.bad b{color:var(--bad);font-weight:600}
.pt.hi i{background:var(--accent);box-shadow:0 0 0 6px rgba(29,91,214,.18)} .pt.hi b{color:var(--accent);font-weight:600}
.lh{position:absolute;top:0;font:600 16px var(--f-body);color:var(--muted)}
.li{position:absolute;left:0;top:0;width:340px;height:42px;border-radius:10px;display:flex;justify-content:space-between;align-items:center;padding:0 14px;background:var(--accent-soft);color:var(--ink);font:600 16px var(--f-mono);opacity:0;transition:transform .8s cubic-bezier(.3,.7,.2,1),opacity .5s,background .4s}
.li.on{opacity:1} .li i{font:500 15px var(--f-body);font-style:normal;color:var(--muted)}
.li.ok{background:var(--ok-soft);color:var(--ok)} .li.gone{opacity:0}
.li.on.gh{opacity:0} .li.on.ghost{opacity:.45;background:none;box-shadow:inset 0 0 0 1.5px var(--line);color:var(--muted)}

/* links and commands never break across lines: inline ones keep together, block ones (.fit) shrink to fit */
a,.notes code{white-space:nowrap}
.fit{display:block;white-space:nowrap;overflow:hidden}

/* title slide: a one-sentence subtitle, short feature chips, one call-to-action card; no paragraph lists */
.sub{font:22px/1.45 var(--f-body);color:var(--muted);margin-top:20px;max-width:560px;text-wrap:pretty}
.sub b{font-weight:700;color:var(--ink)}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px;max-width:580px}
.chips span{display:inline-flex;align-items:center;gap:8px;padding:7px 14px;border-radius:999px;border:1.5px solid var(--line);background:var(--surface);font:600 16px var(--f-body)}
.chips span::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--accent)}
.cta{position:absolute;left:64px;width:580px;border-radius:14px;background:var(--accent-soft);padding:14px 18px}
.cta .lab{font:600 15px var(--f-body);color:var(--accent)}
.cta code{display:block;margin-top:6px;background:none;padding:0;font:600 16px/1.5 var(--f-mono);color:var(--ink)}
.cta a{display:inline-block;margin-top:8px;font:600 16px var(--f-mono);color:var(--accent);text-decoration:none}
.cta a:hover,.cta a:focus-visible{text-decoration:underline}

/* terminal: a command and its output, step by step; real output only */
.term{position:absolute;left:64px;top:210px;width:1152px;height:340px;background:#0f1726;border-radius:12px;padding:14px 20px;font:15px/1.55 var(--f-mono);color:#d5deeb;overflow:hidden}
.term div{white-space:pre;overflow:hidden;text-overflow:ellipsis;min-height:1.55em}
.term .cm{color:#9cc1ff;font-weight:600}
.term .gr{color:#9aabc2}
.term .ok{color:#86e3ae}
.term .bad{color:#ffaaaa}
.term .hit{background:rgba(17,128,74,.6);color:#fff;border-radius:4px}
.term .nw{animation:tin .25s both}
.term .cm.nw{animation:type .7s steps(32) both}
@keyframes tin{from{opacity:0;transform:translateY(4px)}}
@keyframes type{from{max-width:0}to{max-width:100%}}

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
  .map .ml{opacity:1!important}
  .term div{animation:none!important} /* lines fade in on the next frame, which print does not wait for */
}
</style>
</head>
<body class="shownotes">
<div class="viewport" id="vp"><div class="stage" id="stage">
<!-- 1 -->
<section class="slide" data-steps="1" data-id="title">
  <div class="eyebrow" style="margin-top:28px">Example deck · hybrid search</div>
  <h1 style="margin-top:22px;max-width:600px">How hybrid search finds a page</h1>
  <p class="sub">A short demo of <b>the engines in this skill</b> on one example: how hybrid search finds a page.</p>
  <div class="chips"><span>Graph</span><span>Map of meaning</span><span>Lists</span><span>Terminal</span><span>Bars</span></div>
  <div class="g" id="g-title" style="left:690px;top:170px;width:530px;height:400px"></div>
  <p style="position:absolute;left:64px;bottom:44px;font:15px var(--f-mono);color:var(--muted)">→ / click / swipe: next step · ← back · N: notes · F: full screen</p>
  <aside><p><b>How to read.</b> Each slide builds in steps: right arrow, click or swipe.</p><p>The strip under the diagram <b>explains the step</b>.</p><p>This panel holds <b>detail and sources</b>.</p><p>Every number in this example deck is <b>made up for the demo</b>.</p></aside>
</section>

<!-- 2 -->
<section class="slide" data-steps="3" data-id="built">
  <div class="eyebrow">Graph engine · 1 of 5</div>
  <h2>A document is indexed twice: once by its words, once by its meaning</h2>
  <div class="uc"><b>Scenario.</b> Someone saves a new page. A minute later both indexes know about it.</div>
  <div class="simbox g" id="g-built"></div>
  <div class="narr"><div class="k" id="built-k"></div><div class="t" id="built-t"></div></div>
  <aside><ul><li><b>Graph nodes</b> are <code>[x, y, w, h, title, subtitle, cls, iconKey]</code>.</li><li><b>Edges</b> are <code>'a>b'</code>; add <code>~h</code> or <code>~v</code> to force the route.</li><li>This example has no icon keys. For <b>official icons</b> (any cloud, Kubernetes, vendor logos), build an <code>ICONS</code> map and add the key as the 8th field.</li></ul></aside>
</section>

<!-- 3 -->
<section class="slide" data-steps="3" data-id="meaning">
  <div class="eyebrow">MeaningMap engine · 2 of 5</div>
  <h2>Pages about the same topic sit close together, even when the words differ</h2>
  <div class="uc"><b>What an embedding is.</b> A model turns text into a list of numbers, a point on a "map of meaning".</div>
  <div class="simbox map" id="map-meaning"></div>
  <div class="narr"><div class="k" id="meaning-k"></div><div class="t" id="meaning-t"></div></div>
  <aside><p>The map is two-dimensional for the picture; <b>real embeddings have hundreds or thousands of dimensions</b>.</p><p>Each step passes <b>a full state</b>: which points are on, their classes, positions and lines.</p></aside>
</section>

<!-- 4 -->
<section class="slide" data-steps="3" data-id="fuse">
  <div class="eyebrow">Lists engine · 3 of 5</div>
  <h2>Two ranked lists merge: full keyword matches stay first, a vote orders the rest</h2>
  <div class="uc"><b>Scenario.</b> The query "network policy blocks egress" goes to both searches at once.</div>
  <div class="simbox" id="fuse-box"></div>
  <div class="narr"><div class="k" id="fuse-k"></div><div class="t" id="fuse-t"></div></div>
  <aside><p>The vote is <b>reciprocal rank fusion</b>: each page scores 1/(60 + rank) from each list, and the scores add up.</p><p>Each step passes <code>{id: [column, row, cls]}</code> for <b>every visible item</b>; items left in a source column are drawn as <b>ghosts</b>.</p></aside>
</section>

<!-- 5 -->
<section class="slide" data-steps="3" data-id="term">
  <div class="eyebrow">Terminal engine · 4 of 5</div>
  <h2>The same query from the command line: one flag moves the outage report up</h2>
  <div class="uc"><b>Scenario.</b> An engineer checks the search from a terminal before trusting it in a chat tool.</div>
  <div class="term" id="term-term"></div>
  <div class="narr"><div class="k" id="term-k"></div><div class="t" id="term-t"></div></div>
  <aside><p>Step k shows <b>the lines of every step up to k</b>, like a real terminal; <code>clear: true</code> starts a fresh screen.</p><p>Commands (<code>cm</code>) <b>type in</b>, then their output follows. Line classes:</p><ul><li><code>gr</code> grey, <code>ok</code> green, <code>bad</code> red;</li><li><code>hit</code>: a highlight that switches on from the first step with <code>hl: true</code>.</li></ul><p>In a real deck, paste output from a real run. <b>The commands and output on this slide are made up for the demo.</b></p></aside>
</section>

<!-- 6 -->
<section class="slide" data-steps="2" data-id="result">
  <div class="eyebrow">Bars · 5 of 5</div>
  <h2>Before and after on the same set of queries</h2>
  <div id="res-rows" style="position:absolute;left:64px;right:64px;top:172px"></div>
  <div class="tiles" style="top:410px;grid-template-columns:repeat(3,1fr);gap:14px" data-step="1">
    <div class="tile ok" style="padding:10px 16px"><div class="n" style="font-size:30px">0 of 100</div><div class="d">queries that got worse (illustrative)</div></div>
    <div class="tile warn" style="padding:10px 16px"><div class="n" style="font-size:30px">0.2 → 0.9 s</div><div class="d">time per search (illustrative)</div></div>
    <div class="tile" style="padding:10px 16px"><div class="n" style="font-size:30px">source + date</div><div class="d">belong in the notes for every real number</div></div>
  </div>
  <aside><p>In a real deck, <b>every figure comes from a measurement you ran</b>.</p><p>The notes name <b>the source and the date</b>.</p><p>An estimate is labelled <b>"estimate"</b> on the slide.</p></aside>
</section>

</div></div>
<div class="notes" id="notes"></div>
<div class="bar"><span id="where"></span><span class="sp"></span><button id="tn">Notes (N)</button><button id="prev">←</button><button id="next">→</button></div>
<div class="prog" id="prog"></div>

<script>
(() => {
const $ = s => document.querySelector(s);
const stage = $('#stage'), vp = $('#vp');
const fit = () => stage.style.setProperty('--sc', Math.min(vp.clientWidth / 1280, vp.clientHeight / 720) * .97);
addEventListener('resize', fit); fit();

/* ---------- graph engine: nodes are boxes, edges are drawn paths, flows carry packets ---------- */
function Graph(el, nodes, edges, labels = {}) {
  const NS = 'http://www.w3.org/2000/svg';
  const W = el.clientWidth || parseInt(el.style.width), H = el.clientHeight || parseInt(el.style.height);
  const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('width', W); svg.setAttribute('height', H); el.appendChild(svg);
  const defs = document.createElementNS(NS, 'defs');
  defs.innerHTML = ['edge', 'accent', 'bad'].map(c => `<marker id="ah-${el.id}-${c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="var(--${c === 'edge' ? 'edge' : c})"/></marker>`).join('');
  svg.appendChild(defs);
  const N = {}, E = {}, P = {}, L = {};
  for (const [id, [x, y, w, h, t, sub, cls]] of Object.entries(nodes)) {
    const d = document.createElement('div'); d.className = 'gn ' + (cls || '');
    Object.assign(d.style, { left: x + 'px', top: y + 'px', width: w + 'px', height: h + 'px' });
    const icon = nodes[id][7];
    d.innerHTML = icon ? `<img src="${ICONS[icon]}" alt="" data-k="${icon}"><div><b>${t}</b>` + (sub ? `<span>${sub}</span>` : '') + '</div>' : `<b>${t}</b>` + (sub ? `<span>${sub}</span>` : '');
    if (icon) d.classList.add('ic'); el.appendChild(d); N[id] = { d, x, y, w, h, base: (cls || '') + (icon ? ' ic' : '') };
  }
  const geo = (a, b, force) => {
    const A = N[a], B = N[b], ax = A.x + A.w / 2, ay = A.y + A.h / 2, bx = B.x + B.w / 2, by = B.y + B.h / 2, dx = bx - ax, dy = by - ay;
    const apart = A.x + A.w < B.x || B.x + B.w < A.x;
    if (force ? force === 'h' : apart) {
      const sx = dx > 0 ? A.x + A.w : A.x, ex = dx > 0 ? B.x - 2 : B.x + B.w + 2, m = (sx + ex) / 2;
      return { d: `M${sx},${ay} C${m},${ay} ${m},${by} ${ex},${by}`, mx: m, my: (ay + by) / 2 };
    }
    const sy = dy > 0 ? A.y + A.h : A.y, ey = dy > 0 ? B.y - 2 : B.y + B.h + 2, m = (sy + ey) / 2;
    return { d: `M${ax},${sy} C${ax},${m} ${bx},${m} ${bx},${ey}`, mx: (ax + bx) / 2, my: m };
  };
  edges.forEach(e => {
    const [ab, force] = e.split('~'), [a, b] = ab.split('>'), g = geo(a, b, force), p = document.createElementNS(NS, 'path');
    p.setAttribute('d', g.d); p.setAttribute('pathLength', '1'); p.setAttribute('class', 'e'); svg.appendChild(p); E[e] = { p, g };
    if (labels[e]) { const l = document.createElement('div'); l.className = 'elab'; l.textContent = labels[e]; l.style.left = g.mx + 'px'; l.style.top = g.my + 'px'; el.appendChild(l); L[e] = l; }
  });
  const list = v => v === '*' ? '*' : (v || '').split(/\s+/).filter(Boolean);
  const has = (v, id) => v === '*' || v.includes(id);
  return st => {
    const on = list(st.on), hi = list(st.hi), ok = list(st.ok), bad = list(st.bad), warn = list(st.warn), dim = list(st.dim);
    const eon = list(st.e), fl = list(st.f), fb = list(st.fb);
    for (const [id, n] of Object.entries(N)) {
      let c = 'gn ' + n.base;
      if (has(on, id)) c += ' on';
      if (has(hi, id)) c += ' hi'; if (has(ok, id)) c += ' ok'; if (has(bad, id)) c += ' bad'; if (has(warn, id)) c += ' warn'; if (has(dim, id)) c += ' dim';
      n.d.className = c;
    }
    for (const [id, e] of Object.entries(E)) {
      const isOn = has(eon, id) || has(fl, id) || has(fb, id), isFlow = has(fl, id), isBad = has(fb, id);
      e.p.setAttribute('class', 'e' + (isOn ? ' on' : '') + (isFlow ? ' hot' : '') + (isBad ? ' bad' : ''));
      e.p.setAttribute('marker-end', isOn ? `url(#ah-${el.id}-${isBad ? 'bad' : isFlow ? 'accent' : 'edge'})` : '');
      if (L[id]) L[id].classList.toggle('on', isOn);
      const want = isFlow || isBad;
      if (want && !P[id]) {
        P[id] = [0, 1].map(i => { const k = document.createElement('div'); k.className = 'pk' + (isBad ? ' b' : ''); k.style.offsetPath = `path('${e.g.d}')`; k.style.animationDelay = (-i * .85) + 's'; el.appendChild(k); return k; });
      } else if (!want && P[id]) { P[id].forEach(k => k.remove()); delete P[id]; }
      else if (want && P[id]) P[id].forEach(k => k.classList.toggle('b', isBad));
    }
  };
}
function narrate(p, k, txt) {
  const t = $(`#${p}-t`); $(`#${p}-k`).textContent = k;
  if (t.dataset.v === txt) return; t.dataset.v = txt; t.classList.add('fade');
  setTimeout(() => { t.innerHTML = t.dataset.v; t.classList.remove('fade'); }, 160);
}
function graphSlide(p, nodes, edges, steps, labels) {
  let show = null;
  return k => { if (!show) show = Graph($(`#g-${p}`), nodes, edges, labels); const s = steps[k]; show(s); narrate(p, s.k || `Step ${k + 1} of ${steps.length}`, s.m); };
}

/* ---------- explained deck: renderers ---------- */

/* a 2D "map of meaning": clusters (soft ellipses), points, lines; every step is a full state */
function MeaningMap(el, clusters, points) {
  const NS = 'http://www.w3.org/2000/svg';
  for (const [x, y, w, h, label] of clusters) {
    const c = document.createElement('div'); c.className = 'cl';
    Object.assign(c.style, { left: x - w / 2 + 'px', top: y - h / 2 + 'px', width: w + 'px', height: h + 'px' });
    c.innerHTML = `<span>${label}</span>`; el.appendChild(c);
  }
  const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('width', 1152); svg.setAttribute('height', 340); el.appendChild(svg);
  const P = {};
  for (const [id, [x, y, label, side]] of Object.entries(points)) {
    const d = document.createElement('div'); d.className = 'pt';
    d.innerHTML = `<i></i><b class="${side || ''}">${label}</b>`;
    d.style.transform = `translate(${x}px,${y}px)`; el.appendChild(d); P[id] = { d, x, y };
  }
  const lines = [];
  return st => {
    const on = st.on === '*' ? Object.keys(P) : (st.on || '').split(/\s+/).filter(Boolean);
    for (const [id, p] of Object.entries(P)) {
      const at = (st.at || {})[id];
      if (at) { p.x = at[0]; p.y = at[1]; }
      p.d.style.transform = `translate(${p.x}px,${p.y}px)`;
      p.d.className = 'pt' + (on.includes(id) ? ' on' : '') + ((st.cls || {})[id] ? ' ' + st.cls[id] : '');
    }
    lines.splice(0).forEach(l => l.remove());
    for (const [a, b, cls] of st.lines || []) {
      const l = document.createElementNS(NS, 'line');
      l.setAttribute('x1', P[a].x); l.setAttribute('y1', P[a].y); l.setAttribute('x2', P[b].x); l.setAttribute('y2', P[b].y);
      l.setAttribute('class', 'ml ' + (cls || '')); svg.appendChild(l); lines.push(l);
      requestAnimationFrame(() => l.classList.add('on'));
    }
  };
}
function mapSlide(p, clusters, points, steps) {
  let show = null;
  return k => { if (!show) show = MeaningMap($(`#map-${p}`), clusters, points); show(steps[k]); narrate(p, steps[k].k, steps[k].m); };
}

/* lists that move between columns */
function Lists(el, cols, items) {
  cols.forEach(([x, title]) => { const h = document.createElement('div'); h.className = 'lh'; h.style.left = x + 'px'; h.textContent = title; el.appendChild(h); });
  const I = {};
  for (const [id, [label, tag]] of Object.entries(items)) {
    const d = document.createElement('div'); d.className = 'li'; d.innerHTML = `<span>${label}</span><i>${tag || ''}</i>`;
    el.appendChild(d); I[id] = d;
  }
  return st => {
    for (const [id, d] of Object.entries(I)) {
      const s = st[id];
      if (!s) { d.classList.remove('on'); continue; }
      const [col, row, cls] = s;
      d.style.transform = `translate(${cols[col][0]}px,${44 + row * 52}px)`;
      d.className = 'li on ' + (cls || '');
    }
  };
}

const R = {};
const $$ = s => document.querySelector(s);
const ICONS = {}; // optional: paste the output of icons.py here

R.title = (() => {
  let show = null;
  const nodes = {
    q: [0, 165, 130, 60, 'query'],
    kw: [190, 60, 160, 66, 'by words', 'keyword index'],
    sem: [190, 270, 160, 66, 'by meaning', 'vector index', 'hi'],
    mix: [400, 165, 130, 60, 'merge', '', 'ok']
  };
  return () => { if (!show) show = Graph($$('#g-title'), nodes, ['q>kw', 'q>sem', 'kw>mix', 'sem>mix']); show({ on: '*', f: '*' }); };
})();

R.built = graphSlide('built', {
  doc: [0, 120, 190, 70, 'New page', 'saved by an author'],
  job: [235, 120, 190, 70, 'Sync job', 'changed files only'],
  kw: [500, 20, 215, 80, 'Keyword index', 'words → postings'],
  emb: [500, 230, 215, 80, 'Embedding model', 'text → numbers'],
  vec: [760, 230, 190, 80, 'Vector index', '"map of meaning"'],
  cli: [985, 120, 167, 80, 'Search client', 'people, agents']
}, ['doc>job', 'job>kw', 'job>emb', 'emb>vec~h', 'cli>kw', 'cli>vec~v'], [
  { k: 'Index', on: 'doc job kw emb vec', f: 'doc>job job>kw job>emb emb>vec~h', m: 'A sync job picks up <b>only the changed page</b> and sends it to both indexes: words to the keyword index, meaning through the embedding model to the vector index.' },
  { k: 'Search', on: '*', e: 'doc>job job>kw job>emb emb>vec~h', f: 'cli>kw cli>vec~v', m: 'A search asks <b>both indexes at the same time</b>.' },
  { k: 'Done', on: '*', ok: 'kw vec', e: '*', m: 'Both indexes are current. <b>Green marks the parts that answer the query</b>.' }
]);

R.meaning = mapSlide('meaning', [
  [250, 160, 330, 210, 'networking'],
  [640, 95, 250, 150, 'secrets'],
  [960, 210, 290, 170, 'compute nodes'],
  [600, 270, 280, 120, 'alerts']
], {
  inc: [255, 150, 'egress outage report', 'r'], dec: [180, 105, 'isolation decision'], np: [300, 215, 'policy defaults', 'r'],
  v1: [610, 80, 'secret rotation'], v2: [680, 120, 'injector webhook'],
  n1: [930, 180, 'node limits'], n2: [1000, 240, 'disk pressure'],
  a1: [560, 260, 'no data'], a2: [650, 290, 'heartbeat'],
  q: [576, 20, 'query: "NetworkPolicy blocks egress"', 'q']
}, [
  { k: 'The map', on: 'inc dec np v1 v2 n1 n2 a1 a2', m: 'Every page is a point. <b>Pages on the same topic sit close together</b>, even when they use different words.' },
  { k: 'Query', on: '*', cls: { q: 'q' }, at: { q: [345, 150] }, m: 'The query becomes a point too, and lands <b>next to the networking pages</b>.' },
  { k: 'Nearest', on: '*', cls: { q: 'q', inc: 'ok', dec: 'ok', np: 'ok' }, at: { q: [345, 150] }, lines: [['q', 'inc', 'ok'], ['q', 'dec', 'ok'], ['q', 'np', 'ok']], m: 'The search returns the nearest points, including <b>the outage report</b> that spells it "network policy".' }
]);

R.fuse = (() => {
  let show = null;
  const cols = [[0, 'by words'], [400, 'by meaning'], [800, 'merged']];
  const items = {
    w1: ['egress policy guide', 'all words'], w2: ['egress outage report', 'some words'], w3: ['proxy settings', 'some words'], w4: ['firewall FAQ', 'some words'],
    m1: ['isolation decision', 'meaning'], m2: ['policy defaults', 'meaning'], m3: ['egress outage report', 'meaning']
  };
  for (const id of ['w1', 'w2', 'w3', 'm1', 'm2', 'm3']) items['g' + id] = items[id]; // ghosts left behind in the source columns
  const G = { gw1: [0, 0], gw2: [0, 1], gw3: [0, 2], gm1: [1, 0], gm2: [1, 1], gm3: [1, 2] };
  const ghosts = shown => Object.fromEntries(Object.entries(G).map(([id, [c, r]]) => [id, [c, r, shown.includes(id) ? 'ghost' : 'gh']]));
  const steps = [
    { st: { ...ghosts([]), w1: [0, 0], w2: [0, 1], w3: [0, 2], w4: [0, 3], m1: [1, 0], m2: [1, 1], m3: [1, 2] }, k: 'Two lists', m: 'Each search returns <b>its own ranked list</b>.' },
    { st: { ...ghosts(['gw1']), w1: [2, 0, 'ok'], w2: [0, 1], w3: [0, 2], w4: [0, 3], m1: [1, 0], m2: [1, 1], m3: [1, 2] }, k: 'All words first', m: 'A page that contains <b>every query word goes first</b>, so exact error strings still work as before.' },
    { st: { ...ghosts(Object.keys(G)), w4: [0, 3, 'ghost'], w1: [2, 0, 'ok'], w2: [2, 1, 'ok'], m3: [2, 1, 'gone'], m1: [2, 2], w3: [2, 3], m2: [2, 4] }, k: 'Vote', m: 'A vote orders the rest: the outage report is high in both lists, so it <b>moves up to second place</b>.' }
  ];
  return k => { if (!show) show = Lists($$('#fuse-box'), cols, items); show(steps[k].st); narrate('fuse', steps[k].k, steps[k].m); };
})();

R.result = (() => {
  const rows = [['Right page in top 5', 40, 90], ['Right page first', 35, 80], ['Exact-string queries in top 5', 98, 99]];
  let built = false;
  return k => {
    const box = $$('#res-rows');
    if (!built) {
      box.innerHTML = rows.map(([l], i) => `<div style="display:grid;grid-template-columns:360px 1fr 80px;gap:6px 16px;align-items:center;margin-bottom:18px">
        <div class="lbl">${l}</div><div><div class="hbar" style="height:20px;margin-bottom:4px"><i id="rb${i}" style="background:var(--edge);left:0"></i></div>
        <div class="hbar" style="height:20px"><i id="ra${i}" style="background:var(--ok);left:0"></i></div></div>
        <div class="lbl" style="font-size:16px"><span style="color:var(--muted)">${rows[i][1]}%</span><br><span style="color:var(--ok)">${rows[i][2]}%</span></div></div>`).join('')
        + '<div style="font:15px var(--f-mono);color:var(--muted)">grey: keywords only · green: hybrid · illustrative data</div>';
      built = true;
    }
    rows.forEach(([, b, a], i) => requestAnimationFrame(() => { $$('#rb' + i).style.width = b + '%'; $$('#ra' + i).style.width = a + '%'; }));
  };
})();

/* terminal: steps [{k, m, lines: [[cls, text]], hl, clear}]; step k shows the lines of steps up to k, the newest type in */
function termSlide(p, steps) {
  const esc = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  return k => {
    const hl = steps.some((st, i) => i <= k && st.hl);
    let from = 0; steps.forEach((st, i) => { if (i <= k && st.clear) from = i; });
    let html = '';
    for (let i = from; i <= k; i++) {
      const now = i === k; let d = 0;
      if (i > from && (steps[i].lines || []).length) html += '<div></div>';
      for (const [cls0, text] of steps[i].lines || []) {
        const cls = (cls0 === 'hit' && !hl ? '' : cls0) + (now ? ' nw' : '');
        html += `<div class="${cls}"${now ? ` style="animation-delay:${d.toFixed(2)}s"` : ''}>${esc(text)}</div>`;
        d += cls0 === 'cm' ? 0.8 : 0.12;
      }
    }
    const box = $(`#${p}-term`); box.innerHTML = html; box.scrollTop = box.scrollHeight; // fills from the top, old lines scroll off
    narrate(p, steps[k].k, steps[k].m);
  };
}
R.term = termSlide('term', [
  { k: 'Sync', lines: [['cm', '$ search-index sync ./pages'], ['', 'scanned 412 pages, 3 changed'], ['ok', 'keyword index: 3 updated'], ['ok', 'vector index: 3 updated']],
    m: 'Before searching, the sync job <b>updates both indexes</b> from the changed pages only.' },
  { k: 'By words', lines: [['cm', '$ search "network policy blocks egress"'], ['', '1  egress-policy-guide.md    all words'], ['', '2  proxy-settings.md         some words'], ['', '3  egress-outage-report.md   some words']],
    m: 'By words alone the outage report is <b>third</b>, behind a page that only shares words with the query.' },
  { k: 'Hybrid', hl: true, lines: [['cm', '$ search "network policy blocks egress" --hybrid'], ['', '1  egress-policy-guide.md    all words'], ['hit', '2  egress-outage-report.md   words + meaning'], ['', '3  isolation-decision.md     meaning']],
    m: 'With <code>--hybrid</code> it moves up to <b>second</b>: it is close to the query by meaning too.' }
]);

/* .fit: shrink the font in half-pixel steps until the line fits its box (links and commands never wrap) */
function fitText(root) {
  root.querySelectorAll('.fit').forEach(el => {
    el.style.fontSize = ''; let f = parseFloat(getComputedStyle(el).fontSize);
    while (el.scrollWidth > el.clientWidth && f > 11) { f -= 0.5; el.style.fontSize = f + 'px'; }
  });
}
document.fonts.ready.then(() => fitText(stage));

/* ---------- navigation ---------- */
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
  try { history.replaceState(null, '', `#s${s + 1}` + (k ? `-${k + 1}` : '')); } catch (e) {}
}
const next = () => { if (k < +slides[s].dataset.steps - 1) k++; else if (s < slides.length - 1) { s++; k = 0; } render(); };
const prev = () => { if (k > 0) k--; else if (s > 0) { s--; k = +slides[s].dataset.steps - 1; } render(); };
const go = (i, j = 0) => { s = Math.max(0, Math.min(slides.length - 1, i)); k = Math.max(0, Math.min(j, +slides[s].dataset.steps - 1)); render(); };
const notes = () => { document.body.classList.toggle('shownotes'); fit(); };
const fs = () => { try { (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen())?.catch?.(() => {}); } catch (e) {} };
$('#next').onclick = next; $('#prev').onclick = prev; $('#tn').onclick = notes;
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
