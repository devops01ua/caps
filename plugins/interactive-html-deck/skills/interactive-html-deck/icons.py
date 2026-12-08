"""Print `const ICONS = {...};` with icon files inlined as data URIs, for Graph nodes and group boxes.

Works with any icon set you have on disk: a cloud provider's official architecture icons
(AWS, Azure, Google Cloud), the Kubernetes or CNCF icon sets, vendor logos, or general-purpose
icons such as Lucide or Tabler. Download each set yourself, under its own terms, into its own
empty folder; nothing is bundled here.

usage: python3 -I icons.py <icon root dir> key=relative/path.svg [key=path.png ...]
       Each path is relative to the root dir, or absolute. Glob patterns are allowed when they
       match exactly one file, which helps with dated folder names, e.g.
       lambda='Architecture-Service-Icons_*/Arch_Compute/48/Arch_AWS-Lambda_48.svg'
       aks='Icons/containers/*Kubernetes-Services.svg'
       pod='svg/resources/labeled/pod.svg'
SVG files with <script> or on...= handlers are refused: inline only static artwork.
"""
import base64, json, re, sys
from pathlib import Path

MIME = {".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}

if len(sys.argv) < 3:
    sys.exit(__doc__)
root = Path(sys.argv[1])
icons = {}
for arg in sys.argv[2:]:
    key, rel = arg.split("=", 1)
    hits = [Path(rel)] if Path(rel).is_absolute() else sorted(root.glob(rel))
    if len(hits) != 1:
        sys.exit(f"{key}: {rel} matched {len(hits)} files, need exactly 1")
    path = hits[0]
    mime = MIME.get(path.suffix.lower())
    if not mime:
        sys.exit(f"{key}: unsupported file type {path.suffix}")
    data = path.read_bytes()
    if mime == "image/svg+xml" and re.search(rb"<script|\son[a-z]+\s*=", data, re.I):
        sys.exit(f"{key}: {path} has a script or event handler, refusing to inline it")
    icons[key] = f"data:{mime};base64," + base64.b64encode(data).decode()
print("const ICONS = " + json.dumps(icons) + ";")
