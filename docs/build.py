"""Build docs/index.html, the clickable showcase deck, from the skill's own example.html and template.html.

usage: python3 -I docs/build.py <unzipped AWS Architecture Icons package dir>
The AWS icons are inlined into docs/index.html only (a diagram, which AWS allows:
"We allow customers and partners to use these toolkits and assets to create architecture diagrams").
The icon package itself is not committed. Get it from https://aws.amazon.com/architecture/icons/
Slides about the skill itself live in docs/slides/. The terminal slide replays docs/term-output.json:
after a change of slides or steps, run docs/term_output.py with the same argument, then this script again.
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SK = ROOT / "plugins/interactive-html-deck/skills/interactive-html-deck"
PKG = Path(sys.argv[1]) if len(sys.argv) > 1 else sys.exit(__doc__)
VERSION = json.loads((SK.parent.parent / ".claude-plugin/plugin.json").read_text())["version"]
ex = (SK / "example.html").read_text()
tp = (SK / "template.html").read_text()


def rep(s, a, b):
    assert s.count(a) == 1, a[:80]
    return s.replace(a, b)


# ---------- AWS icons through the skill's own icons.py ----------
spec = {
    "user": "Resource-Icons_*/Res_General-Icons/Res_48_Light/Res_User_48_Light.svg",
    "cf": "Architecture-Service-Icons_*/Arch_Networking-Content-Delivery/48/Arch_Amazon-CloudFront_48.svg",
    "apigw": "Architecture-Service-Icons_*/Arch_Networking-Content-Delivery/48/Arch_Amazon-API-Gateway_48.svg",
    "lambda": "Architecture-Service-Icons_*/Arch_Compute/48/Arch_AWS-Lambda_48.svg",
    "bedrock": "Architecture-Service-Icons_*/Arch_Artificial-Intelligence/48/Arch_Amazon-Bedrock_48.svg",
    "os": "Architecture-Service-Icons_*/Arch_Analytics/48/Arch_Amazon-OpenSearch-Service_48.svg",
    "s3": "Architecture-Service-Icons_*/Arch_Storage/48/Arch_Amazon-Simple-Storage-Service_48.svg",
    "eb": "Architecture-Service-Icons_*/Arch_Application-Integration/48/Arch_Amazon-EventBridge_48.svg",
    "g_cloud": "Architecture-Group-Icons_*/AWS-Cloud_32.svg",
    "g_region": "Architecture-Group-Icons_*/Region_32.svg",
}
icons_js = subprocess.run(
    ["python3", "-I", str(SK / "icons.py"), str(PKG)] + [f"{k}={v}" for k, v in spec.items()],
    capture_output=True, text=True, check=True).stdout.strip()
ICONS = json.loads(icons_js[len("const ICONS = "):-1])

# ---------- Sim engine from the template ----------
sim_css = tp[tp.index("/* sim: boxes with slots"):tp.index("/* type:")]
sim_js = tp[tp.index("function Sim("):tp.index("const R = {};")]
sim_js = sim_js[:sim_js.index("function narrate(")] + sim_js[sim_js.index("function simSlide("):]
sim_js = sim_js.replace("`Крок ${k + 1} з ${steps.length}`", "`Step ${k + 1} of ${steps.length}`")

s = ex
s = rep(s, "<title>Hybrid search example</title>",
        '<title>Interactive HTML deck - what the skill builds</title>\n'
        '<meta name="description" content="A live demo of the interactive-html-deck Claude Code skill: a 16:9 HTML stage with step builds and animated diagrams.">')
s = rep(s, "</style>", sim_css + """
.ask span b,.ask li b{display:inline;font:inherit;font-weight:700;color:var(--ink)}
.narr .t b{font-weight:700;color:var(--ink)}
""" + (ROOT / "docs/slides/demo.css").read_text() + """</style>""")

# ---------- title ----------
s = rep(s, '<div class="eyebrow" style="margin-top:28px">Example deck · hybrid search</div>',
        '<div class="eyebrow" style="margin-top:28px">Claude Code skill · interactive-html-deck ' + VERSION + '</div>')
s = rep(s, '<h1 style="margin-top:22px;max-width:600px">How does hybrid search find a page?</h1>',
        '<h1 style="margin-top:22px;max-width:600px">Can a slide show how a process moves?</h1>')
s = rep(s, '<p class="sub">It searches <b>by words and by meaning</b>, then merges the two lists. Each slide shows one engine of this skill.</p>',
        '<p class="sub">Yes: Claude builds a deck where <b>the diagram changes on every step</b>, as one HTML file.</p>')
s = rep(s, '<div class="chips"><span>Graph</span><span>Map of meaning</span><span>Lists</span><span>Terminal</span><span>Bars</span></div>',
        '<div class="dm-agenda"><div><i>3 min</i><b>How a deck gets made</b><span>map, rules, story order</span></div><div><i>5 min</i><b>What can move</b><span>six kinds of animated slide</span></div><div><i>2 min</i><b>Use it</b><span>controls, next steps</span></div></div>')
hint = s[s.index('<p style="position:absolute;left:64px;bottom:44px;'):]
hint = hint[:hint.index('</p>') + 4]
s = rep(s, hint, '''<div class="cta" style="top:474px">
    <div class="lab">Install in Claude Code</div>
    <code class="fit">/plugin install interactive-html-deck --marketplace devops01ua/caps</code>
    <a class="fit" href="https://github.com/devops01ua/caps/tree/main/plugins/interactive-html-deck">github.com/devops01ua/caps →</a>
  </div>
  ''' + hint)

for old, new in [("MeaningMap engine · 2 of 5", "MeaningMap engine · 7 of 10"),
                 ("Lists engine · 3 of 5", "Lists engine · 8 of 10"), ("Bars · 5 of 5", "Bars · 9 of 10")]:
    s = rep(s, old, new)


def section(s, sid):
    """the <section> with data-id=sid, from its comment line to the blank line after it"""
    a = s.rindex("<!--", 0, s.index(f'data-id="{sid}"'))
    return s[a:s.index("</section>", a) + len("</section>\n\n")]


# slides about the skill itself replace the example's graph and terminal slides
DOCS = ROOT / "docs"
s = rep(s, section(s, "term"), "")
s = rep(s, section(s, "built"), (DOCS / "slides/flow_term.html").read_text().replace("<!-- term -->", (DOCS / "slides/rules_kinds.html").read_text() + "<!-- term -->"))
# real output of icons.py and check_deck.sh on this deck: docs/term-output.json, refreshed by docs/term_output.py
TERM = json.loads((DOCS / "term-output.json").read_text())

# ---------- new slides: AWS graph, Sim ----------
aws_slide = f'''<!-- aws -->
<section class="slide" data-steps="4" data-id="aws" data-src="Source: illustrative architecture, AWS Architecture Icons 07/31/2026">
  <div class="eyebrow">Graph engine with AWS icons · 5 of 10</div>
  <h2>A search on AWS: official icons, group boxes, and a service that fails</h2>
  <div class="uc"><b>Scenario.</b> A user searches the docs site; a minute earlier an author uploaded a new page.</div>
  <div class="simbox g" id="g-aws">
    <div class="grp cloud" style="left:168px;top:0;width:984px;height:338px"><div class="gl"><img src="{ICONS['g_cloud']}" alt="">AWS Cloud</div></div>
    <div class="grp region" style="left:404px;top:36px;width:736px;height:290px"><div class="gl"><img src="{ICONS['g_region']}" alt="">Region</div></div>
  </div>
  <div class="narr"><div class="k" id="aws-k"></div><div class="t" id="aws-t"></div></div>
  <aside><p>Icons are the official <b>AWS Architecture Icons</b> (package of 07/31/2026), inlined as data URIs with <code>icons.py</code>. AWS allows them in architecture diagrams.</p><ul><li>A node takes the icon key as its 8th field: <code>[x, y, w, h, 'Lambda', 'search-api', '', 'lambda']</code>.</li><li>Group boxes are <code>.grp cloud</code> and <code>.grp region</code> divs in the provider's colours.</li><li>The same works with Azure, Google Cloud, Kubernetes icons or vendor logos.</li></ul><p>The architecture is an example, not a recommendation.</p></aside>
</section>

'''
sim_slide = '''<!-- sim -->
<section class="slide" data-steps="4" data-id="sim" data-src="Source: illustrative example">
  <div class="eyebrow">Sim engine · 6 of 10</div>
  <h2>Objects move between boxes: a server is replaced while the service keeps running</h2>
  <div class="uc"><b>Scenario.</b> The search API runs as 2 copies; one of the servers under it has to be replaced tonight.</div>
  <div class="simbox" id="s-sim"></div>
  <div class="narr"><div class="k" id="s-k"></div><div class="t" id="s-t"></div></div>
  <aside><ul><li>Every step passes the full list of boxes and their items: <code>[[box, label, cls, ['item:state&lt;from']]]</code>.</li><li><code>api-3:s&lt;api-2</code> flies in from where <code>api-2</code> was.</li><li>The counter under the boxes counts ready copies per service.</li></ul><p>Boxes can be servers, Kubernetes nodes, queues, warehouses or teams.</p></aside>
</section>

<!-- 3 -->'''
s = rep(s, "<!-- 3 -->", aws_slide + sim_slide)

close = '''
<!-- close -->
<section class="slide" data-steps="3" data-id="close" data-src="Source: github.com/devops01ua/caps">
  <div class="eyebrow">Last slide · action items</div>
  <h2>A deck ends with what the room does next</h2>
  <div style="position:absolute;left:64px;right:64px;top:150px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px">
    <div class="ask" data-step="0"><div class="no">1</div><div><b>Install the plugin</b><span>One command in Claude Code, <b>shown below</b>.</span></div></div>
    <div class="ask" data-step="1"><div class="no">2</div><div><b>Ask for a deck</b><span>Say who it is for and <b>the one thing they should do after it</b>.<br>Claude asks the rest.</span></div></div>
    <div class="ask" data-step="2"><div class="no">3</div><div><b>Check before sharing</b><span>Run <code>check_deck.sh</code> with <code>all</code> and <b>look at every step</b>.<br>Read who can open the page.</span></div></div>
  </div>
  <div class="cta" data-step="0" style="top:410px;width:1152px"><div class="lab">Install in Claude Code</div><code class="fit">/plugin install interactive-html-deck --marketplace devops01ua/caps</code></div>
  <div class="narr"><div class="k" id="close-k"></div><div class="t" id="close-t"></div></div>
  <aside></aside>
</section>

</div></div>'''
s = rep(s, "\n</div></div>", "\n" + (DOCS / "slides/ctl.html").read_text() + close)

s = rep(s, "const ICONS = {}; // optional: paste the output of icons.py here",
        icons_js + " // AWS Architecture Icons 07/31/2026, built with icons.py")

renderers = sim_js + '''
R.aws = graphSlide('aws', {
  user: [0, 140, 140, 62, 'User', 'browser', '', 'user'],
  cf: [192, 140, 190, 62, 'CloudFront', 'edge cache', '', 'cf'],
  apigw: [430, 140, 200, 62, 'API Gateway', 'GET /search', '', 'apigw'],
  fn: [668, 140, 180, 62, 'Lambda', 'search-api', '', 'lambda'],
  bedrock: [900, 62, 226, 62, 'Bedrock', 'query embedding', '', 'bedrock'],
  os: [900, 172, 226, 62, 'OpenSearch', 'words + vectors', '', 'os'],
  s3: [430, 254, 200, 62, 'S3', 'new page', '', 's3'],
  eb: [668, 254, 180, 62, 'EventBridge', 'object created', '', 'eb']
}, ['user>cf', 'cf>apigw', 'apigw>fn', 'fn>bedrock', 'fn>os', 's3>eb', 'eb>os'], [
  { k: 'Request', on: 'user cf apigw fn', f: 'user>cf cf>apigw apigw>fn', m: 'The search goes through <b>CloudFront and API Gateway</b> to one Lambda function.' },
  { k: 'Both searches', on: 'user cf apigw fn bedrock os', e: 'user>cf cf>apigw apigw>fn', f: 'fn>bedrock fn>os', hi: 'bedrock os', m: 'Lambda gets the query embedding from Bedrock.<br>Then it <b>asks OpenSearch by words and by vector</b> at once.' },
  { k: 'New page', on: '*', e: 'user>cf cf>apigw apigw>fn fn>bedrock fn>os', f: 's3>eb eb>os', ok: 'os', m: 'The page uploaded to S3 fires an EventBridge event.<br>So <b>the index catches up within a minute</b>.' },
  { k: 'Failure', on: '*', e: 'user>cf cf>apigw apigw>fn s3>eb eb>os', fb: 'fn>bedrock', f: 'fn>os', bad: 'bedrock', warn: 'fn', m: 'Bedrock throttles, so the function <b>falls back to words only</b>.<br>The user still gets an answer.' }
]);
R.sim = simSlide('s', 360, 36, 4, { api: 2 }, [
  { k: 'Start', m: 'Two servers, the search API in <b>2 copies</b>, one on each.', n: [['A', 'server-A', '', ['api-1:r', 'db-1:r']], ['B', 'server-B', '', ['api-2:r']]] },
  { k: 'New server', m: 'A replacement <b>comes up first</b>, empty, before anything is stopped.', n: [['A', 'server-A', '', ['api-1:r', 'db-1:r']], ['B', 'server-B', '', ['api-2:r']], ['C', 'server-C', 'new', []]] },
  { k: 'Move', m: 'server-B stops taking work.<br>Its copy is <b>stopping while a new copy starts</b> on server-C.', n: [['A', 'server-A', '', ['api-1:r', 'db-1:r']], ['B', 'server-B', 'cordon', ['api-2:t']], ['C', 'server-C', 'new', ['api-3:s<api-2']]] },
  { k: 'Done', m: 'server-B is gone and the API had <b>at least one ready copy the whole time</b>.', n: [['A', 'server-A', '', ['api-1:r', 'db-1:r']], ['C', 'server-C', '', ['api-3:r']]] }
]);
''' + (DOCS / "slides/render.js").read_text().replace('__ICONS__', json.dumps(TERM['icons'])).replace('__DECK__', json.dumps(TERM['deck'])).replace('__ALL__', json.dumps(TERM['all'])) + '''R.close = k => narrate('close', ['Install', 'Ask', 'Check'][k], [
  'One command in Claude Code, <b>no hooks, servers or network calls</b>.',
  'The intake questions keep the deck <b>to one goal</b>.',
  'Two checks before the link goes out: <b>every step, and who can open it</b>.'][k]);

/* ---------- navigation ---------- */'''
s = rep(s, "/* ---------- navigation ---------- */", renderers)
s = s.replace("{ s: 'starting', t: 'Terminating', p: 'Pending' }", "{ s: 'starting', t: 'stopping', p: 'waiting' }")

for sid, html in re.findall(r'<aside data-for="([^"]+)">(.*?)</aside>', (DOCS / "slides/notes.html").read_text(), re.S):
    i = s.index(f'data-id="{sid}"'); a = s.index("<aside>", i); b = s.index("</aside>", a) + len("</aside>")
    s = s[:a] + f"<aside>{html}</aside>" + s[b:]

s = s.replace("__VERSION__", VERSION)
assert "__" not in re.sub(r'base64,[^\"]*', '', s).replace("__proto__", ""), "placeholder left"
out = ROOT / "docs/index.html"
out.write_text(s)
print("wrote", out, len(s), "bytes")
