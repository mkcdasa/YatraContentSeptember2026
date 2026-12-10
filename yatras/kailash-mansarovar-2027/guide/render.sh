#!/usr/bin/env bash
# Build all four Kailash 2027 travel guides: bash render.sh  -> out/*.pdf (+ build/prev_* PNG previews)
set -euo pipefail
G="$(cd "$(dirname "$0")" && pwd)"; ENG="$G/../../../.claude/skills/punya-kshetras-brand/engine"; A="$ENG/../assets"
B="$G/build"; mkdir -p "$B/img" "$G/out"
cp "$A/style.css" "$B/"; cp -r "$A/fonts" "$A/brand" "$B/"; cp "$A"/img/* "$B/img/"; cp "$G"/../img/* "$B/img/"
cd "$B"
python3 -c "
import glob
from PIL import Image
for f in glob.glob('img/*.jpg'):
  im=Image.open(f)
  if max(im.size)>1400: im.thumbnail((1400,1400)); im.convert('RGB').save(f,quality=82)
"
for k in heli overland heli_nri overland_nri; do
  python3 "$G/make_guide.py" $k
  S=$(ls -t "$B"/*.html | head -1); N=$(basename "$S" .html)
  node "$ENG/chk.js" "$S" || echo "WARNING: overflowing pages in $N"
  node "$ENG/render.js" "$S" "$G/out/$N.pdf" "prev_$k"
done
ls -la "$G/out"
