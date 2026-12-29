#!/usr/bin/env bash
# Social posters from a spec file.
#   bash social.sh <workdir> [te hi kn ta ...]      English always; each language code adds a translated set
#   bash social.sh <workdir> extract                writes <workdir>/i18n/social_en.json (strings to translate)
# Spec: <workdir>/social.py (SPEC=path to override). Photos: <workdir>/img/.
# Translations: <workdir>/i18n/social_<lang>.json = {"English string": "translation", ...}
# Output: <workdir>/out/social/<PREFIX>-NN-Name.{jpg,pdf}; languages in out/social/<Language>/<PREFIX>-<Language>-NN-Name.*
set -euo pipefail
ENG="$(cd "$(dirname "$0")" && pwd)"; ASSETS="$ENG/../assets"
W="$(cd "$1" && pwd)"; shift; SPEC="${SPEC:-$W/social.py}"; SPEC="$(cd "$(dirname "$SPEC")" && pwd)/$(basename "$SPEC")"
export PYTHONPATH="$ENG" PYTHONDONTWRITEBYTECODE=1
if [ "${1:-}" = extract ]; then python3 "$ENG/social.py" "$SPEC" extract; exit; fi
B="$W/social-build"; mkdir -p "$B/img"
cp "$ASSETS/style.css" "$B/"; cp -r "$ASSETS/fonts" "$ASSETS/brand" "$B/"
[ -d "$W/img" ] && cp -r "$W"/img/. "$B/img/"
cd "$B"
PREFIX=$(python3 -c "import importlib.util as u;s=u.spec_from_file_location('s','$SPEC');m=u.module_from_spec(s);s.loader.exec_module(m);print(getattr(m,'PREFIX','Social'))")
declare -A LN=([te]=Telugu [hi]=Hindi [kn]=Kannada [ta]=Tamil)
for L in en "$@"; do
  if [ "$L" = en ]; then O="$W/out/social"; P="$PREFIX"; else O="$W/out/social/${LN[$L]}"; P="$PREFIX-${LN[$L]}"; fi
  mkdir -p "$O"; rm -f social_*.html
  python3 "$ENG/social.py" "$SPEC" "$L"
  python3 -c "import json;[print(*x) for x in json.load(open('social_list.json'))]" | while read -r N WD HT; do
    node "$ENG/rposter.js" "social_$N.html" "$O/$P-$N.png" "$O/$P-$N.pdf" "$WD" "$HT"
    python3 -c "from PIL import Image;Image.open('$O/$P-$N.png').convert('RGB').save('$O/$P-$N.jpg',quality=92)"; rm "$O/$P-$N.png"
  done
  echo "Done: $O"
done
