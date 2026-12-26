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
# NOPRICE=1 bash render.sh -> out/no-price/ (package price left out)
NP=""; OD="$G/out"; [ "${NOPRICE:-0}" = 1 ] && { NP=np; OD="$G/out/no-price"; mkdir -p "$OD"; }
for k in heli overland heli_nri overland_nri; do
  python3 "$G/make_guide.py" $k $NP
  S=$(ls -t "$B"/*.html | head -1); N=$(basename "$S" .html)
  node "$ENG/chk.js" "$S" || echo "WARNING: overflowing pages in $N"
  node "$ENG/render.js" "$S" "$OD/$N.pdf" "prev_$k$NP"
done
ls -la "$G/out"
# Batch posters -> out/[no-price/]*-Poster.{jpg,pdf}
if true; then
  cd "$B"
  for k in heli overland heli_nri overland_nri; do
    python3 "$G/make_poster.py" $k $NP
    case $k in heli) N=Kailash-Manasa-Sarovar-Yatra-2027-Helicopter-Batches;; overland) N=Kailash-Manasa-Sarovar-Yatra-2027-Overland-Batches;;
      heli_nri) N=Kailash-Manasa-Sarovar-Yatra-2027-Helicopter-NRI-Batches;; overland_nri) N=Kailash-Manasa-Sarovar-Yatra-2027-Overland-NRI-Batches;; esac
    node "$ENG/rposter.js" "poster_$k.html" "$OD/$N-Poster.png" "$OD/$N-Poster.pdf"
    python3 -c "from PIL import Image;Image.open('$OD/$N-Poster.png').convert('RGB').save('$OD/$N-Poster.jpg',quality=90)"; rm "$OD/$N-Poster.png"
  done
fi
# Master poster: all batches, dates and prices on one page (priced build only) -> out/*-All-Batches-Master-Poster.{jpg,pdf}
if [ "${NOPRICE:-0}" != 1 ]; then
  cd "$B"; python3 "$G/make_master.py"; N=Kailash-Manasa-Sarovar-Yatra-2027-All-Batches-Master-Poster
  node "$ENG/rposter.js" master.html "$OD/$N.png" "$OD/$N.pdf" 1240 1754
  python3 -c "from PIL import Image;Image.open('$OD/$N.png').convert('RGB').save('$OD/$N.jpg',quality=90)"; rm "$OD/$N.png"
fi
# Pictures poster: photo mosaic, months only, no dates or prices (both builds) -> out/[no-price/]*-Pictures-Poster.{jpg,pdf}
cd "$B"; python3 "$G/make_gallery.py"; N=Kailash-Manasa-Sarovar-Yatra-2027-Pictures-Poster
node "$ENG/rposter.js" gallery.html "$OD/$N.png" "$OD/$N.pdf"
python3 -c "from PIL import Image;Image.open('$OD/$N.png').convert('RGB').save('$OD/$N.jpg',quality=90)"; rm "$OD/$N.png"
# Photo posters from our own June 2026 yatra photos (no dates/prices) -> out/[no-price/]photo-posters/*.{jpg,pdf}
if [ "${NOPRICE:-0}" != 1 ]; then cd "$B"; PD="$G/out/photo-posters"; mkdir -p "$PD"
for p in $(python3 "$G/make_photo_posters.py"); do f=${p%%:*}; N=Kailash-Yatra-2027-Photo-Poster-${p#*:}
  node "$ENG/rposter.js" "$f" "$PD/$N.png" "$PD/$N.pdf"
  python3 -c "from PIL import Image;Image.open('$PD/$N.png').convert('RGB').save('$PD/$N.jpg',quality=90)"; rm "$PD/$N.png"
done
for p in $(python3 "$G/make_heli_posters.py"); do f=${p%%:*}; N=Kailash-Yatra-2027-Helicopter-Photo-Poster-${p#*:}
  node "$ENG/rposter.js" "$f" "$PD/$N.png" "$PD/$N.pdf"
  python3 -c "from PIL import Image;Image.open('$PD/$N.png').convert('RGB').save('$PD/$N.jpg',quality=90)"; rm "$PD/$N.png"
done
for p in $(python3 "$G/make_nri_posters.py"); do f=${p%%:*}; N=Kailash-Yatra-2027-NRI-Photo-Poster-${p#*:}
  node "$ENG/rposter.js" "$f" "$PD/$N.png" "$PD/$N.pdf"
  python3 -c "from PIL import Image;Image.open('$PD/$N.png').convert('RGB').save('$PD/$N.jpg',quality=90)"; rm "$PD/$N.png"
done
fi
