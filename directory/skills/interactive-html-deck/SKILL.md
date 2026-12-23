---
name: interactive-html-deck
description: Use when asked for an interactive presentation, a deck, slides, a talk, a briefing for management, a customer or a vendor, a video backdrop, or an "explain it in simple words" piece built as one HTML file, especially one that has to show a process moving (requests through services on any cloud or on-prem, jobs between workers, data through a pipeline, a customer through a business process, search results merging) or has to be read alone without a presenter.
---

# Interactive HTML deck

## Overview
A deck here is a fixed 16:9 stage, 1280 by 720, scaled to the window, with step builds and diagrams that move. It is not a scrolling page with cards, buttons and forms: audiences read that as a web page, not a presentation. The result is one self-contained HTML file with no build step.

This lite version holds the rules only, so you write the page yourself from the structure below. The full plugin in the same GitHub repository adds a starting template, an example deck, an icon builder and a slide check.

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

**Read alone:** open the notes panel by default. The narration strip carries each step's message in full sentences, and the notes hold sources, dates and caveats. The first slide's notes say how to read the deck.

## Page structure
One HTML file with inline style and script, no libraries:
1. **Stage:** a 1280 by 720 box, centred and scaled to the window with a CSS transform, so every slide keeps its layout on any screen.
2. **Slides:** one section element per slide, each with an id and a data attribute for its number of steps. Only the current slide is visible.
3. **Renderers:** a map from slide id to a function that takes step k and draws the whole state for that step from scratch. Navigation calls it on every step change, so going back works as well as going forward. Never draw state incrementally.
4. **Navigation:** keys, clicks and swipes move a step counter; at the last step of a slide the next action opens the next slide at step 1.
5. **Address fragment:** the current slide and step are kept in the address fragment (slide 5, step 3 reads as s5-3), so a link opens that exact state.
6. **Bottom bar:** a counter such as "5/21 · step 3/6" and a progress bar.
7. **Notes:** an aside element per slide, shown in a full-width panel when the notes class is on the body.
8. **Print mode:** with a print query parameter or in the print dialog, every slide renders at its last step, one 1280 by 720 page each, notes hidden.

Draw the stage with plain DOM elements and one SVG layer for edges, and let CSS transitions do the movement. Write the engines once; each slide then only supplies data (which boxes are lit, where each item sits), so every slide behaves the same way.

## Slide recipe
Each slide has these parts, in this order:
1. **Eyebrow:** the section and its position, e.g. "Problem · 2 of 3 · onboarding".
2. **Title:** one message, at most 2 lines at 30px. A longer one runs into the scenario line.
3. **Scenario line:** one line under the title, always visible. It says what is happening.
4. **Stage:** an animated diagram or one picture. Never a bullet list.
5. **Narration strip:** the step label on the left, 1-2 sentences on the right. It changes with every step.
6. **Notes:** detail lives here, not on the slide.
7. **Source footer:** a small line at the bottom with where the numbers come from and the date, and the slide number on the right, so people can say "go back to 7".

Layout that fits:

| part | position |
|---|---|
| title | 30px, slide padding 44px |
| scenario line | top 154px |
| stage | top 210px, 1152 by 340 |
| narration strip | top 562px |
| source footer | bottom 18px |

**Title slide of a demo or a talk** (for a meeting, see the next section): the title, one sentence under it, then up to six short chips (two or three words each) for what the deck covers, and at most one call-to-action card (a link or a date). Never a paragraph that lists things: if the sentence has a comma-separated list, the list goes into chips. Everything on the left stays inside its column; the right half holds one small diagram or the main logo.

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
  6. Last slide: **Action items**, written as neutral actions ("Agree the validation deadline", "Name the owners of ..."), never "Question for" a named person, even when one person decides. An open question for the room is an item too; keep your own proposals for it in the notes so the room answers first. Include the standing rule the teams must follow after the meeting.

## Engines
Build each engine once per deck and drive it with a small state object per step.

| Engine | Use for | State per step |
|---|---|---|
| Sim | objects moving between boxes (pods on nodes, jobs on workers) | for each box: its label, its class and the items in it, each item with a state and, when new, the box it flies in from |
| Graph | architecture, flows, timelines | which nodes are shown, highlighted, OK, failed, warned or dimmed; which edges are drawn; which edges carry moving packets, and which of those are red |
| Meaning map | points close by meaning (embeddings, clusters) | which points are shown, their classes and positions, and the lines between them |
| Lists | rankings merging, items moving between columns | for each item: its column, row and class |
| Bars | before and after numbers | bar widths grow on entry and reset on leave |
| Terminal | a command and its output: a CLI, a script, an agent's tool calls | per step a command, its output lines with a class each, a highlight flag and a clear flag; step k shows every line up to k |

Sim rules:
- Positions are states. A step says where every object is, and CSS transitions on transform move them (0.6-0.7 s, a soft ease-out curve).
- A new object flies in from its source box.
- Use states, not decoration: starting, terminating, pending, blocked, each with its own colour and a short label.

Graph rules:
- Nodes are boxes with a position, a size, a title, a subtitle, a class and an icon key.
- An edge can force a vertical or horizontal route. Without it the route is horizontal only when the boxes do not overlap in x. Force it when a curve would cross a box.
- A point label that collides with a neighbour in the meaning map: put the label on the other side, or move the point.

Terminal rules:
- Output comes from a real run of the real command, trimmed to what the step needs. Never type output from memory: the audience runs the same command later.
- One command per step. The command types in, then its output follows. Mark the line the step is about with one highlight class, rather than adding a second highlight colour.
- Hide hostnames, account ids and tokens before pasting. Keep paths and flags as they are.
- A clear flag starts a fresh screen when the story moves to a new topic. Lines past the box scroll off the top.

## Icons and logos
Diagrams use the official icons of whatever they show, not hand-drawn shapes, and the **first** version already has them: every service, resource, client and vendor box gets its icon, and the title slide carries the main logos. Audiences notice their absence. Ask which platforms the deck covers if it is not obvious.

**Where they come from:** each cloud provider publishes an official architecture icon package (AWS, Microsoft Azure, Google Cloud); the Kubernetes community repository has icons for pods, nodes, services and ingress; the CNCF artwork repository has the project logos (Prometheus, Argo, Istio, Helm); a vendor's own site or brand page has its logo; for generic things (user, laptop, server, database, queue, document) use an open icon set such as Lucide or Tabler. Get each set under its own terms and keep it out of any repository you publish; only finished diagrams go out, where the provider's terms allow it.

Steps:
1. Put each set in its own new, empty folder, and check the file count before relying on it.
2. For each icon the deck needs, read the SVG, refuse it if it contains a script element, an event handler attribute or a reference to an outside address, and inline it in the page as a base64 SVG data URI.
3. Keep the icons in one map from key to data URI near the top of the script. A Graph node names its icon by key.
4. **Group boxes** (cloud, region, account, subscription, project, cluster, network, data centre) are bordered boxes with the group icon. Use the provider's own group colours when its guide defines them; otherwise a neutral grey dashed box.
5. **Logos:** render a vendor logo once on the light stage first: a "light" or "white" variant is meant for dark backgrounds and disappears on white. A wordmark is wide, so size it on its own and leave the node title empty.
6. One style per diagram: do not mix a provider's flat icons with another set's outline icons in the same row of boxes; when sets clash, use the generic set for the odd ones out.

## Numbers
- **Source:** every figure comes from a live read, an export, or a run made for this deck, and the notes name the source and date. An estimate is labelled "estimate" on the slide.
- **Prices:** come from the provider's price list for the exact region and usage type, never from memory. Remembered prices are often off by an order of magnitude.
- **State changes** (a pilot goes live, a change ships, a number is re-measured):
  1. Search the deck for stale words and old figures: "not built", "planned", "pilot", "proposal", "will", the old numbers.
  2. Update them in one pass.

## Text
- **Plain-language pass:** before the **first** publish, not later on request, reread the narration for AI-sounding patterns. If a humanizer-style skill is installed, run it on the deck text. The usual hits:
  - "not X but Y" contrasts;
  - one-line closers that repeat the slide title;
  - bold on whole sentences, or on several phrases in one step;
  - "That is the real win" style endings.
- **Bold:** the main thought should be visible at a glance. Bold one key phrase in every narration step and every card text, plus titles, tiles and card headings. One phrase per step, not whole sentences, and style the bold inline so it does not pick up block or accent styles.
- **Terms:** in a non-English deck, keep technical terms in English and explain each once. Use short dashes, not long ones.
- **Enumerations as lists:** never run three or more items together in one line. Write them as a list: numbered when order or steps matter, bullets otherwise. This holds on slides, in cards and in the notes. A narration sentence may still name two items in prose. Settings in a card go in a monospace key-value list.
- **Ids never stand alone:** a ticket, alert or incident number comes after a few plain words that say what it is, with the status, owner or due date when that matters: "alert on lost log lines, TICKET-123, no owner". The audience should understand the slide without opening the tracker. The same holds in the notes.
- **One thought per line:** in the narration strip and in cards, each sentence starts on its own line. Two thoughts in one run of text read as one long sentence from the back of the room.
- **Values stay whole:** a number, a date or a series such as 3, 3, 5 must not wrap in the middle. Put a series into a small grid, with dates in one row and values under them.
- **Claims:** check every "longest", "most" and "first" against the whole table it comes from, and every count on a slide against the report.
- **Access and settings:** a statement about the current state ("only the platform team can merge", "the page is private") is checked in the live system before it goes on a slide. If it is only the plan, the slide says so.
- **Real names:** any setting, field, command or input the audience must use is copied from its current source (the code on the main branch, the form, the API spec), not from memory or an older deck. A name that is almost right sends people to search for something that does not exist.

## Look
- **Theme:** one light, high-contrast theme that survives a projector:
  - a near-white stage on a light grey page;
  - near-black ink and one strong blue accent;
  - amber for warnings, red for errors, green for OK, all dark enough to read on white.
- **Notes panel:** full width, with a font that grows with the screen (16 to 21px). Every main thought starts on its own line: one paragraph or list item per thought, never one long paragraph. Each paragraph has one bold key phrase, like the slides.
- **Links and commands never wrap:** an inline link stays on one line; a command, address or path on its own line shrinks its font until it fits. If it would go below 13px, give it a wider box (a full-width card) instead.
- **Reduced motion:** when the system asks for reduced motion, steps change without travel and flow packets are hidden. The state of every step must still read without the movement.
- **Fill the stage:** the last step of a slide, which is also its PDF page, must not leave half the stage empty.
  - Size boxes so the widest step fills the 1152px stage.
  - When items move out of a column, leave them there as ghosts (dimmed, outlined), so the source stays readable.
  - Keep related blocks (bars and their tiles) within about 40px of each other.
- **No dark theme:** dark slides wash out on projectors and in screen shares.
- **Type scale** (px on the 1280 by 720 stage; a 1080p full screen shows 1.5 times that):
  - main title 54-56, line height 1.08; slide title 30, line height 1.18, at most 2 lines;
  - narration and body 20-22, line height 1.45; scenario line 18;
  - card text 16-17, line height 1.4-1.45;
  - floor: **nothing on the stage under 15px** (diagram subtitles, edge labels, legends, list tags). If a label does not fit at 15px, shorten it or widen the box; do not shrink the font.
- **Fonts:** one sans for text (Onest) and one mono for names (JetBrains Mono), loaded with swap display and only the weights used. Keep a system fallback in the stack so the deck works offline.
- **Text rendering:** balanced wrapping on headings, pretty wrapping on body text, tabular numbers on counters, tiles and bar values so numbers do not jump between steps, and no synthesized bold or italics.

## Controls
- Right arrow, Space, Page Down, Enter or a click: next step. Left arrow or Page Up: back. Home and End.
- N: notes, F: full screen. If the audience types in another keyboard layout, bind the keys in that position too.
- Touch: swipe left for the next step, right for back; a tap is a click.

For a recorded deck: keyboard only, a hidden cursor, no click targets, and the bottom-right corner left empty for a face cam.

## Ship
0. **Before the first publish, check:** one bold key phrase per step; icons and logos on every service and vendor box; every slide passes "does this audience need it?"; the last slide is action items; the plain-language pass is done.
1. **Build from parts** once the deck has more than a few slides: base styles, custom styles, slide markup, engines, icons, renderers and navigation as separate pieces joined into one HTML file. Syntax-check the joined script before looking at slides. Give custom classes a prefix of your own, so that they never clash with the short class names of the engines: a clash breaks the layout without an error.
2. **Back up first.** Before big edits, keep a copy of the file named after the version and the change.
3. **Check every slide.** Open every step of each slide in a browser, or capture it with a headless browser at a 1320 by 780 window after the transitions finish, and look at every capture. Read the step counter from the page itself: a headless capture can show the step before the one asked for. Look for:
   - the title over the scenario line;
   - text past the narration strip;
   - labels on top of each other;
   - edges through boxes;
   - truncated scenario lines.
4. **PDF for people who cannot open HTML:** print from the browser in print mode. Each slide is one page at its last step; notes are not printed. Anything an engine draws on the next animation frame needs a print rule that shows it at once.
5. **Publish** the single HTML file wherever the audience reads it. Read who can open the page before every update, also when you created it private: its owner may have shared it since. For a page that is already shared, every update is visible at once: say so before editing, name the internal details it shows (networks, roles, people), and list what changed.
6. **Links.** After inserting a slide, say that the slide links have shifted.

## Common mistakes
| Mistake | Fix |
|---|---|
| Scrolling page with cards | Fixed 1280 by 720 stage with builds |
| Bullet lists as the content | An animated diagram and a narration strip |
| Scenario revealed step by step | Scenario line always visible under the title |
| Renderer changes the previous state | Rebuild the whole state for step k |
| Two-line title at 34px or a two-line scenario overlaps the stage | Title 30px, scenario one line, layout table above |
| 12-13px labels nobody at the back can read | 15px floor; shorten the label instead |
| Notes hidden in a deck read alone | Notes open by default |
| Price or count from memory | Price list or live read, date in the notes |
| "not built yet" left after the thing shipped | Search for stale words on every state change |
| Hand-drawn service boxes | Official icons inlined as data URIs |
| AI-sounding narration | Plain-language pass before the first publish |
| Main thoughts not bold | One bold key phrase per narration step and card |
| No icons or vendor logos in the first version | Icons on every service and vendor box from the start |
| Operations internals on a developer slide | Move them to the notes |
| "Question for" a named person on the last slide | Neutral action items |
| A status category of the source list left out | Re-read the source, show every status |
| Three or more items in one line | A numbered or bulleted list |
| A field or setting name from memory | Copy it from the current source |
| Half the stage empty on the last step | Wider boxes, ghosts in the source columns |
| A command or link split over two lines | Shrink to fit, or a full-width card |
| Notes as one long paragraph | One thought per line, one bold phrase each |
| Counter "wrong" in a capture | Read the counter from the page |
| A ticket number with no explanation | Plain words first, then the id and its status |
| First slides full of numbers and unknown names | Question, short answer, agenda; then a map of the system |
| Only the last step of a slide was checked | Check every step; overlaps often sit in the middle ones |
| Demo in a separate page | Interactive demo slides inside the same deck |
| "Only we can approve" taken from the design | Check the live setting, or write that it is planned |
| A deck created private assumed to be still private | Read its sharing state before every update |
