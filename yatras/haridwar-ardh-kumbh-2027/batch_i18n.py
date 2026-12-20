# Translate build/batches.html. python3 batch_i18n.py extract | <lang> ...
import json, sys, os
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/punya-kshetras-brand/engine")
sys.path.insert(0, E)
from bs4 import BeautifulSoup, NavigableString
from i18n import nodes, fontcss, brand_tr, tok_tr
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
if sys.argv[1] == "extract":
    soup = BeautifulSoup(open("batches.html"), "html.parser")
    seen = []
    for t, s in nodes(soup):
        if s not in seen: seen.append(s)
    json.dump(seen, open("../i18n/batch_en.json", "w"), ensure_ascii=False, indent=0); print(len(seen))
else:
    for lang in sys.argv[1:]:
        tr, toks = brand_tr(lang); tr.update(json.load(open(f"../i18n/{lang}.json"))); miss = []
        soup = BeautifulSoup(open("batches.html"), "html.parser")
        for t, s in list(nodes(soup)):
            if not tr.get(s) and tok_tr(s, toks): tr[s] = tok_tr(s, toks)
            if tr.get(s):
                t.replace_with(NavigableString(t[:len(t)-len(t.lstrip())] + tr[s] + t[len(t.rstrip()):]))
            else: miss.append(s)
        soup.html["lang"] = lang
        st = soup.new_tag("style"); st.string = fontcss(lang, ""); soup.head.append(st)
        open(f"batches_{lang}.html", "w").write(str(soup)); print(lang, "missing", miss)
