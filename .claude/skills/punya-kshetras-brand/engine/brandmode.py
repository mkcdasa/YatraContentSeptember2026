# Optional per-package look, applied to the generated HTML (run by build.sh in <workdir>/build).
#   pk["logos"] = "iskcon"   -> only the "Srila Prabhupada's ISKCON" logo (no HKGT / Punya Kshetras logos, no "Banjara Hills")
#   pk["theme"] = "ganga" or {old_hex: new_hex, ...}  -> recolour the brand palette
import re, sys
from bs4 import BeautifulSoup
from common import load_pkg
import brand

THEMES = {
 # deep river blue / teal with vermilion, marigold and saffron gold
 "ganga": {"3A1452": "0B4F6C", "5B1F7E": "0F7C8C", "2A0D3D": "062A3D", "E8445A": "E4572E", "F28C28": "FFA62B",
           "E7B24A": "F4C430", "F6D58B": "FFE08A", "6E6077": "4F6B75", "EADFCB": "D9ECEC", "2A2131": "1C2B33",
           "rgba(42,13,61": "rgba(6,42,61", "rgba(58,20,82": "rgba(11,79,108", "rgba(30,8,45": "rgba(4,30,44",
           "rgba(246,213,139": "rgba(255,224,138", "9b2047": "0B4F6C"},
}

def recolour(text, theme):
    m = THEMES[theme] if isinstance(theme, str) else theme
    for a, b in m.items():
        if a.startswith("rgba"):
            text = text.replace(a, b)
        else:
            text = re.sub("#" + a, "#" + b, text, flags=re.I)
    return text

def iskcon_only(html, size, pk={}):
    soup = BeautifulSoup(html, "html.parser")
    for sp in soup.select("span.isk span span"):
        if sp.get_text(strip=True).upper() == "BANJARA HILLS": sp.decompose()
    for img in soup.find_all("img", src=re.compile(r"brand/(hkgt_logo|hkgt_logo_white|pk_logo|seal)\.png")):
        box = img.parent if img.parent.name == "div" and len(img.parent.find_all(True)) == 1 else img
        row = box.parent
        if row.select_one("span.isk"):
            box.decompose()                      # this row already has the ISKCON logo
        else:                                    # put the ISKCON logo in place of the first logo of the row
            new = BeautifulSoup(brand.iskcon_global(size) if pk.get("center_logo") == "iskcon_global" else brand.iskcon_logo(size, place=False), "html.parser")
            if box is img: img.replace_with(new)
            else: img.replace_with(new)
    if soup.head:
        st = soup.new_tag("style"); st.string = ".cv-top,.po .top,.top .logos{justify-content:center!important;gap:0!important}"; soup.head.append(st)
    return str(soup)

SIZES = {"brochure.html": "11mm", "poster.html": 80, "itinerary.html": "13mm"}
if __name__ == "__main__":
    pk = load_pkg(sys.argv[1])
    files = list(SIZES) + ["style.css"]
    for f in files:
        try: t = open(f).read()
        except FileNotFoundError: continue
        if pk.get("logos") == "iskcon" and f.endswith(".html"): t = iskcon_only(t, SIZES[f], pk)
        if pk.get("theme"): t = recolour(t, pk["theme"])
        open(f, "w").write(t)
