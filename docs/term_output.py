"""Refresh docs/term-output.json: the real output of icons.py and check_deck.sh that the demo's terminal slide replays.

usage: python3 -I docs/term_output.py <unzipped AWS Architecture Icons package dir>
Run it after docs/build.py, then run docs/build.py again so the slide shows this output.
Lines are trimmed for the slide: long icon data is cut, and the screenshot folder is shown as out/.
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SK = ROOT / "plugins/interactive-html-deck/skills/interactive-html-deck"
PKG = Path(sys.argv[1]) if len(sys.argv) > 1 else sys.exit(__doc__)
ICONS = {"lambda": "Architecture-Service-Icons_*/Arch_Compute/48/Arch_AWS-Lambda_48.svg",
         "s3": "Architecture-Service-Icons_*/Arch_Storage/48/Arch_Amazon-Simple-Storage-Service_48.svg"}

out = subprocess.run(["python3", "-I", str(SK / "icons.py"), str(PKG)] + [f"{k}={v}" for k, v in ICONS.items()],
                     capture_output=True, text=True, check=True).stdout
data = json.loads(out.strip()[len("const ICONS = "):-1])
icons = [["cm", "$ python3 -I icons.py aws-icons/ " + " ".join(f"{k}='…/{Path(v).name}'" for k, v in ICONS.items())],
         ["", "const ICONS = {" + ", ".join(f'"{k}": "{v[:34]}…"' for k, v in data.items()) + "};"]]

with tempfile.TemporaryDirectory() as tmp:
    run = subprocess.run(["bash", str(SK / "check_deck.sh"), str(ROOT / "docs/index.html"), "out", "all"],
                         cwd=tmp, capture_output=True, text=True, check=True).stdout
lines = run.strip().splitlines()
last = [l for l in lines if re.match(r"s\d+: ", l)]
pdf = [l for l in lines if l.startswith("pdf:")]
checks = sorted((l for l in lines if l.startswith("CHECK")), key=lambda l: [int(n) for n in re.findall(r"\d+", l.split(":")[0])])
odd = [l for l in lines if l.startswith("no result")]
hits = [l for l in checks if not l.endswith(": ok")]
SHOWN = 6  # the stage holds 13 lines
deck = [["cm", "$ bash check_deck.sh docs/index.html out/"]]
deck += [["hit" if i == 1 else "", l] for i, l in enumerate(last[:SHOWN])]
deck += [["gr", f"… {len(last) - SHOWN} more slides"], ["ok", pdf[0]]]
every = [["cm", "$ bash check_deck.sh docs/index.html out/ all"], ["gr", "… the lines above, then one per step"]]
every += [["", l] for l in checks[:SHOWN]]
every += [["gr", f"… {len(checks) - SHOWN} more steps, {len(hits)} of {len(checks)} with something to look at"]]
if odd:
    sys.exit("steps without a result: " + "; ".join(odd))
print("\n".join(hits), file=sys.stderr)

(ROOT / "docs/term-output.json").write_text(json.dumps({"icons": icons, "deck": deck, "all": every}, ensure_ascii=False, indent=1) + "\n")
print("\n".join(l for _, l in icons + deck + every))
