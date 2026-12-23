# Interactive HTML Deck Lite

A Claude Code skill for presentations that explain how a system works, built as one self-contained HTML file. Each deck is a fixed 16:9 stage that scales to the window. Slides build in steps, and the diagram moves between steps: packets travel along the edges of an architecture graph, servers are replaced while their workloads move, points settle on a map of meaning, ranked lists merge, and a terminal replays a command with its real output. Every slide has one message, a scenario line, a narration strip and speaker notes, and a deck meant to be read alone opens with the notes visible.

## How it differs from other deck skills

| | This skill | Typical HTML deck skill |
|---|---|---|
| Builds inside a slide | Each step draws a full state; back and forward both work | Elements fade in once when the slide opens |
| Animation | The process moves: packets along edges, workloads between servers, rows between ranked lists, a terminal replay | Entrance effects on text and cards |
| Speaker notes | One key away, and open by default for a deck read alone | Only in the PPTX export, if any |
| Story | Intake questions and recipes for problem, "explain in simple words", review and agreement decks | Layout rules only |

Why this matters:

- How something works is a change over time. A step here is a full state of the diagram, so moving forward animates the change and moving back shows the previous state again. A link can open any slide at any step.
- Claude writes only data for the engines (which boxes are lit, where each item sits). The animation code is the same in every deck, so every deck behaves the same way.
- A deck is usually sent around after the meeting. The scenario line, the narration for each step and the notes keep it readable without the speaker.
- Before building, the skill asks about the audience, the goal, live or read alone, and how much internal detail to show. Every figure needs a source and a date in the notes.
- The stage is a fixed 1280 by 720 that scales to any window, with one light theme and no text below 15px, so the slides stay readable on a projector and in a screen share.

For a pitch deck with a theme to pick from, one of the others fits better.

## Use

Ask Claude for a deck, a briefing or an "explain it in simple words" piece. It asks who the audience is, what they should do after the deck, and whether it is presented live or read alone. Open the HTML file it writes in a browser: arrow keys, click or swipe to step, N for notes, F for full screen, and print from the browser for a PDF with one page per slide.

## Lite and full

This lite version is the method as text: intake questions, slide recipe, story order, the engines and how their state works, numbers, text, look, controls and the checks before publishing. Claude writes each page from it.

The full plugin, interactive-html-deck in the same GitHub repository, adds a starting template, a six-slide example deck, a script that builds an icon map from official cloud, Kubernetes and vendor icon sets, and a script that captures every slide in a headless browser and prints the deck to PDF. Its pages come out more alike from deck to deck, and the repository has a live demo.

## Privacy

The plugin is one skill: text that tells Claude how to build a deck. It has no hooks, servers or scripts, contacts no service and collects nothing. The decks Claude writes with it load two fonts from Google Fonts by default; ask for system fonts if a deck must work fully offline.

## Support

Open an issue in the plugin's GitHub repository.

## License

MIT
