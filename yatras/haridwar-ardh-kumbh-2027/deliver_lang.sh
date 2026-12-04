#!/bin/bash
# bash deliver_lang.sh <code> <Language> [skipbuild]
set -e; cd "$(dirname "$0")"
c=$1; L=$2; S=Haridwar-Ardh-Kumbh-Yatra-2027; D=../../docs/brochures/Haridwar-Ardh-Kumbh-2027/$L
[ -z "$3" ] && bash ../../.claude/skills/punya-kshetras-brand/engine/build.sh . $c 2>&1 | grep -iE "overflow|missing|needed" || true
python3 batch_i18n.py $c
mkdir -p out/$L $D
node batch_render.cjs build/batches_$c.html out/$L/$S-Batches-Poster-$L.png out/$L/$S-Batches-Poster-$L.pdf
python3 -c "from PIL import Image; Image.open('out/$L/$S-Batches-Poster-$L.png').convert('RGB').save('out/$L/$S-Batches-Poster-$L.jpg',quality=90)"
rm -f out/$L/$S-Batches-Poster.p*
for f in Batches-Poster Poster; do cp out/$L/$S-$f-$L.jpg out/$L/$S-$f-$L.pdf $D/; done
cp out/$L/$S-Brochure-$L.pdf out/$L/$S-Yatri-Itinerary-$L.pdf $D/
cp whatsapp/$c.txt $D/$S-WhatsApp-$L.txt
ls $D
