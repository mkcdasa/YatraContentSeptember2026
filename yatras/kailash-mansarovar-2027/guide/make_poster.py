# Kailash Manasa Sarovar 2027 batch poster (1080x1350, WhatsApp / Instagram).
# Usage (cwd = guide/build): python3 ../make_poster.py heli|overland|heli_nri|overland_nri [np]  -> poster_<v>.html
# np = no package price ("Limited seats · Call for package details").
import sys, os, datetime as D, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.claude/skills/punya-kshetras-brand/engine"))
import brand
from brand import CONTACT, PHONE_SVG, HELI as HELI_SVG
from content import HELI, OVERLAND, PRICES, FULL_MOON_EXTRA, HOLIDAYS, EARLY, EMAIL
E = html.escape
V = sys.argv[1]; NRIV = V.endswith("_nri"); NP = len(sys.argv) > 2 and sys.argv[2] == "np"; HELIB = V.startswith("heli")
P = {"heli": HELI, "overland": OVERLAND}[V.replace("_nri", "")]
dt = lambda x: D.date(2027, int(x[:2]), int(x[3:]))
B = [dt(x) for x in (P["nri"] if NRIV else P["batches"]).split()]
FULL = {dt(x) for x in P["full"].split()}
HOL = {D.date.fromisoformat(k): v for k, v in HOLIDAYS.items()}
MOON = '<svg class="mn" viewBox="0 0 10 10"><circle cx="5" cy="5" r="4.2"/></svg>'
MON = {5: "#E65100", 6: "#C2185B", 7: "#6A1B9A", 8: "#00838F", 9: "#2E7D32"}

def off(b):
    days = [b + D.timedelta(i) for i in range(P["days"])]
    wk = sum(d.weekday() >= 5 for d in days); h = sum(d in HOL for d in days)
    return f"{wk} Sat/Sun" + (f" · {h} holiday{'s' if h > 1 else ''}" if h else "")

def chip(b):
    e = b + D.timedelta(P["days"] - 1)
    st = "" if b in FULL else f' style="background:{MON[b.month]}"'
    return (f'<div class="ch{" fm" if b in FULL else ""}"{st}>{MOON if b in FULL else ""}<b>{b:%a %d %b}</b>'
            f'<span>to {e:%a %d %b}</span><small>{off(b)}</small></div>')
chips = "".join(chip(b) for b in B)
months = sorted({b.month for b in B})
legend = "".join(f'<span><i style="background:{MON[m]}"></i>{D.date(2027, m, 1):%B}</span>' for m in months) + \
    f'<span class="fml"><i class="fmi"></i>Full-moon batch{"" if NP else " +" + FULL_MOON_EXTRA}</span>'
lo, hi = B[0], B[-1] + D.timedelta(P["days"] - 1)
holl = " · ".join(f"{v} {k:%a %d %b}" for k, v in HOL.items() if lo <= k <= hi)
PR = PRICES[V]
if NP:
    seat = '<div class="seat">Limited seats · Call for package details</div>'
else:
    tax = PR[0][2]
    if len(PR) == 1:
        seat = f'<div class="pr"><b>{PR[0][1]}</b><span>{tax} · per person<br>{E(PR[0][0].split(" · ")[1])}</span></div>'
    elif HELIB:
        seat = f'<div class="pr"><b>{PR[0][1]}</b><span>Ex Lucknow</span><b>{PR[1][1]}</b><span>Ex Kathmandu<br>{tax}</span></div>'
    else:
        seat = ('<div class="pr grp">' + "".join(f'<div><span>{E(a.split(" · ")[-1])}</span><b>{b}</b></div>' for a, b, c in PR) +
                f'</div><div class="pnote">NRI group rates per person · ex Kathmandu · min. 4 yatris · {tax}</div>')
TRUSTL = ("One of the toughest yatras in the Himalayas – you need a very trusted partner. "
          "Srila Prabhupada's ISKCON Global (International Society for Krishna Consciousness): many decades of legacy, " + brand.YATRIS + ".")
BUFL = ("Day 11 = complimentary buffer day · Ayodhya darshan" + (" / Kathmandu temples (ex KTM)" if NRIV else "") + " if we return on time") if HELIB else \
       "5-star hotel in Kathmandu · 2 nights onward + 1 night on return"
HL = {"heli": ["🛕 Special puja &amp; archana at Bageshwari Shakti Peeth", "🔱 Rudrabhishekam &amp; 🌊 holy bath at Kailash Manasarovar",
               "🏨 5-star hotels in Lucknow &amp; Nepalgunj", "🎶 Satsang, katha, bhajans, Vedic games &amp; prizes"],
      "overland": ["🛕 Special Rudrabhishekam &amp; Rudra Homa at Pashupatinath", "🔱 Rudrabhishekam &amp; 🌊 holy bath at Kailash Manasarovar",
                   "🏨 5-star in Kathmandu · twin-sharing hotels in Tibet", "🎶 Satsang, katha, bhajans, Vedic games &amp; prizes"]}[P["key"]]
HLC = ["#FF6F00", "#0277BD", "#6A1B9A", "#2E7D32"]
hl = "".join(f'<div style="background:{c}">{t}</div>' for t, c in zip(HL, HLC))
cols = 6 if len(B) > 20 else (5 if len(B) > 8 else 4)
small = cols >= 5
css = open("style.css").read() + f"""
html,body{{background:#000;margin:0}}
.po{{width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:Poppins;background:linear-gradient(180deg,#2A0D3D 0%,#3A1452 55%,#1A0A2E 100%)}}
.bg{{position:absolute;left:0;right:0;top:0;height:520px}}.bg img{{width:100%;height:100%;object-fit:cover;object-position:{P['hero_pos']}}}
.sh{{position:absolute;left:0;right:0;top:0;height:520px;background:linear-gradient(180deg,rgba(42,13,61,.8) 0%,rgba(42,13,61,.15) 32%,rgba(42,13,61,.25) 60%,#2A0D3D 100%)}}
.top{{position:absolute;top:22px;left:32px;right:32px;display:flex;justify-content:space-between;align-items:center}}
.lg{{background:#fff;border-radius:16px;padding:9px 14px}}.lg img{{height:62px;display:block}}.lg.ig img{{height:70px}}
.tt{{position:absolute;top:118px;left:0;right:0;text-align:center;text-shadow:0 4px 18px rgba(0,0,0,.6)}}
.kick{{display:inline-flex;align-items:center;gap:12px;font-family:Montserrat;font-weight:800;letter-spacing:3px;text-transform:uppercase;font-size:22px;background:linear-gradient(90deg,#00ACC1,#0277BD);border-radius:40px;padding:7px 24px;text-shadow:none}}
.kick svg{{width:40px;height:26px;fill:#fff}}
.nri{{display:inline-block;margin-left:10px;background:linear-gradient(90deg,#E91E63,#FF6F00);border-radius:40px;padding:7px 20px;font-family:Montserrat;font-weight:800;font-size:22px;letter-spacing:2px;text-shadow:none;vertical-align:middle}}
h1{{font-size:86px;line-height:1;margin:4px 0 0;font-weight:800}}
.t2{{font-family:'Great Vibes';font-size:66px;color:#FFD54F;margin-top:-10px}}
.with{{display:inline-block;margin-top:2px;background:linear-gradient(90deg,#F6D58B,#FFB300);color:#2A0D3D;border-radius:40px;padding:6px 24px;font-family:Montserrat;font-weight:800;font-size:19px;text-shadow:none}}
.main{{position:absolute;top:392px;left:34px;right:34px;bottom:126px;display:flex;flex-direction:column;justify-content:space-between;align-items:center}}
.dur{{text-align:center}}.dur b{{display:inline-block;background:linear-gradient(90deg,#E91E63,#FF6F00);border-radius:40px;padding:7px 30px;font-family:Montserrat;font-weight:800;font-size:28px}}
.dur div{{font-family:'Playfair Display';color:#FFD54F;font-size:20px;margin-top:5px}}
.dur .bufl{{font-family:Montserrat;font-weight:700;font-size:16px;color:#B9F6CA;margin-top:3px}}
.trust{{width:100%;box-sizing:border-box;text-align:center;font-family:Montserrat;font-weight:700;font-size:17px;line-height:1.3;color:#2A0D3D;background:linear-gradient(90deg,#FFE082,#FFD54F,#FFB300);border-radius:16px;padding:8px 16px}}
.bt{{width:100%;box-sizing:border-box;background:rgba(255,255,255,.08);border:2px solid rgba(255,213,79,.45);border-radius:22px;padding:12px 14px 10px}}
.bt h2{{margin:0 0 10px;text-align:center;font-family:Montserrat;font-weight:800;font-size:24px;letter-spacing:2px;text-transform:uppercase;color:#FFD54F}}
.grid{{display:grid;grid-template-columns:repeat({cols},1fr);gap:9px 8px}}
.ch{{position:relative;border-radius:12px;padding:{"5px 3px 4px" if small else "5px 5px 4px"};text-align:center;box-shadow:0 3px 8px rgba(0,0,0,.3)}}
.ch b{{display:block;font-family:Montserrat;font-weight:800;font-size:{"19px" if cols == 6 else ("21px" if small else "22px")};line-height:1.12}}
.ch span{{display:block;font-size:{"13px" if small else "14px"};opacity:.95}}
.ch small{{display:block;font-size:{"11px" if small else "12.5px"};font-weight:600;color:#FFF3B0;margin-top:1px}}
.ch.fm{{background:linear-gradient(135deg,#FFF3B0,#FFD54F 55%,#FFB300);color:#1A0B3A;box-shadow:0 0 0 3px #fff,0 0 14px 3px rgba(255,213,79,.8)}}
.ch.fm small{{color:#4A148C}}
.ch .mn{{position:absolute;top:-10px;right:-8px;width:24px;height:24px}}
svg.mn{{fill:#FFFDE7;stroke:#F57F17;stroke-width:.8;filter:drop-shadow(0 0 4px #FFD54F)}}
.lgd{{margin-top:8px;text-align:center;font-size:14px;white-space:nowrap;font-family:Montserrat;font-weight:600}}.lgd span{{margin:0 7px}}
.lgd i{{display:inline-block;width:13px;height:13px;border-radius:4px;margin-right:5px;vertical-align:-1px}}
.lgd i.fmi{{background:linear-gradient(135deg,#FFF3B0,#FFB300);box-shadow:0 0 0 2px #fff}}
.hol{{text-align:center;font-size:12px;margin-top:4px;color:#E1BEE7}}
.hl{{width:100%;display:grid;grid-template-columns:repeat(4,1fr);gap:8px}}
.hl div{{border-radius:14px;padding:8px 8px;text-align:center;font-family:Montserrat;font-weight:700;font-size:15.5px;line-height:1.2;display:flex;align-items:center;justify-content:center;min-height:46px}}
.seat{{font-family:Montserrat;font-weight:800;font-size:24px;color:#2A0D3D;background:linear-gradient(90deg,#FFD54F,#FFB300);border-radius:40px;padding:8px 30px}}
.pr{{display:flex;align-items:center;gap:12px;background:rgba(0,0,0,.25);border:2px solid #FFD54F;border-radius:20px;padding:6px 22px}}
.pr b{{font-family:'Playfair Display';font-size:40px;color:#FFD54F;line-height:1}}.pr span{{font-family:Montserrat;font-weight:600;font-size:15px;line-height:1.25}}
.pr.grp{{gap:8px;padding:6px 10px}}.pr.grp div{{text-align:center;background:rgba(255,255,255,.1);border-radius:12px;padding:4px 10px}}.pr.grp b{{font-size:28px;display:block}}.pr.grp span{{font-size:13px}}
.pnote{{font-family:Montserrat;font-weight:600;font-size:14px;color:#FFE082}}
.care{{font-family:Montserrat;font-weight:700;font-size:15px;color:#2A0D3D;background:#fff;border-radius:14px;padding:5px 14px;text-align:center}}
.prem{{display:inline-block;margin-left:8px;background:linear-gradient(90deg,#FFF3B0,#FFD54F,#FFB300);color:#4A148C;border-radius:40px;padding:6px 20px;font-family:Montserrat;font-weight:800;font-size:18px;letter-spacing:2px;text-transform:uppercase;text-shadow:none;box-shadow:0 0 0 3px #fff}}
.grp{{font-family:Montserrat;font-weight:800;font-size:15px;color:#fff;background:linear-gradient(90deg,#AD1457,#E65100);border-radius:14px;padding:5px 14px;text-align:center}}
.eb{{font-family:Montserrat;font-weight:800;font-size:17px;color:#2A0D3D;background:linear-gradient(90deg,#B9F6CA,#69F0AE);border-radius:30px;padding:5px 20px}}
.comp{{width:100%;box-sizing:border-box;text-align:center;font-family:Montserrat;font-weight:600;font-size:17px;line-height:1.3;color:#fff;background:linear-gradient(90deg,#00897B,#2E7D32);border-radius:16px;padding:7px 14px;box-shadow:0 0 0 2px #B9F6CA}}
.comp b{{color:#FFF59D}}
.incl{{font-family:Montserrat;font-weight:600;font-size:19px;color:#1A0B3A;background:#fff;border-radius:30px;padding:6px 22px;box-shadow:0 0 0 3px #69F0AE}}.incl b{{color:#C2185B}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:112px;background:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 30px}}
.book{{background:linear-gradient(90deg,#E91E63,#FF6F00);color:#fff;border-radius:40px;padding:12px 22px;font-family:Montserrat;font-weight:800;font-size:23px;white-space:nowrap}}
.ph{{font-family:Montserrat;font-weight:800;font-size:42px;color:#3A1452;display:flex;align-items:center;gap:12px}}
.web{{text-align:right;color:#3A1452;font-family:Montserrat;font-weight:600;font-size:15px;line-height:1.35;white-space:nowrap}}
.web b{{display:inline-block;color:#fff;background:linear-gradient(90deg,#00838F,#0277BD);border-radius:8px;padding:2px 10px;font-size:18px;margin-bottom:3px}}
"""
mode = "By Helicopter" if P["key"] == "heli" else "Overland by Road"
open(f"poster_{V}.html", "w").write(f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="po">
<div class="bg"><img src="img/{P['hero']}.jpg"></div><div class="sh"></div>
<div class="top"><div class="lg"><img src="brand/hkgt_logo.png"></div><div class="lg ig"><img src="img/iskcon_global.png"></div><div class="lg"><img src="brand/pk_logo.png"></div></div>
<div class="tt"><div><span class="kick">{HELI_SVG if P["key"]=="heli" else ""}{mode} · 2027</span>{'<span class="nri">NRI Batches</span>' if NRIV else ""}</div>
<h1>Kailash</h1><div class="t2">Manasa Sarovar Yatra</div><div class="with">{E(brand.WITH_LINE)}</div></div>
{brand.stamp("Premium Package", "5-Star", "font-size:15px;right:34px;top:268px", "★★★★★")}
<div class="main">
<div class="dur"><b>{E(P["duration"])}</b><div>{E(P["route"])}</div>{"" if HELIB else f'<div class="bufl">{BUFL}</div>'}</div>
{f'<div class="comp">🎁 <b>1 extra day COMPLIMENTARY</b> – stay, food &amp; travel · 🛕 <b>Ayodhya temple darshan complimentary</b>{" (NRIs ex KTM: Kathmandu temples)" if NRIV else ""}</div>' if HELIB else ""}
<div class="trust">{TRUSTL}</div>
<div class="bt"><h2>{"All " + str(len(B)) + (" NRI" if NRIV else "") + " batches"} · May – Sept 2027</h2><div class="grid">{chips}</div><div class="lgd">{legend}</div>
<div class="hol">Govt holidays: {holl}</div></div>
<div class="hl">{hl}</div>
<div class="incl">✅ Price includes <b>Chinese visa</b>, <b>Kailash permit charges</b> &amp; <b>travel insurance</b></div>
{seat}
<div class="care">🩺 {E(brand.CARE_SHORT)}</div>
<div class="grp">👥 {E(brand.GROUP_BATCH)} · 🧓 Senior-citizen friendly</div>
<div class="eb">★ {E(EARLY)}</div>
</div>
<div class="bar"><span class="book">{E(brand.CTA)}</span><span class="ph">{PHONE_SVG.format(w="40",c="#3A1452",s="")}{CONTACT["phone"]}</span><span class="web"><b>✉&nbsp;{EMAIL}</b><br>{CONTACT["web1"]}<br>{CONTACT["social"]}</span></div>
</div></body></html>''')
print("wrote", f"poster_{V}.html", len(B), "batches")
