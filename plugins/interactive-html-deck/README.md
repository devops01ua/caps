# Interactive HTML deck

A Claude Code plugin with one skill, `interactive-html-deck`. It teaches Claude to build a presentation as a single self-contained HTML file instead of a scrolling web page or a static slide file.

Each deck is a fixed 16:9 stage (1280x720, scaled to the window). Slides build in steps, and diagrams move between steps: packets travel along the edges of an architecture graph, pods move between nodes, points settle on a "map of meaning", ranked lists merge, and bars grow from before to after. Every slide has one message, a one-line scenario under the title, a narration strip that changes with each step, and speaker notes. A deck meant to be read alone opens with the notes visible.

Why this one: other HTML deck skills make styled slides with entrance effects. This one is for decks that explain how something works, so the diagram itself changes on every step, back and forward, and a script screenshots every slide before anyone sees it. The comparison and the reasons are below.

Live demo: https://devops01ua.github.io/caps/ - arrow keys or click to step, N for notes. It is built from `example.html` and `template.html` by `docs/build.py`; slide 3 shows the newest rules as before and after, slide 6 an architecture graph with official AWS Architecture Icons.

## How it differs from other deck skills

Most HTML deck skills (frontend-slides, html-slides and others) make styled slides: a page per slide that fits the window, entrance effects, a choice of style presets. This one is for decks that explain how a system works, so it puts its effort elsewhere:

| | This skill | Typical HTML deck skill |
|---|---|---|
| Builds inside a slide | Each step draws a full state; back and forward both work | Elements fade in once when the slide opens |
| Animation | The process moves: packets along edges, pods between nodes, rows between ranked lists | Entrance effects on text and cards |
| Diagrams | Five engines (graph, objects in boxes, map of meaning, lists, terminal) plus bars | None, or static Mermaid |
| Icons | Official cloud, Kubernetes and vendor icons through `icons.py` | Abstract shapes |
| Speaker notes | On N, and open by default for a deck read alone | Only in the PPTX export, if any |
| Check | `check_deck.sh` screenshots every slide in headless Chrome and prints the step counters | Manual |
| Look | One light theme with a 15px floor, built for projectors and screen shares | Several presets, often dark |
| Story | Recipes for problem, "explain in simple words", review and agreement decks | Layout rules only |

### Why that matters, point by point

#### Each step is a state of the diagram

In a typical HTML deck a slide is a page, and animation is how its elements arrive: a title slides in, cards fade up, and then the slide is static. That suits a pitch, where each slide makes one claim. It does not help when the point is how something works, because how something works is a change over time: a request goes through four services, a node is drained, a ranking is recomputed.

Here a step is a full state of the diagram. Step 3 says which boxes are lit, which edges carry a packet, which item sits in which column. The engine draws that state, and moving from step 2 to step 3 animates the difference. Going back draws step 2 again, so a presenter can repeat a step when someone asks, and a link like `#s4-3` opens slide 4 exactly at step 3.

#### Engines for things that move

Other deck skills give you layouts: title, two columns, a grid of cards, sometimes a Mermaid block that renders once. This skill ships drawing engines that know about movement:

- Graph: boxes and edges, with packets that travel along the edges and a failing service that turns red while the request falls back.
- Sim: objects in boxes, such as pods on nodes or jobs on workers; an object flies from its old box to its new one.
- MeaningMap: points on a map of meaning, for search, embeddings or clustering, with lines to the nearest neighbours.
- Lists: ranked lists whose rows move between columns, for merges, votes and before/after rankings.
- Terminal: a command and its real output, one step at a time.
- Bars: before and after on the same scale.

Each engine takes a list of states, so Claude writes data, not animation code, and the result looks the same across decks.

#### Official icons

An architecture slide with grey rectangles labelled "Lambda" and "S3" reads like a sketch. `icons.py` turns the official AWS, Azure, Google Cloud, Kubernetes or vendor icon files you download into a map the graph uses, so the slide looks like the architecture diagrams your audience already knows. The icons stay inside the HTML file, with no external requests.

#### A terminal that shows what really happened

Talks about tooling often paste a screenshot of a terminal, or retype commands from memory. The Terminal engine types the command, then prints the output lines that came from a real run, and highlights the line that matters. The skill's rules say to paste output from an actual run, to hide hostnames and tokens, and to start a fresh screen when the terminal fills up.

#### Readable without a presenter

Most decks are sent around after the meeting, and slides made for a speaker lose their meaning without one. Every slide here has a one-line scenario under the title and a narration strip that says what the current step shows. Speaker notes sit in a panel under the slide (N to toggle); a deck meant to be read alone opens with them visible. In other HTML deck skills notes are missing or exist only in a PPTX export.

#### Checked before anyone sees it

An HTML deck can look fine on the author's screen and break on the projector: a label overlaps a box, the last step of a slide pushes text off the stage. `check_deck.sh` opens every slide in headless Chrome, jumps to its last step, takes a screenshot and prints the step counter read from the page, so "step 4/4" proves the screenshot shows the final state. The same run writes a PDF. Claude looks at the screenshots and fixes what it finds before handing the deck over. Other skills leave this check to you.

#### Built for a projector and a screen share

One light theme, no text below 15px on the stage, high contrast, one bold key phrase per paragraph. Dark themes with thin text look good on a laptop and wash out on a meeting-room projector or a compressed video call. The stage is a fixed 1280x720 that scales to any window, so the layout you checked is the layout people see.

#### Intake questions and story recipes

Before writing slides the skill asks who the audience is, what they should do after the deck, whether it is presented live or read alone, and how much internal detail it may show. Then it follows recipes for four kinds of decks: a problem that needs a decision, an "explain it in simple words" piece, a monthly or quarterly review, and an agreement deck that ends with action items. The first two slides are for someone who joins cold: the question, the short answer and the agenda, then a map of the system. A ticket or alert number always follows a few words that say what it is. Every figure needs a source and a date in the notes, and an estimate is labelled as one.

#### One file that works anywhere

The deck is a single HTML file: no build step, no framework, no server. It works with arrow keys, clicks and swipes, prints one page per slide, respects the system's reduced-motion setting, and works offline once the two web fonts are removed.

### When another skill fits better

If you want a good-looking pitch deck with a theme to pick from, one of the others fits better. This skill has one look on purpose and spends its effort on diagrams that move.

## Install

```
/plugin install interactive-html-deck --marketplace devops01ua/caps
```

On older Claude Code: `/plugin marketplace add devops01ua/caps`, then `/plugin install interactive-html-deck@caps`.

A skill-only version without the two scripts, `interactive-html-deck-lite`, is in `directory/` of this repository; it is the one submitted to the Claude plugin directory.

## What is in it

| File | Purpose |
|---|---|
| `skills/interactive-html-deck/SKILL.md` | The method: intake questions, slide recipe, story order, engines, numbers, text, look, controls, shipping checks |
| `template.html` | Stage, controls and the Sim engine (objects in boxes) |
| `example.html` | A 6-slide English example with the Graph, MeaningMap, Lists, Terminal and bar engines; all numbers and output are illustrative |
| `icons.py` | Builds a `const ICONS = {...}` map from icon files you download yourself: AWS, Azure or Google Cloud architecture icons, Kubernetes/CNCF icons, vendor logos, or a generic set such as Lucide |
| `check_deck.sh` | Takes a headless Chrome screenshot of the last step of every slide (every step with `all`, plus a list of overflowing or small text), prints each step counter and prints the deck to `deck.pdf` |

Open `example.html` in a browser to see it: arrow keys, click or swipe to step, N for notes, F for full screen, `#s3-2` in the URL to jump to slide 3, step 2. Ctrl+P prints one page per slide at its last step. With the system's reduced-motion setting on, steps change without movement.

## What runs and where data goes

Nothing runs on its own. The skill has no hooks, MCP servers or network calls.

- `icons.py` reads SVG/PNG files from a local folder you pass on the command line and prints JavaScript to stdout. It refuses SVGs that contain scripts or event handlers.
- `check_deck.sh` starts a local headless Chrome (path in `CHROME`, macOS default otherwise) on a local file and writes PNG screenshots and a PDF to the folder you pass.
- The HTML files load two fonts from Google Fonts (Onest, JetBrains Mono). Remove the `<link>` tags to work fully offline; the system font fallback is defined.

The plugin ships no icon files. The demo page inlines AWS Architecture Icons in its diagram, which AWS allows ("We allow customers and partners to use these toolkits and assets to create architecture diagrams"). Download the sets you need under their own terms:

- AWS: https://aws.amazon.com/architecture/icons/
- Microsoft Azure: https://learn.microsoft.com/azure/architecture/icons/
- Google Cloud: https://cloud.google.com/icons
- Kubernetes: https://github.com/kubernetes/community/tree/master/icons
- CNCF projects: https://github.com/cncf/artwork
- Generic icons: https://lucide.dev or https://tabler.io/icons

The skill itself is not tied to any cloud: the engines draw boxes, edges and moving objects, and the icons are whatever you feed them.

## License

MIT, see `LICENSE`.
