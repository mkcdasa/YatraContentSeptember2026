#!/usr/bin/env bash
# Social posters from a spec file. Usage: bash social.sh <workdir> [spec.py]   (spec defaults to <workdir>/social.py)
#   <workdir>/img/ holds the photos the spec names. Output: <workdir>/out/social/<PREFIX>-NN-Name.{jpg,pdf}
#   PREFIX comes from the spec (PREFIX = "Kailash-2027"), default "Social".
set -euo pipefail
ENG="$(cd "$(dirname "$0")" && pwd)"; ASSETS="$ENG/../assets"
W="$(cd "$1" && pwd)"; SPEC="$(cd "$(dirname "${2:-$W/social.py}")" && pwd)/$(basename "${2:-$W/social.py}")"
B="$W/social-build"; O="$W/out/social"; mkdir -p "$B/img" "$O"
cp "$ASSETS/style.css" "$B/"; cp -r "$ASSETS/fonts" "$ASSETS/brand" "$B/"
[ -d "$W/img" ] && cp -r "$W"/img/. "$B/img/"
export PYTHONPATH="$ENG" PYTHONDONTWRITEBYTECODE=1
cd "$B"
python3 "$ENG/social.py" "$SPEC"
PREFIX=$(python3 -c "import importlib.util as u;s=u.spec_from_file_location('s','$SPEC');m=u.module_from_spec(s);s.loader.exec_module(m);print(getattr(m,'PREFIX','Social'))")
python3 -c "import json;[print(*x) for x in json.load(open('social_list.json'))]" | while read -r N WD HT; do
  node "$ENG/rposter.js" "social_$N.html" "$O/$PREFIX-$N.png" "$O/$PREFIX-$N.pdf" "$WD" "$HT"
  python3 -c "from PIL import Image;Image.open('$O/$PREFIX-$N.png').convert('RGB').save('$O/$PREFIX-$N.jpg',quality=92)"; rm "$O/$PREFIX-$N.png"
done
echo "Done: $O"; ls "$O"
