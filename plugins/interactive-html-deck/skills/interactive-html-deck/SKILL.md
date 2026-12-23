---
name: interactive-html-deck
description: Use when asked for an interactive presentation, a deck, slides, a talk, a briefing for management, a customer or a vendor, a video backdrop, or an "explain it in simple words" piece built as one HTML file, especially one that has to show a process moving (requests through services on any cloud or on-prem, jobs between workers, data through a pipeline, a customer through a business process, search results merging) or has to be read alone without a presenter.
---

# Interactive HTML deck

## Overview
A deck here is a fixed 16:9 stage (1280x720, scaled to the window) with step builds and diagrams that move. It is not a scrolling page with cards, buttons and forms: audiences read that as a web page, not a presentation. The result is one self-contained HTML file with no build step.

Files next to this one:
- `template.html`: the stage, the controls and the Sim engine for "objects in boxes" (pods on nodes, jobs on workers).
- `example.html`: a 6-slide deck with the other engines (Graph, MeaningMap, Lists, Terminal, bars) and notes open by default. Copy its `<style>` and the engine part of its `<script>`; replace the slides and the `R` renderers.
- `icons.py`: builds `const ICONS = {...}` from any icon files on disk (official cloud architecture icons, Kubernetes/CNCF icons, vendor logos, general icon sets), for Graph nodes and group boxes.
- `check_deck.sh`: screenshots the last step of every slide with headless Chrome (every step with `all`), prints each step counter and prints the deck to `deck.pdf`.

## Before building
Ask, or restate and confirm, these things:
- who the audience is (developers, team lead, management, a customer, a vendor, video viewers);
- the one goal of the deck, and what the audience should do after it;
- whether it is presented live, recorded, or **read alone**;
- the length of the meeting, and how much of it is kept for decisions;
- the language;
- how much internal detail it may show (hostnames, account ids, ticket keys), and whether it will be shared by link.

Developer audience: 7-9 slides told from the developer's daily actions, no operations jargon, no inventories (those go in a separate document). Ask of every card and sentence: "does a developer need this to act?" Operations-side mechanics (service quotas, pattern-matching tricks, how a rule is wired) go to the notes.

A deck grows with follow-up requests, so check that each addition still belongs in it.

**Read alone:** open the notes panel by default (`<body class="shownotes">`). The narration strip carries each step's message in full sentences, and the notes hold sources, dates and caveats. The first slide's notes say how to read the deck.

## Slide recipe
Each slide has these parts, in this order:
1. **eyebrow**: the section and its position, e.g. "Problem · 2 of 3 · onboarding".
2. **h2**: one message, at most 2 lines at 30px. A longer one runs into the scenario line.
3. **Scenario box (`.uc`)**: one line under the title, always visible. It says what is happening.
4. **Stage**: an animated diagram or one picture. Never a bullet list.
5. **Narration strip (`.narr`)**: the step label on the left, 1-2 sentences on the right. It changes with every step.
6. **`<aside>`**: notes, shown with N. Detail lives here, not on the slide.
7. **Source footer (`data-src` on the section)**: a small line at the bottom with where the numbers come from and the date, and the slide number on the right, so people can say "go back to 7".

`data-steps="N"` on the section. Each slide id has a renderer `R[id](k)` that draws state k from scratch, so both ← and → work. Never draw state incrementally.

Layout that fits:

| part | position |
|---|---|
| h2 | 30px, slide padding 44px |
| `.uc` | top 154px |
| stage | top 210px, 1152 x 340 |
| `.narr` | top 562px |
| `.foot` | bottom 18px, built from `data-src` |

**Title slide of a demo or a talk** (for a meeting, see the next section): the title, one sentence under it, then up to six short chips (two or three words each) for what the deck covers, and at most one call-to-action card (an install command, a link, a date). Never a paragraph that lists things: if the sentence has a comma-separated list, the list goes into chips. Everything on the left stays inside its column; the right half holds one small diagram or the main logo.

## The first two slides
Someone who joins cold must know after two slides what the meeting is about and how to read the rest.
1. **Slide 1** has the name of the meeting and the period, the question the meeting answers, the short answer, and the contents with minutes per part. The minutes add up to the meeting length. If the answer is a count, draw it: ten squares, six red and four green, read faster than a sentence.
2. **Slide 2** is a map of how the thing is supposed to work, then the same map with the places where it broke. Each break gets its own slide later.
3. **Terms:** the scenario line defines a word the first time the deck depends on it ("Event: a problem that reached users, partners or internal services").
4. **Numbers come after the map**, as a table with the previous period, this period and what the change means. A wall of number tiles at the start tells a newcomer nothing.

## Story order
- **Problem decks:**
  1. The problem, on a live example from real data.
  2. Why it happens, including "why the system doesn't handle it itself".
  3. A terms slide on that same example.
  4. The solution, a one-slide checklist, and how it gets verified.
- **"Explain in simple words" decks:**
  1. How it was, with one real example.
  2. How often that hurt, as a number.
  3. The idea, as a picture.
  4. What was built.
  5. The problem found on the way.
  6. The result before and after.
  7. "Thanks to what" as 3-4 cards.
- **Review decks** (a monthly or quarterly review of incidents, cost, quality):
  1. The question, the short answer and the agenda.
  2. The map with the break points.
  3. What happened: every event in plain words, grouped by the finding (who noticed it first, which part failed), not only by date.
  4. The numbers against the previous period.
  5. One slide per break point, as a diagram.
  6. What was done, and what is overdue.
  7. The decisions, each with a due date and an owner, or with the question who takes it.
- **Design decks** (a proposed system or process that has to be agreed):
  1. How it works today and what hurts, on one real change followed from start to finish.
  2. The target, as the same diagram with the moved parts marked.
  3. One request through the new flow, with the checks that stop a bad one.
  4. Who may do what: propose, approve, apply.
  5. What the first version leaves out, and in which order it can be added.
  6. The plan, with what has to be in place before each step.
  7. Action items. Mark on the slide what is only designed and what already works.
- **Agreement decks** (a list, a rule or a rollout the room must sign off):
  1. Where the thing sits and what it does, as a diagram.
  2. How it decides, on real requests: one that passes, ones that fail and why.
  3. The exceptions found so far, as a timeline with the outcome of each.
  4. The fresh data and exactly how it was collected (source, time window, threshold, volume).
  5. The state of the list by owner, with every status the source has (confirmed, unconfirmed, new, needs a decision). Re-read the source just before building; a missing status category is the first thing the audience notices.
  6. Last slide: **Action items**, written as neutral actions ("Agree the validation deadline", "Name the owners of ..."), never "Question for <name>", even when one person decides. An open question for the room is an item too; keep your own proposals for it in the notes so the room answers first. Include the standing rule the teams must follow after the meeting (e.g. "a new endpoint with a large payload needs a ticket to the platform team before release").

## Engines
| Engine | Use for | State per step |
|---|---|---|
| Sim (`template.html`) | objects moving between boxes | `[[box, label, cls, ['item:st<from']]]` |
| Graph (`example.html`) | architecture, flows, timelines | `{on, hi, ok, bad, warn, dim, e, f, fb}`; nodes `[x,y,w,h,title,sub,cls,iconKey]` |
| MeaningMap (`example.html`) | "points close by meaning" (embeddings, clusters) | `{on, cls, at: {id:[x,y]}, lines: [[a,b,cls]]}` |
| Lists (`example.html`) | rankings merging, items moving between columns | `{id: [col, row, cls]}` |
| bars | before/after numbers | grow `width` on entry, reset on leave |
| Terminal (`example.html`) | a command and its output: a CLI, a script, an agent's tool calls | `[{k, m, lines: [[cls, text]], hl, clear}]`; step k shows every line up to k |

Sim rules:
- Positions are states. A step says where every object is, and CSS transitions on `transform` move them (0.6-0.7 s, `cubic-bezier(.3,.7,.2,1)`).
- A new object flies in from its source with `name<from`.
- Use states, not decoration: starting, terminating, pending, blocked, each with its own colour and a short label.

Graph rules:
- `e` draws an edge, `f` puts moving packets on it, `fb` makes them red.
- An edge `'a>b~v'` or `'a>b~h'` forces the route. Without it the route is horizontal only when the boxes do not overlap in x. Force it when a curve would cross a box.
- A point label that collides with a neighbour in MeaningMap: give it label side `'r'`, or move the point.

Terminal rules:
- Output comes from a real run of the real command, trimmed to what the step needs. Never type output from memory: the audience runs the same command later.
- One command per step. The command types in, then its output follows. Mark the line the step is about with `hit` and `hl: true`, rather than adding a second highlight colour.
- Hide hostnames, account ids and tokens before pasting. Keep paths and flags as they are.
- `clear: true` starts a fresh screen when the story moves to a new topic. Lines past the box scroll off the top.

## Icons and logos
Diagrams use the official icons of whatever they show, not hand-drawn shapes, and the **first** version already has them: every service, resource, client and vendor box gets its icon, and the title slide carries the main logos. Audiences notice their absence. Ask which platforms the deck covers if it is not obvious.

**Where to get them** (download each set yourself into its own empty folder, under its own terms; do not commit the icon package itself to a repository you publish, only finished diagrams where the provider's terms allow it - AWS allows its icons in architecture diagrams and presentations):

| Subject | Official source |
|---|---|
| AWS | Architecture Icons package, aws.amazon.com/architecture/icons |
| Microsoft Azure | Azure architecture icons, learn.microsoft.com/azure/architecture/icons |
| Google Cloud | Google Cloud icons, cloud.google.com/icons |
| Kubernetes objects (pod, node, service, ingress) | github.com/kubernetes/community, folder `icons` |
| CNCF projects (Prometheus, Argo, Istio, Helm...) | github.com/cncf/artwork |
| Any company or product logo | the SVG in the header of the vendor's own site, or its press/brand page |
| Generic things (user, laptop, server, database, queue, document) when no vendor applies | an open icon set such as Lucide or Tabler |

Steps:
1. Unzip or clone the set into a new empty folder. A set left in an old temp folder may have been emptied by cleanup, so check the file count before relying on it.
2. Build the map, mixing sets as needed: `python3 -I icons.py <root> lambda='aws/Architecture-Service-Icons_*/Arch_Compute/48/Arch_AWS-Lambda_48.svg' pod=k8s/icons/svg/resources/labeled/pod.svg user=lucide/icons/user.svg`. It refuses SVGs with scripts or event handlers.
3. Replace `const ICONS = {}` with the output. A Graph node takes the key as its 8th field.
4. **Group boxes** (cloud, region, account, subscription, project, cluster, network, data centre) are `.grp` divs with the group icon. Use the provider's own group colours when its guide defines them; otherwise a neutral `.grp.zone` (grey dashed). AWS: Cloud `#232F3E` solid, Region `#00A4A6` dashed, Account `#E7157B` solid.
   Useful AWS resource icons: `Res_General-Icons/Res_48_Light/Res_Mobile-client`, `Res_Client`, `Res_Internet`, `Res_User`; `Res_Networking-Content-Delivery/Res_Elastic-Load-Balancing_Application-Load-Balancer_48`; `Res_Security-Identity/Res_AWS-WAF_Managed-Rule_48` and `Res_AWS-WAF_Rule_48` for WAF rule boxes.
5. **Logos:** check a vendor SVG for `<script` and `onload` before using it (the script does this too). Render it once on the light stage first: a "light" or "white" logo variant is meant for dark backgrounds and disappears on white. A wordmark is wide, so size it separately (the engine puts `data-k="<key>"` on the img, e.g. `.gn.ic img[data-k="vendor"]{width:92px;height:auto}`) and leave the node title empty.
6. One style per diagram: do not mix a provider's flat icons with another set's outline icons in the same box row; when sets clash, use the generic set for the odd ones out.

## Numbers
- **Source:** every figure comes from a live read, an export, or a run made for this deck, and the notes name the source and date. An estimate is labelled "estimate" on the slide.
- **Prices:** come from the provider's price list or pricing API for the exact region and usage type, never from memory. Remembered prices are often off by an order of magnitude.
- **State changes** (a pilot goes live, a change ships, a number is re-measured):
  1. Search the deck for stale words and old figures: `not built`, `planned`, `pilot`, `proposal`, `will`, the old numbers.
  2. Update them in one pass.

## Text
- **Plain-language pass:** before the **first** publish, not later on request, reread the narration for AI-sounding patterns. If a humanizer-style skill is installed, run it on the deck text. The usual hits:
  - "not X but Y" contrasts;
  - one-line closers that repeat the slide title;
  - bold on whole sentences, or on several phrases in one step;
  - "That is the real win" style endings.
- **Bold:** the main thought should be visible at a glance. Bold one key phrase in every narration step and every card text, plus titles, tiles and card headings. One phrase per step, not whole sentences; style it as `.narr .t b{font-weight:700;color:var(--ink)}` and `.ask span b{display:inline;font:inherit;font-weight:700}` so it does not pick up block or accent styles.
- **Terms:** in a non-English deck, keep technical terms in English and explain each once. Use short "-" dashes, not long ones.
- **Enumerations as lists:** never run three or more items together in one line ("replicas 2, budget 1, delay 15 s, timeout 45 s"). Write them as a list: numbered when order or steps matter, bullets otherwise. This holds on slides, in cards and in the notes. A narration sentence may still name two items in prose. In a card use `<ul>` (a mono `ul.kv` for `key: value` settings) and add `.ask li b{display:inline;font:inherit;font-weight:700}`.
- **Ids never stand alone:** a ticket, alert or incident number comes after a few plain words that say what it is, with the status, owner or due date when that matters: "alert on lost log lines, TICKET-123, no owner". The audience should understand the slide without opening the tracker. The same holds in the notes.
- **One thought per line:** in the narration strip and in cards, each sentence starts on its own line. Two thoughts in one run of text read as one long sentence from the back of the room.
- **Values stay whole:** a number, a date or a series such as 3, 3, 5 must not wrap in the middle. Put a series into a small grid, with dates in one row and values under them.
- **Claims:** check every "longest", "most" and "first" against the whole table it comes from, and every count on a slide against the report.
- **Access and settings:** a statement about the current state ("only the platform team can merge", "the page is private") is checked in the live system before it goes on a slide. If it is only the plan, the slide says so.
- **Real names:** any setting, field, command or input the audience must use is copied from its current source (the code on the main branch, the form, the API spec), not from memory or an older deck. A name that is almost right sends people to search for something that does not exist.

## Look
- **Theme:** one light, high-contrast theme that survives a projector.
  - stage `#fbfcfe` on `#d9dee6`;
  - ink `#0f1726`, accent blue `#1d5bd6`;
  - amber `#c05a00` for warnings, red `#c62828` for errors, green `#11804a` for OK.
- **Notes panel:** full width, with a font that grows with the screen (`clamp(16px,1.15vw,21px)`). Every main thought starts on its own line: one `<p>` or list item per thought, never one long paragraph. Each paragraph has one bold key phrase, like the slides.
- **Links and commands never wrap:** an inline link stays on one line (`a{white-space:nowrap}`); a command, URL or path on its own line gets `class="fit"`, and `fitText()` shrinks its font until it fits. If it would go below 13px, give it a wider box (a full-width card) instead.
- **Reduced motion:** with the system setting `prefers-reduced-motion`, steps change without travel and flow packets are hidden. The state of every step must still read without the movement.
- **Fill the stage:** the last step of a slide, which is also its screenshot and PDF page, must not leave half the stage empty.
  - Size boxes so the widest step fills the 1152px stage.
  - When items move out of a column, leave them there as ghosts (dimmed, outlined), so the source stays readable.
  - Keep related blocks (bars and their tiles) within about 40px of each other.
- **No dark theme:** dark slides wash out on projectors and in screen shares.
- **Type scale** (px on the 1280x720 stage; a 1080p full screen shows 1.5x):
  - h1 54-56, line-height 1.08; h2 30, line-height 1.18, at most 2 lines;
  - narration and body 20-22, line-height 1.45; scenario line 18;
  - card text 16-17, line-height 1.4-1.45;
  - floor: **nothing on the stage under 15px** (diagram subtitles, edge labels, legends, list tags). If a label does not fit at 15px, shorten it or widen the box; do not shrink the font.
- **Fonts:** one sans for text (Onest) and one mono for names (JetBrains Mono), loaded with `display=swap` and only the weights used (400, 500, 600, 700; mono 400, 600). Preconnect both `fonts.googleapis.com` and `fonts.gstatic.com` (`crossorigin`). Keep a system fallback in the stack so the deck works offline.
- **Text rendering:** `text-wrap:balance` on headings, `text-wrap:pretty` on body text, `font-variant-numeric:tabular-nums` on counters, tiles and bar values so numbers do not jump between steps, `font-synthesis:none`.

## Controls
- → / Space / PageDown / Enter / click: next step. ← / PageUp: back. Home and End.
- N: notes, F: fullscreen. If the audience types in another keyboard layout, bind those keys too (the files bind Cyrillic `т` and `а`).
- Hash `#s5` or `#s5-3` opens slide 5 at step 3.
- Touch: swipe left for the next step, right for back; a tap is a click.
- Bottom bar: counter "5/21 · step 3/6" and a progress bar.

For a recorded deck: keyboard only, `cursor:none`, no click targets, and the bottom-right corner left empty for a face cam.

## Ship
0. **Before the first publish, check:** one bold key phrase per step; icons and logos on every service and vendor box; every slide passes "does this audience need it?"; the last slide is action items; the plain-language pass is done.
1. **Build from parts** once the deck has more than a few slides: `css-base.css` (from the example), `custom.css`, `body.html`, `engine.js`, `icons.js`, `render.js`, `nav.js`, and a small script that concatenates them into `deck.html`. Cut the engine and navigation out of the example by searching for their markers, not by line numbers, and syntax-check the built script (`node -e "new Function(js)"`) before taking screenshots. Give custom classes a prefix of your own: the example CSS already uses short names such as `g`, `k`, `t`, `big` and `map`, and a reused one breaks the layout without an error (`.big` greys out everything inside, `.g` stacks text lines on top of each other).
2. **Back up first.** Before big edits, copy the file as `deck.vNN-before-<what>.html`.
3. **Check every slide.** Run `bash check_deck.sh deck.html <out dir>` and read every PNG. Look for:
   - the h2 over the `.uc` line;
   - text past the narration strip;
   - labels on top of each other;
   - edges through boxes;
   - truncated `.uc` lines.

   Before the first publish run it with `all` as the third argument: it captures every step, several at once, and lists text that leaves its box or is under 15px. A hit can be a card that has not appeared yet, so look at the picture.

   Headless capture can show the step before the one asked for. The printed counter from the DOM dump is the truth.
4. **PDF for people who cannot open HTML:** Ctrl+P in the browser, or the `deck.pdf` from `check_deck.sh` (it opens the deck with `?print`). Each slide is one 1280x720 page at its last step; notes are not printed. Anything an engine draws on the next animation frame needs a print rule, like `.map .ml{opacity:1}` in the files.
5. **Publish** the single HTML file wherever the audience reads it. Read who can open the page before every update, also when you created it private: its owner may have shared it since. For a page that is already shared, every update is visible at once: say so before editing, name the internal details it shows (networks, roles, people), and list what changed.
6. **Links.** After inserting a slide, say that the `#sN` links have shifted.

## Common mistakes
| Mistake | Fix |
|---|---|
| Scrolling page with cards | Fixed 1280x720 stage + builds |
| Bullet lists as the content | An animated diagram + a narration strip |
| Scenario revealed step by step | Scenario line always visible under the title |
| Renderer mutates the previous state | Rebuild the whole state for step k |
| Two-line h2 at 34px or two-line `.uc` overlaps the stage | h2 30px, `.uc` one line, layout table above |
| 12-13px labels nobody at the back can read | 15px floor; shorten the label instead |
| Notes hidden in a deck read alone | `body.shownotes` by default |
| Price or count from memory | Price list or live read, date in the notes |
| "not built yet" left after the thing shipped | Search for stale words on every state change |
| Hand-drawn service boxes | Official icons through `icons.py` |
| AI-sounding narration | Plain-language pass before the first publish |
| Main thoughts not bold | One bold key phrase per narration step and card |
| No icons or vendor logos in the first version | Icons on every service and vendor box from the start |
| Operations internals on a developer slide | Move them to the notes |
| "Question for <name>" on the last slide | Neutral action items |
| A status category of the source list left out | Re-read the source, show every status |
| Three or more items in one line | A numbered or bulleted list |
| A field or setting name from memory | Copy it from the current source |
| Half the stage empty on the last step | Wider boxes, ghosts in the source columns |
| A command or link split over two lines | `class="fit"`, or a full-width card |
| Notes as one long paragraph | One thought per line, one bold phrase each |
| Counter "wrong" in a screenshot | Read the DOM dump line from `check_deck.sh` |
| A ticket number with no explanation | Plain words first, then the id and its status |
| First slides full of numbers and unknown names | Question, short answer, agenda; then a map of the system |
| Only the last step of a slide was checked | Check every step; overlaps often sit in the middle ones |
| Demo in a separate page | Interactive demo slides inside the same deck |
| "Only we can approve" taken from the design | Check the live setting, or write that it is planned |
| A deck created private assumed to be still private | Read its sharing state before every update |
