# Interactive HTML Deck Lite

A Claude Code skill that builds a presentation as one self-contained HTML file. Each deck is a fixed 16:9 stage that scales to the window. Slides build in steps, and the diagram moves between steps: packets travel along the edges of an architecture graph, servers are replaced while their workloads move, points settle on a map of meaning, ranked lists merge, and a terminal replays a command with its real output. Every slide has one message, a scenario line, a narration strip and speaker notes, and a deck meant to be read alone opens with the notes visible.

Live demo, built with the full plugin: https://devops01ua.github.io/caps/

## How it differs from other deck skills

| | This skill | Typical HTML deck skill |
|---|---|---|
| Builds inside a slide | Each step draws a full state; back and forward both work | Elements fade in once when the slide opens |
| Animation | The process moves: packets along edges, workloads between servers, rows between ranked lists, a terminal replay | Entrance effects on text and cards |
| Speaker notes | On N, and open by default for a deck read alone | Only in the PPTX export, if any |
| Story | Intake questions and recipes for problem, "explain in simple words" and agreement decks | Layout rules only |

Why this matters:

- How something works is a change over time. A step here is a full state of the diagram, so moving forward animates the change and moving back shows the previous state again; a link like `#s4-3` opens slide 4 at step 3.
- Claude writes data for the engines (which boxes are lit, where each item sits), not animation code, so every deck behaves the same way.
- A deck is usually sent around after the meeting. The scenario line, the narration strip for each step and the notes panel keep it readable without the speaker.
- Before building, the skill asks about the audience, the goal, live or read alone, and how much internal detail to show; every figure needs a source and a date in the notes.
- The stage is a fixed 1280x720 that scales to any window, with one light theme and no text below 15px, so the slides stay readable on a projector and in a screen share.

The full plugin, `interactive-html-deck`, adds two scripts: `icons.py` for official cloud and Kubernetes icons, and `check_deck.sh`, which screenshots the last step of every slide in headless Chrome and writes a PDF. Its README has the longer comparison.

For a pitch deck with a theme to pick from, one of the others fits better.

## Install

```
/plugin install interactive-html-deck-lite --marketplace devops01ua/caps
```

Then ask Claude for a deck, a briefing or an "explain it in simple words" piece. It asks who the audience is, what they should do after the deck, and whether it is presented live or read alone.

## What is in it

| File | Purpose |
|---|---|
| `skills/interactive-html-deck/SKILL.md` | The method: intake questions, slide recipe, story order, engines, numbers, text, look, controls and the checks before publishing |
| `template.md` | The starting HTML page in one fenced block: the stage, the controls and the engine for objects moving between boxes |
| `example.md` | The HTML page of a 6-slide example, in one fenced block, with the graph, map of meaning, lists, terminal and bar engines |

The plugin holds only Markdown: the directory does not take HTML or scripts from unverified publishers, so each page sits in a fenced block that Claude copies into an `.html` file. To try the example yourself, copy the block from `example.md` into `example.html` and open it in a browser: arrow keys, click or swipe to step, N for notes, F for full screen, Ctrl+P for a PDF with one page per slide.

## Lite and full

This lite version is the skill alone. The full plugin, `interactive-html-deck` in the same repository, adds two helper scripts: `icons.py` builds an icon map from official cloud, Kubernetes and vendor icon sets, and `check_deck.sh` screenshots every slide in headless Chrome and prints the deck to PDF. Without them, the skill tells Claude how to do both steps directly.

```
/plugin install interactive-html-deck --marketplace devops01ua/caps
```

## Privacy

The plugin contains no hooks, MCP servers or scripts, collects nothing and sends nothing anywhere. The HTML files it writes load two fonts from Google Fonts (Onest and JetBrains Mono); remove the two `<link>` tags to work fully offline, and the system fonts take over.

## Support

Questions and bugs: https://github.com/devops01ua/caps/issues

## License

MIT, see `LICENSE`.
