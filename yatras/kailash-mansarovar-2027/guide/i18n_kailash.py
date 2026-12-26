# Kailash 2027 translations (priced set only): Telugu, Hindi, Kannada, Tamil.
# Reuses the brand engine's text-node translator (engine/i18n.py): layout, images and links stay; only text changes.
# Run with cwd = guide/build after the priced generators have written the English HTML:
#   python3 ../i18n_kailash.py extract        -> ../i18n/en.json
#   python3 ../i18n_kailash.py apply te hi ..  -> <name>_<lang>.html (uses ../i18n/<lang>.json, {english: translation})
import json, os, re, sys, glob
ENG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.claude/skills/punya-kshetras-brand/engine")
sys.path.insert(0, ENG)
import i18n as E
from bs4 import BeautifulSoup, NavigableString

I18N = "../i18n"
GUIDES = sorted(glob.glob("Kailash-Manasa-Sarovar-Yatra-2027-*-Batches.html"))
POSTERS = ["poster_heli.html", "poster_overland.html", "poster_heli_nri.html", "poster_overland_nri.html", "master.html", "gallery.html"] \
    + [f"{p}_{i:02d}.html" for p in ("photo", "heli", "nri") for i in range(1, 11)]
FILES = GUIDES + POSTERS

# Poster fit: Indic text runs wider than English. Shrink any text element that is wider than its box or than the poster.
POSTERFIT = """window.__fit=document.fonts.ready.then(()=>{
 const W=document.querySelector('.po')||document.body, R=W.getBoundingClientRect();
 const fs=e=>parseFloat(getComputedStyle(e).fontSize);
 const txt=e=>[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
 const skip=e=>e.closest('.bar,.top,.tt,.stamp,.seal');
 // 1. footer: one-line phone, shrink the Book Now button until the bar fits
 const bar=W.querySelector('.bar'), bk=W.querySelector('.bar .book');
 if(bar&&bk){let g=0;while(bar.scrollWidth>bar.clientWidth+1&&g++<40&&fs(bk)>12)bk.style.fontSize=(fs(bk)-1)+'px';}
 // 2. scale body text down until nothing runs under the footer bar or out of its box
 const els=[...W.querySelectorAll('*')].filter(e=>txt(e)&&!skip(e)), base=els.map(fs);
 const top=bar?bar.getBoundingClientRect().top:R.bottom;
 const boxes=[...W.querySelectorAll('.main,.bt,.cols,.box,.card,.grid')];
 const over=()=>els.some(e=>{const r=e.getBoundingClientRect();return r.height>0&&r.bottom>top-2&&!e.closest('.bar');})||boxes.some(b=>b.scrollHeight>b.clientHeight+2&&getComputedStyle(b).overflow!=='visible')||[...W.querySelectorAll('.main')].some(b=>b.scrollHeight>b.clientHeight+2);
 let f=1;while(over()&&f>0.72){f-=0.02;els.forEach((e,i)=>e.style.fontSize=(base[i]*f)+'px');}
 // 2b. headlines must not run under the round Premium stamp
 const sp=W.querySelector('.pstamp');
 if(sp){const s=sp.getBoundingClientRect(), hit=e=>{const g=document.createRange();g.selectNodeContents(e);return [...g.getClientRects()].some(r=>r.right>s.left-6&&r.left<s.right&&r.bottom>s.top&&r.top<s.bottom);};
  for(const e of [...W.querySelectorAll('*')].filter(e=>txt(e)&&!e.closest('.pstamp,.top,.bar'))){const b=fs(e);let k=0;while(hit(e)&&k++<60&&fs(e)>b*0.6)e.style.fontSize=(fs(e)-1)+'px';}}
 // 3. any single line still wider than its box
 const bad=e=>{const g=document.createRange();g.selectNodeContents(e);const r=g.getBoundingClientRect();return e.scrollWidth>e.clientWidth+1||r.left<R.left+4||r.right>R.right-4;};
 for(const e of [...W.querySelectorAll('*')].filter(txt)){let k=0;while(bad(e)&&k++<40&&fs(e)>10)e.style.fontSize=(fs(e)-1)+'px';}
});"""
# Guide: engine zoom-fit for the content pages, plus the cover, whose blocks are absolutely placed:
# keep the phone on one line, shrink the Book button to fit the footer, and shrink the lower blocks until none overlap.
COVERFIT = """window.__fit=(window.__fit||document.fonts.ready).then(()=>{const c=document.querySelector('.page.cover');if(!c)return;
 const fs=e=>parseFloat(getComputedStyle(e).fontSize), R=e=>e.getBoundingClientRect();
 const one=e=>{if(!e)return;e.style.whiteSpace='nowrap';let k=0;while(e.scrollWidth>e.clientWidth+1&&k++<80&&fs(e)>6)e.style.fontSize=(fs(e)-0.25)+'px';};
 // the two strips above the footer stay on one line each, so they never overlap
 one(c.querySelector('.cv-incl')); one(c.querySelector('.cv-early'));
 // footer: everything inside the white pill, phone on one line
 const ft=c.querySelector('.cv-foot'); if(!ft)return;
 const ph=ft.querySelector('.phn'),bk=ft.querySelector('.book'),wb=ft.querySelector('.web');
 [ph,bk,wb].forEach(e=>e&&(e.style.whiteSpace='nowrap'));
 const out=()=>{const f=R(ft);return ft.scrollWidth>ft.clientWidth+1||[...ft.children].some(x=>{const r=R(x);return r.right>f.right-2||r.left<f.left+2||r.bottom>f.bottom||r.top<f.top;});};
 let g=0;while(out()&&g++<120){for(const e of [bk,wb,ph,...(wb?wb.querySelectorAll('*'):[])]){if(e&&fs(e)>7)e.style.fontSize=(fs(e)*0.97)+'px';}}
});"""
# Indic glyphs are larger and taller than Latin at the same size: on posters render them a little smaller,
# give script titles room, and keep the phone number on one line.
POSTERCSS = ".cv-title h1{line-height:1.25 !important}h1{line-height:1.25 !important}.t2{margin-top:0 !important;line-height:1.35 !important}.ph{white-space:nowrap}"


def fontcss(lang, poster):
    css = E.fontcss(lang, "")
    return css.replace("format('woff2');", "format('woff2');size-adjust:90%;") + POSTERCSS if poster else css


def extract():
    seen = {}
    for f in FILES:
        soup = BeautifulSoup(open(f), "html.parser")
        for t, s in E.nodes(soup):
            seen.setdefault(s, f)
    os.makedirs(I18N, exist_ok=True)
    json.dump(list(seen), open(f"{I18N}/en.json", "w"), ensure_ascii=False, indent=0)
    print(len(seen), "strings", sum(len(s.split()) for s in seen), "words")


def apply(lang):
    tr, toks = E.brand_tr(lang)
    tr.update(json.load(open(f"{I18N}/{lang}.json")))
    missing = set()
    for f in FILES:
        soup = BeautifulSoup(open(f), "html.parser")
        for t, s in list(E.nodes(soup)):
            v = tr.get(s) or E.tok_tr(s, toks)
            if v:
                lead = t[:len(t) - len(t.lstrip())]; trail = t[len(t.rstrip()):]
                t.replace_with(NavigableString(lead + v + trail))
            else:
                missing.add(s)
        # sentences holding the email address are skipped by E.nodes (it treats them as links): translate whole-sentence matches
        for t in soup.find_all(string=True):
            if t.parent.name not in ("style", "script") and t.strip() in tr and t.strip() != tr[t.strip()]:
                t.replace_with(NavigableString(t.replace(t.strip(), tr[t.strip()])))
        if soup.html: soup.html["lang"] = lang
        st = soup.new_tag("style"); poster = not soup.select(".page .body")
        st.string = fontcss(lang, poster); soup.head.append(st)
        sc = soup.new_tag("script")
        sc.string = POSTERFIT if poster else E.ZOOMFIT + "\n" + COVERFIT
        soup.body.append(sc)
        open(f.replace(".html", f"_{lang}.html"), "w").write(str(soup))
    print(lang, "missing", len(missing))
    if missing:
        json.dump(sorted(missing), open(f"{I18N}/missing_{lang}.json", "w"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    if sys.argv[1] == "extract": extract()
    else:
        for l in sys.argv[2:]: apply(l)
