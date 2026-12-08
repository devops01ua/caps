"""Regenerate directory/, the skill-only plugin interactive-html-deck-lite for the Claude plugin directory.

usage: python3 -I make_lite.py
It copies SKILL.md, template.html and example.html from the full plugin and rewrites the parts of SKILL.md
that call icons.py or check_deck.sh, which the lite plugin does not ship. Run it after every change to the skill.
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "plugins/interactive-html-deck/skills/interactive-html-deck"
DST = ROOT / "directory/skills/interactive-html-deck"
DST.mkdir(parents=True, exist_ok=True)
for f in ("template.html", "example.html"):
    shutil.copyfile(SRC / f, DST / f)

FULL = "https://github.com/devops01ua/caps/tree/main/plugins/interactive-html-deck"
CHROME = "headless Chrome (`--headless=new --hide-scrollbars --window-size=1320,780 --virtual-time-budget=6000`)"
t = (SRC / "SKILL.md").read_text()
for a, b in [
    ("- `icons.py`: builds `const ICONS = {...}` from any icon files on disk (official cloud architecture icons, Kubernetes/CNCF icons, vendor logos, general icon sets), for Graph nodes and group boxes.\n"
     "- `check_deck.sh`: screenshots the last step of every slide with headless Chrome, prints each step counter and prints the deck to `deck.pdf`.\n",
     f"- The full plugin ({FULL}) adds `icons.py`, which builds the icon map below, and `check_deck.sh`, which runs the slide check below. This lite version ships no scripts, so you do both steps directly.\n"),
    ("2. Build the map, mixing sets as needed: `python3 -I icons.py <root> lambda='aws/Architecture-Service-Icons_*/Arch_Compute/48/Arch_AWS-Lambda_48.svg' pod=k8s/icons/svg/resources/labeled/pod.svg user=lucide/icons/user.svg`. It refuses SVGs with scripts or event handlers.\n"
     "3. Replace `const ICONS = {}` with the output.",
     "2. Build the map, mixing sets as needed: for each icon (for example `lambda` = `Arch_Compute/48/Arch_AWS-Lambda_48.svg` from the AWS set, `pod` = `icons/svg/resources/labeled/pod.svg` from the Kubernetes set), read the SVG, refuse it if it contains `<script`, an `on...=` event handler or a link to an outside URL, and encode it as a `data:image/svg+xml;base64,...` URI.\n"
     "3. Replace `const ICONS = {}` with `const ICONS = {key: dataUri, ...}`."),
    (" before using it (the script does this too).", " before using it."),
    ("3. **Check every slide.** Run `bash check_deck.sh deck.html <out dir>` and read every PNG. Look for:",
     f"3. **Check every slide.** For slide i with N steps, take a screenshot of `deck.html#si-N` with {CHROME} and `--screenshot`, and read its counter from `--dump-dom` (the text of `<span id=\"where\">`). Read every PNG. Look for:"),
    ("Ctrl+P in the browser, or the `deck.pdf` from `check_deck.sh` (it opens the deck with `?print`).",
     "Ctrl+P in the browser, or headless Chrome with `--no-pdf-header-footer --print-to-pdf=deck.pdf` on `deck.html?print`."),
    ("| Hand-drawn service boxes | Official icons through `icons.py` |", "| Hand-drawn service boxes | Official icons inlined as data URIs |"),
    ("| Counter \"wrong\" in a screenshot | Read the DOM dump line from `check_deck.sh` |", "| Counter \"wrong\" in a screenshot | Read the counter from `--dump-dom` |"),
]:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, b)
assert "icons.py" not in t.replace(FULL, "").split("adds `icons.py`")[1] and "check_deck.sh" not in t.split("`check_deck.sh`, which runs")[1], "a script reference is left"
(DST / "SKILL.md").write_text(t)
print("wrote", DST)
