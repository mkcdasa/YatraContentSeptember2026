# Kailash Manasa Sarovar 2027 – ONE master poster with every batch, date and price (helicopter + overland, Indian + NRI).
# Usage (cwd = guide/build): python3 ../make_master.py  -> master.html  (render at 1240 x 1754, A4 ratio)
import sys, os, datetime as D, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.claude/skills/punya-kshetras-brand/engine"))
import brand
from brand import CONTACT, PHONE_SVG, HELI as HELI_SVG
from content import HELI, OVERLAND, PRICES, FULL_MOON_EXTRA, ADDONS_TIBET, ADDONS_NEPAL, HOLIDAYS, EARLY, EMAIL
E = html.escape
d = lambda x: D.date(2027, int(x[:2]), int(x[3:]))
MON = {5: "#E65100", 6: "#C2185B", 7: "#6A1B9A", 8: "#00838F", 9: "#2E7D32"}
HOL = {D.date.fromisoformat(k): v for k, v in HOLIDAYS.items()}
MOON = '<svg class="mn" viewBox="0 0 10 10"><circle cx="5" cy="5" r="4.2"/></svg>'

def chips(P):
    full = {d(x) for x in P["full"].split()}; nri = {d(x) for x in P["nri"].split()}
    out = []
    for i, b in enumerate([d(x) for x in P["batches"].split()], 1):
        e = b + D.timedelta(P["days"] - 1)
        days = [b + D.timedelta(k) for k in range(P["days"])]
        wk = sum(x.weekday() >= 5 for x in days); h = sum(x in HOL for x in days)
        off = f"{wk} Sat/Sun" + (f" · {h} hol." if h else "")
        st = "" if b in full else f' style="background:{MON[b.month]}"'
        out.append(f'<div class="ch{" fm" if b in full else ""}"{st}>{MOON if b in full else ""}'
                   f'<i>{i}</i><em>{b:%a}</em><b>{b:%d %b}</b><span>to {e:%a %d %b}</span><small>{off}</small>{"<u>NRI</u>" if b in nri else ""}</div>')
    return "".join(out)

def ptab(k):
    r = "".join(f'<tr><td>{E(a.split(" · ")[-1])}</td><td class="a">{b}</td></tr>' for a, b, c in PRICES[k])
    return r

heli_card = f'''<div class="card heli"><div class="ch1"><span class="kick">{HELI_SVG} By Helicopter</span><span class="dur">{E(HELI["duration"])}</span></div>
<div class="rt">{E(HELI["route"])}</div>
<div class="prices"><div class="pb in"><h4>Indian yatris</h4><table>{ptab("heli")}</table><p>+ 5% GST + 2% TCS · per person</p></div>
<div class="pb nr"><h4>NRI yatris</h4><table>{ptab("heli_nri")}</table><p>+ 5% GST · No TCS · per person</p></div></div>
<div class="buf pj">Special puja, sankalpa &amp; archana at <b>Bageshwari Shakti Peeth, Nepalgunj</b></div>
<div class="buf"><b>Day 11 = complimentary buffer day</b> (stay, food &amp; travel free). Used for the return if weather delays the helicopter / flights; if we return on time – Ayodhya temple darshan (NRIs ex Kathmandu: Kathmandu temples). <b>Book your return for Day 12.</b></div>
<h3>All {len(HELI["batches"].split())} batches · start → end date</h3><div class="grid">{chips(HELI)}</div></div>'''

over_card = f'''<div class="card over"><div class="ch1"><span class="kick">Overland by Road</span><span class="dur">{E(OVERLAND["duration"])}</span></div>
<div class="rt">{E(OVERLAND["route"])}</div>
<div class="prices"><div class="pb in"><h4>Indian yatris</h4><table>{ptab("overland")}</table><p>+ 5% GST + 2% TCS · per person</p></div>
<div class="pb nr"><h4>NRI yatris · ex Kathmandu</h4><table class="sm">{ptab("overland_nri")}</table><p>Per person · min. 4 yatris · + 5% GST · No TCS</p></div></div>
<h3>All {len(OVERLAND["batches"].split())} batches · start → end date</h3><div class="grid">{chips(OVERLAND)}</div>
<div class="buf ov"><b>Overland highlights:</b> 5-star hotel in Kathmandu · 2 nights onward + 1 night on return · special Rudrabhishekam &amp; Rudra Homa at Pashupatinath · special puja, sankalpa &amp; archana at every temple · gradual acclimatisation via Nyalam and Saga.</div>
<div class="eb">★ {E(EARLY)}</div></div>'''

addt = "".join(f'<tr><td><b>{E(a)}</b>{"<br><small>complete 3 days · owner carries your luggage bag</small>" if a.startswith("Pony") else ""}</td><td>{c + " Yuan" if c != "—" else "—"}</td><td>≈ ₹{x}</td></tr>' for a, b, c, x in ADDONS_TIBET)
addn = " · ".join(E(a) for a, b in ADDONS_NEPAL)
USP = ["ISKCON Global · decades of legacy · led by ISKCON monks &amp; Swamijis", "🎶 Satsang, katha, bhajans, divine dance, Vedic games &amp; prizes", "🔱 Rudrabhishekam &amp; 🌊 holy bath at Kailash Manasarovar",
       "~20 goodies: ₹5,000 winter jacket, duffle bag, backpack, Kailash crystal, Rudraksha locket", "20+ sattvic snacks &amp; ready-to-eat food besides all meals",
       "Online yoga prep for 2 months · 24×7 medical support &amp; oxygen", "🧓 Senior-citizen friendly · 👥 special batch for big groups, any dates", "“I am Kailashi” certificate &amp; award ceremony"]
UC = ["#E65100", "#C2185B", "#6A1B9A", "#0277BD", "#00838F", "#2E7D32", "#5D4037", "#AD1457"]
usps = "".join(f'<div style="background:{c}">{t}</div>' for t, c in zip(USP, UC))

css = open("style.css").read() + """
html,body{background:#1A0A2E;margin:0}
.po{width:1240px;height:1754px;position:relative;overflow:hidden;color:#fff;font-family:Poppins;background:linear-gradient(180deg,#2A0D3D 0%,#3A1452 50%,#1A0A2E 100%)}
.bg{position:absolute;left:0;right:0;top:0;height:420px}.bg img{width:100%;height:100%;object-fit:cover;object-position:50% 40%}
.sh{position:absolute;left:0;right:0;top:0;height:420px;background:linear-gradient(180deg,rgba(42,13,61,.85) 0%,rgba(42,13,61,.25) 35%,rgba(42,13,61,.45) 70%,#2A0D3D 100%)}
.top{position:absolute;top:22px;left:32px;right:32px;display:flex;justify-content:space-between;align-items:center}
.lg{background:#fff;border-radius:14px;padding:8px 14px}.lg img{height:60px;display:block}.lg.ig img{height:68px}
.tt{position:absolute;top:118px;left:0;right:0;text-align:center;text-shadow:0 4px 16px rgba(0,0,0,.6)}
.tt .y{display:inline-block;font-family:Montserrat;font-weight:800;letter-spacing:3px;font-size:20px;background:linear-gradient(90deg,#E91E63,#FF6F00);border-radius:30px;padding:6px 22px;text-shadow:none}
h1{font-size:86px;line-height:1;margin:6px 0 0;font-weight:800}.t2{font-family:'Great Vibes';font-size:62px;color:#FFD54F;margin-top:-10px}
.with{display:inline-block;background:linear-gradient(90deg,#F6D58B,#FFB300);color:#2A0D3D;border-radius:30px;padding:5px 22px;font-family:Montserrat;font-weight:800;font-size:18px;text-shadow:none}
.body{position:absolute;top:356px;left:28px;right:28px;bottom:110px;display:flex;flex-direction:column;justify-content:space-between}
.care{text-align:center;font-family:Montserrat;font-weight:700;font-size:15px;line-height:1.3;color:#2A0D3D;background:#fff;border-radius:14px;padding:6px 14px;margin-top:8px}
.trust{text-align:center;font-family:Montserrat;font-weight:700;font-size:14.5px;line-height:1.3;color:#2A0D3D;background:linear-gradient(90deg,#FFE082,#FFD54F,#FFB300);border-radius:16px;padding:6px 16px}
.trust .cs{display:block;font-size:13px;font-weight:600;color:#4A148C;margin-top:2px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.card{background:rgba(255,255,255,.07);border:2px solid rgba(255,213,79,.45);border-radius:22px;padding:14px 14px 12px}
.ch1{display:flex;justify-content:space-between;align-items:center}
.kick{display:inline-flex;align-items:center;gap:8px;font-family:Montserrat;font-weight:800;letter-spacing:2px;text-transform:uppercase;font-size:19px;border-radius:30px;padding:6px 16px}
.heli .kick{background:linear-gradient(90deg,#00ACC1,#0277BD)}.over .kick{background:linear-gradient(90deg,#43A047,#00897B)}
.kick svg{width:34px;height:22px;fill:#fff}
.dur{font-family:Montserrat;font-weight:800;font-size:19px;background:linear-gradient(90deg,#E91E63,#FF6F00);border-radius:30px;padding:6px 16px}
.rt{font-family:'Playfair Display';color:#FFD54F;font-size:14.5px;margin:7px 2px 8px;text-align:center}
.prices{display:grid;grid-template-columns:1fr 1.25fr;gap:8px}
.pb{background:rgba(0,0,0,.28);border-radius:14px;padding:8px 10px}.pb h4{margin:0 0 3px;font-family:Montserrat;font-size:13px;letter-spacing:1px;text-transform:uppercase;color:#80DEEA}
.pb.nr h4{color:#F8BBD0}.pb table{width:100%;border-collapse:collapse}.pb td{font-size:13px;padding:1px 0;line-height:1.25}
.pb td.a{text-align:right;font-family:'Playfair Display';font-weight:700;font-size:23px;color:#FFD54F;white-space:nowrap}
.pb table.sm td.a{font-size:18px}.pb table.sm td{font-size:12px}
.pb p{margin:3px 0 0;font-size:11.5px;color:#FFE082;font-family:Montserrat;font-weight:600}
.buf.ov{margin-top:14px;background:linear-gradient(90deg,#00897B,#43A047)}
.buf{margin-top:8px;background:linear-gradient(90deg,#0E7C66,#12A37F);border-radius:12px;padding:7px 11px;font-size:12.5px;line-height:1.35}
.card h3{margin:8px 0 6px;text-align:center;font-family:Montserrat;font-weight:800;font-size:16px;letter-spacing:1.5px;text-transform:uppercase;color:#FFD54F}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:7px 8px}
.ch{position:relative;border-radius:11px;padding:4px 4px 3px;text-align:center;box-shadow:0 2px 6px rgba(0,0,0,.3)}
.ch.fm{background:linear-gradient(135deg,#FFF3B0,#FFD54F 55%,#FFB300);color:#1A0B3A;box-shadow:0 0 0 3px #fff,0 0 12px 2px rgba(255,213,79,.8)}
.ch em{display:block;font-style:normal;font-family:Montserrat;font-weight:700;font-size:11px;line-height:1;opacity:.9}
.ch small{display:block;font-size:10.5px;font-weight:600;color:#FFF3B0;line-height:1.2}.ch.fm small{color:#4A148C}
.buf.orx{background:linear-gradient(90deg,#4527A0,#1565C0);text-align:center;font-size:13.5px}
.buf.pj{background:linear-gradient(90deg,#AD1457,#E65100)}
.prem{display:inline-block;margin-left:8px;background:linear-gradient(90deg,#FFF3B0,#FFD54F,#FFB300);color:#4A148C;border-radius:30px;padding:5px 18px;font-family:Montserrat;font-weight:800;font-size:17px;letter-spacing:2px;text-transform:uppercase;text-shadow:none;box-shadow:0 0 0 3px #fff}
.incl{text-align:center;font-family:Montserrat;font-weight:600;font-size:16px;color:#1A0B3A;background:#fff;border-radius:16px;padding:6px 14px;box-shadow:0 0 0 3px #69F0AE}.incl b{color:#C2185B}
.lgd i.fmi{background:linear-gradient(135deg,#FFF3B0,#FFB300);box-shadow:0 0 0 2px #fff}
.hol{text-align:center;font-size:12.5px;color:#E1BEE7;margin-top:-4px}
.eb{margin-top:12px;text-align:center;line-height:1.3;font-family:Montserrat;font-weight:800;font-size:16px;color:#2A0D3D;background:linear-gradient(90deg,#B9F6CA,#69F0AE);border-radius:30px;padding:6px 20px}
.adt small{font-size:11px;color:#FFE082}
.web b{display:inline-block;color:#fff;background:linear-gradient(90deg,#00838F,#0277BD);border-radius:10px;padding:2px 10px;margin-bottom:2px}
.ch i{position:absolute;left:5px;top:3px;font-style:normal;font-size:10px;font-weight:700;opacity:.75}
.ch b{display:block;font-family:Montserrat;font-weight:800;font-size:19px;line-height:1.1}.ch span{display:block;font-size:11.5px;opacity:.95}
.ch u{position:absolute;right:-5px;bottom:-7px;text-decoration:none;background:#fff;color:#C2185B;font-family:Montserrat;font-weight:800;font-size:9.5px;border-radius:8px;padding:1px 5px}
.ch .mn{position:absolute;top:-8px;right:-6px;width:20px;height:20px}
svg.mn{fill:#FFF3B0;filter:drop-shadow(0 0 4px #FFD54F)}
.lgd{display:flex;justify-content:center;flex-wrap:wrap;gap:6px 16px;font-family:Montserrat;font-weight:600;font-size:13.5px;background:rgba(255,255,255,.07);border-radius:14px;padding:7px 10px}
.lgd i{display:inline-block;width:13px;height:13px;border-radius:4px;margin-right:5px;vertical-align:-1px}
.lgd svg{width:15px;height:15px;vertical-align:-3px;margin-right:5px}.lgd u{text-decoration:none;background:#fff;color:#C2185B;font-weight:800;font-size:10px;border-radius:6px;padding:1px 5px;margin-right:5px}
.row2{display:grid;grid-template-columns:1.05fr 1fr;gap:14px}
.box{background:rgba(255,255,255,.07);border:2px solid rgba(255,213,79,.35);border-radius:18px;padding:10px 14px}
.box h3{margin:0 0 6px;font-family:Montserrat;font-weight:800;font-size:15px;letter-spacing:1.5px;text-transform:uppercase;color:#FFD54F}
.fmb p{margin:0;font-size:13.5px;line-height:1.4}.fmb b.x{color:#FFD54F}
.adt{width:100%;border-collapse:collapse;font-size:13px}.adt td{padding:2px 4px;border-bottom:1px solid rgba(255,255,255,.12)}.adt td:nth-child(n+2){text-align:right;white-space:nowrap}
.adn{font-size:12.5px;margin-top:5px;line-height:1.35}
.usp{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.usp div{border-radius:12px;padding:8px 8px;text-align:center;font-family:Montserrat;font-weight:700;font-size:13px;line-height:1.25;display:flex;align-items:center;justify-content:center;min-height:40px}
.bar{position:absolute;left:0;right:0;bottom:0;height:92px;background:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 32px}
.book{background:linear-gradient(90deg,#E91E63,#FF6F00);color:#fff;border-radius:30px;padding:12px 24px;font-family:Montserrat;font-weight:800;font-size:22px;white-space:nowrap}
.ph{font-family:Montserrat;font-weight:800;font-size:44px;color:#3A1452;display:flex;align-items:center;gap:12px}
.web{text-align:right;color:#3A1452;font-family:Montserrat;font-weight:600;font-size:16px;line-height:1.4}
"""
hf = [d(x) for x in HELI["full"].split()]; of = [d(x) for x in OVERLAND["full"].split()]
fmline = " · ".join(f"{a:%a %d %b}" for a in of)
open("master.html", "w").write(f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="po">
<div class="bg"><img src="img/{HELI['hero']}.jpg"></div><div class="sh"></div>
<div class="top"><div class="lg"><img src="brand/hkgt_logo.png"></div><div class="lg ig"><img src="img/iskcon_global.png"></div><div class="lg"><img src="brand/pk_logo.png"></div></div>
<div class="tt"><span class="y">ALL BATCHES · ALL PRICES · MAY – SEPT 2027</span><h1>Kailash</h1><div class="t2">Manasa Sarovar Yatra</div><div class="with">{E(brand.WITH_LINE)}</div></div>
{brand.stamp("Premium Package", "5-Star", "font-size:16px;right:36px;top:128px", "★★★★★")}
<div class="body">
<div class="incl">✅ Price includes <b>Chinese visa</b>, <b>Kailash permit charges</b> &amp; <b>travel insurance</b> · 🎁 Helicopter: <b>1 extra day complimentary</b> (stay, food &amp; travel) + <b>Ayodhya darshan</b></div>
<div class="trust">One of the toughest yatras in the Himalayan terrain – you need a very trusted partner. Srila Prabhupada's ISKCON Global (International Society for Krishna Consciousness) – with many decades of legacy – has served 10,000+ yatris over more than a decade.<span class="cs">🩺 {E(brand.CARE_SHORT)} · Part payment &amp; instalments · Family, group &amp; referral offers</span></div>
<div class="cols">{heli_card}{over_card}</div>
<div class="lgd">{"".join(f'<span><i style="background:{MON[m]}"></i>{D.date(2027, m, 1):%B}</span>' for m in range(5, 10))}<span><i class="fmi"></i>Full-moon batch +{FULL_MOON_EXTRA}</span><span><u>NRI</u>Also open to NRIs</span></div>
<div class="hol">Central Govt holidays in the season: {" · ".join(f"{v} {k:%a %d %b}" for k, v in HOL.items() if k.month <= 9)}</div>
<div class="row2"><div class="box fmb"><h3>{MOON.replace('class="mn"', 'class="mn" style="width:16px;height:16px;vertical-align:-2px"')} Full-moon batches · +{FULL_MOON_EXTRA} per person</h3>
<p>The <b>full moon (Purnima) falls during the yatra at Kailash Manasarovar</b> – darshan of Kailash in the moonlight.<br>
<b class="x">Overland:</b> {fmline} &nbsp;·&nbsp; <b class="x">Helicopter:</b> {" · ".join(f"{a:%a %d %b}" for a in hf)} (start dates)</p></div>
<div class="box"><h3>Add-ons · paid directly in Tibet (approx.)</h3><table class="adt">{addt}</table>
<div class="adn"><b>Nepal add-ons (price on request):</b> {addn}</div></div></div>
<div class="usp">{usps}</div>
</div>
<div class="bar"><span class="book">{E(brand.CTA)}</span><span class="ph">{PHONE_SVG.format(w="40",c="#3A1452",s="")}{CONTACT["phone"]}</span><span class="web"><b>✉&nbsp;{EMAIL}</b><br>{CONTACT["web1"]}<br>{CONTACT["social"]}</span></div>
</div></body></html>''')
print("wrote master.html")
