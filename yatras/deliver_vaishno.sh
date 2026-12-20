#!/bin/bash
# Build a Vaishno Devi package (priced + no-price, all languages) and copy it into docs/ under the published file names.
# bash deliver_vaishno.sh <workdir> <brochure-name> <poster-name> <itinerary-name>
set -e; cd "$(dirname "$0")"; W=$1; B=$2; P=$3; I=$4; E=../.claude/skills/punya-kshetras-brand/engine
S=$(python3 -c "import sys;sys.path.insert(0,'$W');from package import PACKAGE as p;print(p['slug'])" 2>/dev/null || grep -oP "'slug':\s*'\K[^']+" $W/package.py)
for mode in priced np; do
  if [ $mode = np ]; then export NOPRICE=1; D=../docs/brochures-no-price; else unset NOPRICE; D=../docs/brochures; fi
  bash $E/build.sh $W te hi kn ta 2>&1 | grep -iE "overflow|missing" || true
  for f in $W/build/brochure.html $W/build/brochure_{te,hi,kn,ta}.html; do node $E/chk.js $f; done
  cp $W/out/$S-Brochure.pdf $D/$B.pdf; cp $W/out/$S-Yatri-Itinerary.pdf $D/$I.pdf
  cp $W/out/$S-Poster.jpg $D/$P.jpg; cp $W/out/$S-Poster.pdf $D/$P.pdf
  for L in Telugu Hindi Kannada Tamil; do
    cp $W/out/$L/$S-Brochure-$L.pdf $D/$L/$B-$L.pdf; cp $W/out/$L/$S-Yatri-Itinerary-$L.pdf $D/$L/$I-$L.pdf
    cp $W/out/$L/$S-Poster-$L.jpg $D/$L/$P-$L.jpg; cp $W/out/$L/$S-Poster-$L.pdf $D/$L/$P-$L.pdf
  done
  echo "$mode delivered"
done
