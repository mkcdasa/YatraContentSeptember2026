# Kailash Manasa Sarovar 2027 batch poster (1080x1350, WhatsApp / Instagram), no package price.
# Usage (cwd = guide/build): python3 ../make_poster.py heli|overland|heli_nri|overland_nri  -> poster_<v>.html
import sys, os, datetime as D, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.claude/skills/punya-kshetras-brand/engine"))
import brand
from brand import CONTACT, PHONE_SVG, HELI as HELI_SVG
from content import HELI, OVERLAND
E = html.escape
V = sys.argv[1]; NRIV = V.endswith("_nri")
P = {"heli": HELI, "overland": OVERLAND}[V.replace("_nri", "")]
B = [D.date(2027, int(x[:2]), int(x[3:])) for x in (P["nri"] if NRIV else P["batches"]).split()]
MON = {5: "#E65100", 6: "#C2185B", 7: "#6A1B9A", 8: "#00838F", 9: "#2E7D32"}
chips = "".join(
    f'<div class="ch" style="background:{MON[b.month]}"><b>{b:%d %b}</b><span>to {b + D.timedelta(P["days"] - 1):%d %b}</span></div>' for b in B)
legend = "".join(f'<span><i style="background:{MON[m]}"></i>{D.date(2027, m, 1):%B}</span>' for m in sorted({b.month for b in B}))
HL = {"heli": ["Shortest route · helicopter to Hilsa", "Mansarovar snan &amp; Rudrabhishekam", "3-day Kailash parikrama", "Goodies kit with jacket &amp; oxygen"],
      "overland": ["Pashupatinath Rudrabhishekam, Kathmandu", "Mansarovar snan &amp; Rudrabhishekam", "3-day Kailash parikrama", "Goodies kit with jacket &amp; oxygen"]}[P["key"]]
HLC = ["#FF6F00", "#0277BD", "#6A1B9A", "#2E7D32"]
hl = "".join(f'<div style="background:{c}">{t}</div>' for t, c in zip(HL, HLC))
cols = 5 if len(B) > 16 else (4 if len(B) > 6 else 3)
big = len(B) <= 8
css = open("style.css").read() + f"""
html,body{{background:#000;margin:0}}
.po{{width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:Poppins;background:linear-gradient(180deg,#2A0D3D 0%,#3A1452 55%,#1A0A2E 100%)}}
.bg{{position:absolute;left:0;right:0;top:0;height:640px}}.bg img{{width:100%;height:100%;object-fit:cover;object-position:{P['hero_pos']}}}
.sh{{position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(180deg,rgba(42,13,61,.8) 0%,rgba(42,13,61,.15) 32%,rgba(42,13,61,.2) 55%,#2A0D3D 100%)}}
.top{{position:absolute;top:26px;left:36px;right:36px;display:flex;justify-content:space-between;align-items:center}}
.lg{{background:#fff;border-radius:16px;padding:10px 16px}}.lg img{{height:70px;display:block}}
.seal{{height:92px;border-radius:50%;box-shadow:0 0 0 5px #fff}}
.tt{{position:absolute;top:140px;left:0;right:0;text-align:center;text-shadow:0 4px 18px rgba(0,0,0,.6)}}
.kick{{display:inline-flex;align-items:center;gap:12px;font-family:Montserrat;font-weight:800;letter-spacing:3px;text-transform:uppercase;font-size:24px;background:linear-gradient(90deg,#00ACC1,#0277BD);border-radius:40px;padding:8px 26px;text-shadow:none}}
.kick svg{{width:44px;height:28px;fill:#fff}}
.nri{{display:inline-block;margin-left:10px;background:linear-gradient(90deg,#E91E63,#FF6F00);border-radius:40px;padding:8px 22px;font-family:Montserrat;font-weight:800;font-size:24px;letter-spacing:2px;text-shadow:none;vertical-align:middle}}
h1{{font-size:110px;line-height:1;margin:6px 0 0;font-weight:800}}
.t2{{font-family:'Great Vibes';font-size:80px;color:#FFD54F;margin-top:-12px}}
.with{{display:inline-block;margin-top:4px;background:linear-gradient(90deg,#F6D58B,#FFB300);color:#2A0D3D;border-radius:40px;padding:8px 28px;font-family:Montserrat;font-weight:800;font-size:22px;text-shadow:none}}
.main{{position:absolute;top:455px;left:40px;right:40px;bottom:132px;display:flex;flex-direction:column;justify-content:space-evenly;align-items:center}}
.dur{{text-align:center}}.dur b{{display:inline-block;background:linear-gradient(90deg,#E91E63,#FF6F00);border-radius:40px;padding:10px 34px;font-family:Montserrat;font-weight:800;font-size:32px}}
.dur div{{font-family:'Playfair Display';color:#FFD54F;font-size:23px;margin-top:8px}}
.bt{{width:100%;background:rgba(255,255,255,.08);border:2px solid rgba(255,213,79,.45);border-radius:26px;padding:16px 20px 14px}}
.bt h2{{margin:0 0 12px;text-align:center;font-family:Montserrat;font-weight:800;font-size:28px;letter-spacing:2px;text-transform:uppercase;color:#FFD54F}}
.grid{{display:grid;grid-template-columns:repeat({cols},1fr);gap:10px}}
.ch{{border-radius:14px;padding:{"14px 6px" if big else "8px 6px"};text-align:center;box-shadow:0 3px 8px rgba(0,0,0,.3)}}
.ch b{{display:block;font-family:Montserrat;font-weight:800;font-size:{"34px" if big else "27px"};line-height:1.1}}
.ch span{{font-size:{"19px" if big else "16px"};opacity:.92}}
.lgd{{margin-top:10px;text-align:center;font-size:16px;font-family:Montserrat;font-weight:600}}.lgd span{{margin:0 10px}}
.lgd i{{display:inline-block;width:14px;height:14px;border-radius:4px;margin-right:6px;vertical-align:-1px}}
.hl{{width:100%;display:grid;grid-template-columns:repeat(4,1fr);gap:10px}}
.hl div{{border-radius:16px;padding:12px 10px;text-align:center;font-family:Montserrat;font-weight:700;font-size:18px;line-height:1.2;display:flex;align-items:center;justify-content:center;min-height:64px}}
.seat{{font-family:Montserrat;font-weight:800;font-size:26px;color:#2A0D3D;background:linear-gradient(90deg,#FFD54F,#FFB300);border-radius:40px;padding:10px 34px}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:116px;background:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 36px}}
.book{{background:linear-gradient(90deg,#E91E63,#FF6F00);color:#fff;border-radius:40px;padding:14px 26px;font-family:Montserrat;font-weight:800;font-size:26px;white-space:nowrap}}
.ph{{font-family:Montserrat;font-weight:800;font-size:52px;color:#3A1452;display:flex;align-items:center;gap:14px}}
.web{{text-align:right;color:#3A1452;font-family:Montserrat;font-weight:600;font-size:19px;line-height:1.45}}
"""
mode = "By Helicopter" if P["key"] == "heli" else "Overland by Road"
open(f"poster_{V}.html", "w").write(f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="po">
<div class="bg"><img src="img/{P['hero']}.jpg"></div><div class="sh"></div>
<div class="top"><div class="lg"><img src="brand/hkgt_logo.png"></div><img class="seal" src="brand/seal.png"><div class="lg"><img src="brand/pk_logo.png"></div></div>
<div class="tt"><div><span class="kick">{HELI_SVG if P["key"]=="heli" else ""}{mode} · 2027</span>{'<span class="nri">NRI Batches</span>' if NRIV else ""}</div>
<h1>Kailash</h1><div class="t2">Manasa Sarovar Yatra</div><div class="with">{E(brand.WITH_LINE)}</div></div>
<div class="main">
<div class="dur"><b>{E(P["duration"])}</b><div>{E(P["route"])}</div></div>
<div class="bt"><h2>{"All " + str(len(B)) + (" NRI" if NRIV else "") + " batches"} · May – Sept 2027</h2><div class="grid">{chips}</div><div class="lgd">{legend}</div></div>
<div class="hl">{hl}</div>
<div class="seat">Limited seats · Call for package details</div>
</div>
<div class="bar"><span class="book">{E(brand.CTA)}</span><span class="ph">{PHONE_SVG.format(w="46",c="#3A1452",s="")}{CONTACT["phone"]}</span><span class="web">{CONTACT["web1"]}<br>{CONTACT["web2"]}<br>{CONTACT["social"]}</span></div>
</div></body></html>''')
print("wrote", f"poster_{V}.html", len(B), "batches")
