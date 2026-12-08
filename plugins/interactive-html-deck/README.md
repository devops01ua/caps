# Interactive HTML deck

A Claude Code plugin with one skill, `interactive-html-deck`. It teaches Claude to build a presentation as a single self-contained HTML file instead of a scrolling web page or a static slide file.

Each deck is a fixed 16:9 stage (1280x720, scaled to the window). Slides build in steps, and diagrams move between steps: packets travel along the edges of an architecture graph, pods move between nodes, points settle on a "map of meaning", ranked lists merge, and bars grow from before to after. Every slide has one message, a one-line scenario under the title, a narration strip that changes with each step, and speaker notes. A deck meant to be read alone opens with the notes visible.

Live demo: https://devops01ua.github.io/caps/ - arrow keys or click to step, N for notes. It is built from `example.html` and `template.html` by `docs/build.py`; slide 3 shows an architecture graph with official AWS Architecture Icons.

## Install

```
/plugin install interactive-html-deck --marketplace devops01ua/caps
```

On older Claude Code: `/plugin marketplace add devops01ua/caps`, then `/plugin install interactive-html-deck@caps`.

## What is in it

| File | Purpose |
|---|---|
| `skills/interactive-html-deck/SKILL.md` | The method: intake questions, slide recipe, story order, engines, numbers, text, look, controls, shipping checks |
| `template.html` | Stage, controls and the Sim engine (objects in boxes) |
| `example.html` | A 5-slide English example with the Graph, MeaningMap, Lists and bar engines; all numbers are illustrative |
| `icons.py` | Builds a `const ICONS = {...}` map from icon files you download yourself: AWS, Azure or Google Cloud architecture icons, Kubernetes/CNCF icons, vendor logos, or a generic set such as Lucide |
| `check_deck.sh` | Takes a headless Chrome screenshot of the last step of every slide and prints each step counter |

Open `example.html` in a browser to see it: arrow keys or click to step, N for notes, F for full screen, `#s3-2` in the URL to jump to slide 3, step 2.

## What runs and where data goes

Nothing runs on its own. The skill has no hooks, MCP servers or network calls.

- `icons.py` reads SVG/PNG files from a local folder you pass on the command line and prints JavaScript to stdout. It refuses SVGs that contain scripts or event handlers.
- `check_deck.sh` starts a local headless Chrome (path in `CHROME`, macOS default otherwise) on a local file and writes PNG screenshots to the folder you pass.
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
