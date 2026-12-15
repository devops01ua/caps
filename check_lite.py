"""Check directory/, the skill-only plugin interactive-html-deck-lite, against the Claude plugin directory policy.

usage: python3 -I check_lite.py
The directory refuses plugins from unverified publishers whose text files hold commands, variables, character
codes, downloads, web addresses or links; it matches words, and plugin validate does not run this check. The lite
SKILL.md and README.md are kept by hand as plain text. Links belong only in the link fields of plugin.json.
Run this after every change to the lite plugin; it exits 1 and prints the hits when something slipped in.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "directory"
PATTERNS = {
    "inline code or fence": r"`",
    "web address": r"https?://|www\.|\b[\w-]+\.(com|org|io|net|dev|app)\b",
    "variable": r"\$",
    "character code": r"&#|\\[ux][0-9a-fA-F]|#[0-9a-fA-F]{3,6}\b",
    "download": r"(?i)download|\bwget\b|\bcurl\b",
    "shell command": r"(?i)\b(python3?|bash|sh|node|npm|npx|pip|git|claude)\s+-|\s--[a-z]|(^|\s)/[a-z]+ [a-z]",
    "agent or skill file name": r"\b[A-Z]+\.md\b|\.(sh|py|js|ts|html)\b",
    "tag": r"<[a-zA-Z/!]",
}
hits = 0
files = [p for p in ROOT.rglob("*") if p.is_file() and p.suffix in {".md", ".txt", ".yaml", ".yml"}] + [ROOT / "LICENSE"]
for p in files:
    for n, line in enumerate(p.read_text().splitlines(), 1):
        for name, rx in PATTERNS.items():
            if re.search(rx, line):
                hits += 1
                print(f"{p.relative_to(ROOT)}:{n}: {name}: {line.strip()[:110]}")
extra = sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file() and p not in files and p.suffix not in {".json", ".png"})
if extra:
    hits += 1
    print("files the directory may refuse:", extra)
print("clean" if not hits else f"{hits} hits")
sys.exit(1 if hits else 0)
