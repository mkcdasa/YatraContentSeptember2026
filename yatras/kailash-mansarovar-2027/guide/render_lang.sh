#!/usr/bin/env bash
# Kailash 2027 in Telugu, Hindi, Kannada, Tamil – priced set only (guides, batch/master/pictures posters, 30 photo posters).
# Needs i18n/parts/<lang>_*.json (translations of i18n/en.json). Run after a priced `bash render.sh` (build/ holds the English HTML).
#   bash render_lang.sh [te hi kn ta]  -> out/lang/<Language>/...
set -euo pipefail
G="$(cd "$(dirname "$0")" && pwd)"; ENG="$G/../../../.claude/skills/punya-kshetras-brand/engine"; B="$G/build"
LANGS="${*:-te hi kn ta}"
cd "$B"
# English HTML of the priced set (render.sh may have left the no-price guides in build/)
for k in heli overland heli_nri overland_nri; do python3 "$G/make_guide.py" $k >/dev/null; python3 "$G/make_poster.py" $k >/dev/null; done
python3 "$G/make_master.py" >/dev/null; python3 "$G/make_gallery.py" >/dev/null
python3 "$G/make_photo_posters.py" >/dev/null; python3 "$G/make_heli_posters.py" >/dev/null; python3 "$G/make_nri_posters.py" >/dev/null
python3 "$G/i18n_kailash.py" extract
for l in $LANGS; do
  python3 -c "
import json,glob
d={}
for f in sorted(glob.glob('$G/i18n/parts/${l}_*.json')): d.update(json.load(open(f)))
json.dump(d,open('$G/i18n/$l.json','w'),ensure_ascii=False,indent=0)"
done
python3 "$G/i18n_kailash.py" apply $LANGS
jpg(){ python3 -c "from PIL import Image;Image.open('$1.png').convert('RGB').save('$1.jpg',quality=90)"; rm "$1.png"; }
for l in $LANGS; do
  case $l in te) L=Telugu;; hi) L=Hindi;; kn) L=Kannada;; ta) L=Tamil;; esac
  OD="$G/out/lang/$L"; mkdir -p "$OD/Photo-Posters"
  for f in Kailash-Manasa-Sarovar-Yatra-2027-*-Batches.html; do N=$(basename "$f" .html)
    node "$ENG/chk.js" "${N}_$l.html" || echo "WARNING: overflowing pages in $N $L"
    node "$ENG/render.js" "${N}_$l.html" "$OD/$N-$L.pdf" "prev_${l}_$N"
  done
  for k in heli overland heli_nri overland_nri; do
    case $k in heli) N=Helicopter-Batches;; overland) N=Overland-Batches;; heli_nri) N=Helicopter-NRI-Batches;; overland_nri) N=Overland-NRI-Batches;; esac
    P="$OD/Kailash-Manasa-Sarovar-Yatra-2027-$N-Poster-$L"; node "$ENG/rposter.js" "poster_${k}_$l.html" "$P.png" "$P.pdf"; jpg "$P"
  done
  P="$OD/Kailash-Manasa-Sarovar-Yatra-2027-All-Batches-Master-Poster-$L"; node "$ENG/rposter.js" "master_$l.html" "$P.png" "$P.pdf" 1240 1754; jpg "$P"
  P="$OD/Kailash-Manasa-Sarovar-Yatra-2027-Pictures-Poster-$L"; node "$ENG/rposter.js" "gallery_$l.html" "$P.png" "$P.pdf"; jpg "$P"
  for spec in "photo:make_photo_posters:Photo" "heli:make_heli_posters:Helicopter-Photo" "nri:make_nri_posters:NRI-Photo"; do
    IFS=: read pre mk lab <<<"$spec"
    for p in $(python3 "$G/$mk.py"); do f=${p%%:*}; P="$OD/Photo-Posters/Kailash-Yatra-2027-$lab-Poster-${p#*:}-$L"
      node "$ENG/rposter.js" "${f%.html}_$l.html" "$P.png" "$P.pdf"; jpg "$P"
    done
  done
done
