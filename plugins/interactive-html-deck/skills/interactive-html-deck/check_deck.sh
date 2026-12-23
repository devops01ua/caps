#!/usr/bin/env bash
# Screenshot the last step of every slide of a deck, plus a DOM dump of each counter.
# usage: bash check_deck.sh <deck.html> <out dir> [all]   (needs Chrome or Chromium)
# With "all" it also captures every step (s<slide>-<step>.png, 6 at a time) and lists text that leaves its box
# or is under 15px. A card that has not appeared yet can be listed too: look at the picture.
# Also prints the whole deck to <out dir>/deck.pdf, one page per slide at its last step.
# Read every PNG: look for the h2 over the .uc line, text past the narration strip, labels on top of
# each other, edges through boxes. Headless capture can show the step before the one asked for
# (virtual time); the DOM dump line "N/M · step k/K" is the truth for the counter.
set -eu
deck=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); out=$2; mkdir -p "$out"
chrome=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}  # set CHROME on Linux, e.g. CHROME=google-chrome
steps=$(grep -o 'data-steps="[0-9]*"' "$deck" | grep -o '[0-9]*')
i=0
for k in $steps; do
  i=$((i + 1))
  "$chrome" --headless=new --disable-gpu --hide-scrollbars --window-size=1320,780 --virtual-time-budget=6000 \
    --screenshot="$out/s$i.png" "file://$deck#s$i-$k" >/dev/null 2>&1
  where=$("$chrome" --headless=new --disable-gpu --virtual-time-budget=3000 --dump-dom "file://$deck#s$i-$k" 2>/dev/null \
    | grep -o '<span id="where">[^<]*' | sed 's/<span id="where">//')
  echo "s$i: $where -> $out/s$i.png"
done
"$chrome" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=6000 \
  --print-to-pdf="$out/deck.pdf" "file://$deck?print" >/dev/null 2>&1
echo "pdf: $out/deck.pdf"

[ "${3:-}" = all ] || exit 0
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
cat "$deck" - > "$tmp/deck.html" <<'JS'
<script>
document.head.insertAdjacentHTML('beforeend', '<style>*{transition:none!important;animation-duration:0s!important}</style>');
setTimeout(() => {
  const hits = [], sl = document.querySelector('.slide.on');
  sl.querySelectorAll('*').forEach(e => {
    if (e.closest('aside,svg') || !e.offsetParent) return;
    const text = e.textContent.trim().slice(0, 40), size = parseFloat(getComputedStyle(e).fontSize);
    if ([...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()) && size < 15) hits.push(`small ${size}px "${text}"`);
    if (e.clientWidth && e.scrollWidth > e.clientWidth + 1 && text) hits.push(`too wide "${text}"`);
  });
  const n = sl.querySelector('.narr'), f = sl.querySelector('.foot');
  if (n && f && n.offsetTop + n.offsetHeight > f.offsetTop) hits.push('narration over the footer');
  document.title = `CHECK ${location.hash}: ${hits.join('; ') || 'ok'}`;
}, 900);
</script>
JS
i=0; job=0
for k in $steps; do
  i=$((i + 1))
  for j in $(seq 1 "$k"); do
    ("$chrome" --headless=new --disable-gpu --hide-scrollbars --user-data-dir="$tmp/p$i-$j" --window-size=1320,780 --virtual-time-budget=3000 \
      --screenshot="$out/s$i-$j.png" --dump-dom "file://$tmp/deck.html#s$i-$j" 2>/dev/null | grep -o '<title>CHECK[^<]*' | sed 's/<title>//' || echo "no result for s$i-$j") &
    job=$((job + 1)); [ $((job % 6)) -ne 0 ] || wait
  done
done
wait
