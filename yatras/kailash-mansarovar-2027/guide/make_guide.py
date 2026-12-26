# Builds the Kailash Manasa Sarovar Yatra 2027 travel-guide HTML (heli / overland) in Punya Kshetras branding.
# Usage: python3 make_guide.py heli|overland  -> build/<slug>.html   (render with render.sh)
import sys, os, datetime as D, html, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../.claude/skills/punya-kshetras-brand/engine"))
import brand
from brand import CONTACT, PRABHUPADA_QUOTE, WHY, EXPERIENCES, ICONS, TERMS, PHONE_SVG, HELI as HELI_SVG
from content import *
E = html.escape
here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here, "fest.py")).read())          # -> FEST {date: name}

V = sys.argv[1]; NRIV = V.endswith("_nri"); NP = len(sys.argv) > 2 and sys.argv[2] == "np"   # np = no package price
P = dict({"heli": HELI, "overland": OVERLAND}[V.replace("_nri", "")])
TAX = "+ 5% GST + 2% TCS"
if NRIV:
    P["batches"] = P["nri"]
    P["slug"] = P["slug"].replace("-Batches", "-NRI-Batches")
    TAX = "+ 5% GST · No TCS"
    P["days_"] = [dict(d, pts=[x.replace("Please carry your <b>Voter ID card</b> along with your passport.",
                                         "Please carry your <b>original passport</b> at all times.") for x in d["pts"]]) for d in P["days_"]]
    if P["key"] == "heli":
        for d in P["days_"]:
            if d["n"] == 11:
                d["pts"] = d["pts"] + ["NRIs travelling <b>Ex Kathmandu</b>: fly back to Kathmandu, where this complimentary day is used for darshan at <b>Pashupatinath</b> and other Kathmandu temples, before your onward international flight."]
                d["stay"] = "Hotel, Lucknow / Ayodhya or Kathmandu (ex KTM) · complimentary"
            if d["n"] == 12:
                d["t"] = "Departure – Lucknow / Kathmandu"
                d["pts"] = ["After breakfast, proceed home with the blessings of Lord Shiva – from Lucknow, or from Kathmandu for NRIs travelling Ex Kathmandu."] + d["pts"][1:]
YEAR = 2027
HELIB = P["key"] == "heli"
BUF = "Includes 1 complimentary buffer day (Day 11) on the return" + (" (Ayodhya darshan, or Kathmandu temples for NRIs ex KTM)" if NRIV else " (Ayodhya temple darshan if we return on time)")
if HELIB:
    P["stays"] = P["stays"] + [("Lucknow / Ayodhya" + (" / KTM" if NRIV else ""), "Hotel · complimentary buffer night (Day 11)", "1 night")]
    P["day1_note"] = P["day1_note"] + (" NRIs ex Kathmandu: book your onward flight from Kathmandu for Day 12 or later." if NRIV else "")
def dt(s): return D.date(YEAR, int(s[:2]), int(s[3:]))
BATCH = [dt(x) for x in P["batches"].split()]
FULL = {dt(x) for x in P["full"].split()}
PR = PRICES[V]
FMX = "" if NP else f" (+{FULL_MOON_EXTRA} per person)"
PRICE_SHORT = PR[0][1] if len(PR) == 1 else (f"{PR[0][1]} ex Lucknow · {PR[1][1]} ex Kathmandu" if P["key"] == "heli" else f"{PR[0][1]} · group rates from {PR[-1][1]}")
MOON = '<svg class="moon" viewBox="0 0 10 10"><circle cx="5" cy="5" r="4.2"/></svg>'
def trust_html(cls):
    return f'''<div class="{cls}"><b>A trusted partner for one of the toughest yatras</b><span>{E(TRUST)}</span></div>'''
f_long = lambda d: d.strftime("%a, %d %b %Y")
f_short = lambda d: d.strftime("%a %d %b")
HOL = {D.date.fromisoformat(k): v for k, v in HOLIDAYS.items()}
PURN = [d for d, n in FEST.items() if "Purnima" in n]
def offinfo(st, en):
    "weekend days and Central Govt holidays between st and en (inclusive)"
    days = [st + D.timedelta(i) for i in range((en - st).days + 1)]
    wk = sum(1 for d in days if d.weekday() >= 5)
    hol = [f"{HOL[d]} ({d:%a %d %b})" for d in days if d in HOL]
    return wk, hol
def offline(st, en):
    wk, hol = offinfo(st, en)
    return f"{wk} Sat/Sun" + (f" · Holidays: {', '.join(hol)}" if hol else "")
def purn(st):
    for i in range(P["days"]):
        d = st + D.timedelta(i)
        if d in PURN: return d, i + 1, P["place"][i + 1]

def specials(st):
    out = []
    for i in range(P["days"]):
        d = st + D.timedelta(i)
        if d in FEST: out.append((d, FEST[d], i + 1, P["place"][i + 1]))
    return out

def img(k, cls="ph", style=""):
    return f'<img class="{cls}" src="img/{k}.jpg" style="{style}">'

TITLE = f"Kailash Manasa Sarovar 2027 · {P['mode']} · NRI" if NRIV else f"Kailash Manasa Sarovar Yatra 2027 · {P['mode']}"
P["stats"] = [(str(len(BATCH)), ("NRI batches" if NRIV else b)) if b == "Batches" else (a, b) for a, b in P["stats"]]
pages = []
THEME = {"Our Promise to Every Yatri": "t1", "Welcome": "t1", "Why Yatra with ISKCON": "t1", "Glories of Kailash": "t1", "Highlights": "t1",
         "Package Price": "t2", "Package Details": "t2", "Add-on Services": "t2", "Batch Dates & Special Days": "t2",
         "Journey at a Glance": "t3", "Day-wise Itinerary": "t3", "Kailash Parikrama": "t3", "The Yatra in Pictures": "t3", "Our Yatris – June 2026": "t3",
         "Spiritual Programme": "t4", "Inclusions & Exclusions": "t4", "Yatra Goodies": "t4"}
def page(title, inner, sub=None):
    pages.append(f'''<div class="page {THEME.get(title, "t5")}"><div class="hdr"><div class="logo"><img src="brand/hkgt_logo.png"></div>
<div class="ttl">{E(title)}<small>{E(sub or TITLE)}</small></div><div class="logo"><img src="brand/pk_logo.png"></div></div>
<div class="body">{inner}</div>
<div class="ftr"><span><b>Book Now</b> · {PHONE_SVG.format(w="8pt",c="#F6D58B",s="vertical-align:-1px")} <b>{CONTACT["phone"]}</b></span>
<span>{CONTACT["web1"]} · {CONTACT["web2"]}</span><span>✉ <b>{EMAIL}</b></span></div></div>''')

def head(t, s=""):
    return f'<h2 class="sec-title">{E(t)}{f"<span class=script>{E(s)}</span>" if s else ""}</h2><div class="orn left"><span></span></div>'

KEYHL = f'''<div class="keyhl"><b>🔱 Rudrabhishekam &amp; 🌊 holy bath at Kailash Manasarovar</b><span>The most sacred moments of the yatra – Rudrabhishekam, special sankalpa archana puja, Pitru tarpanam and a holy bath in Lake Manasarovar, performed for you and your family.</span></div>'''
# ---------- 1 cover ----------
circ = "".join(f'<div class="circ">{img(k)}</div>' for k in P["circles"])
pages.append(f'''<div class="page cover"><div class="cv-bg">{img(P["hero"],"ph",f"object-position:{P['hero_pos']}")}</div><div class="cv-shade"></div>
<div class="cv-top"><div class="logo"><img src="brand/hkgt_logo.png"></div><div class="logo ig"><img src="img/iskcon_global.png"></div><div class="logo"><img src="brand/pk_logo.png"></div></div>
<div class="cv-title"><div class="kick mont">{HELI_SVG if P["key"]=="heli" else ""}{E(P["mode"])} · 2027</div>
<h1>Kailash</h1><div class="t2 script">Manasa Sarovar Yatra</div>
<div class="pill with">{E(brand.WITH_LINE)}</div><div class="guide mont">Travel Guide{" for NRIs" if NRIV else ""} · All {len(BATCH)} {"NRI " if NRIV else ""}batches · May – September 2027</div></div>
<div class="circs">{circ}</div>{trust_html("cv-trust")}
<div class="cv-band"><div class="dur mont">{E(P["duration"])}</div><div class="route">{E(P["route"])}</div>
{'<div class="price"><span class="amt" style="font-size:22pt">Limited Seats</span><span class="pn">Call us for package details<br>Excluding flight tickets</span></div>' if NP else (f'<div class="price"><span class="amt">{PR[0][1]}</span><span class="pn">{TAX} · per person · {E(PR[0][0].split(" · ")[1])}<br>excluding flight ticket charges</span></div>' if len(PR) == 1 else f'<div class="price"><span class="pn" style="text-align:center"><b class="amt2">{E(PRICE_SHORT)}</b><br>{TAX} · per person · excluding flight ticket charges</span></div>')}</div>
<div class="cv-foot"><span class="book mont">{E(brand.CTA)}</span><span class="phn mont">{PHONE_SVG.format(w="17pt",c="#3A1452",s="vertical-align:-0.12em;margin-right:2mm")}{CONTACT["phone"]}</span><span class="web"><b class="em">✉ {EMAIL}</b><br>{CONTACT["web1"]} · {CONTACT["web2"]}</span></div>
{brand.stamp("Premium Package", "5-Star", "font-size:8.6pt;right:4mm;top:124mm", "★★★★★")}<div class="cv-incl mont">✅ Price includes visa, permit &amp; insurance{" · 🎁 1 extra day + Ayodhya darshan complimentary" if HELIB else ""}</div><div class="cv-early mont">★ {E(EARLY)}</div><div class="cv-grp mont">👥 {E(brand.GROUP_BATCH)}</div></div>''')

# ---------- 2 welcome ----------
stats = "".join(f'<div class="stat"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in P["stats"])
page("Welcome", f'''{head("Hare Krishna!","Om Namah Shivaya")}
<p class="lead">{E(P["intro"])}</p>
<div class="stats">{stats}</div>
<div class="quote card"><img src="brand/prabhupada.jpg"><div><p class="q">“{E(PRABHUPADA_QUOTE[0])}”</p><p class="qs">— {E(PRABHUPADA_QUOTE[1])}</p>
<p class="cap">His Divine Grace A.C. Bhaktivedanta Swami Srila Prabhupada, Founder-Acharya of ISKCON – the International Society for Krishna Consciousness</p></div></div>
{KEYHL}<div class="about card"><h3>Travel guide by Hare Krishna devotees</h3><p>{E(brand.ORG_LINE)} An authentic Kailash Manasa Sarovar Yatra, specialising in sacred pilgrimages to holy places across the world.</p></div>
''')

# ---------- why ISKCON ----------
us = "".join(f'<div class="usp u{i%6}"><b>{a}</b><span>{b.replace("{FM}", FMX)}</span></div>' for i, (a, b) in enumerate(USPS))
page("Why Yatra with ISKCON", f'''{head("Why Yatra","with ISKCON")}{trust_html("trustbox")}<div class="usps">{us}</div>''')
PC = ["#E65100", "#00897B", "#3949AB", "#C2185B"]
pcards = "".join(f'<div class="pcard" style="background:{c}"><b>{E(t)}</b><ul>' + "".join(f"<li>{E(x)}</li>" for x in L) + "</ul></div>" for (t, L), c in zip(brand.PROMISE, PC))
page("Our Promise to Every Yatri", f'''{head("Our Promise","to Every Yatri")}<div class="ptrust"><b>{E(brand.YATRIS)}</b><span>{E(brand.LEGACY_SHORT)}</span></div>
<p class="pby">{E(brand.TRUSTED)}</p><div class="pgrid">{pcards}</div>''')
# ---------- more reasons (photo cards + comfort & safety points) ----------
FOCUS = {"j_a41": "object-position:50% 0%"}  # keep faces in view on wide tiles
def pics(L, cls="pics"):
    return f'<div class="{cls}">' + "".join(f'<figure>{img(k if k.startswith("j_") else "p_"+k, style=FOCUS.get(k, ""))}<figcaption>{t}</figcaption></figure>' for k, t in L) + "</div>"
mp = "".join(f"<li>{E(x)}</li>" for x in MORE_POINTS + (MORE_POINTS_HELI if P["key"] == "heli" else []))
page("Why Yatra with ISKCON", f'''{head("More Reasons","to Yatra with Us")}{pics(MORE_CARDS[P["key"]], "pics p3 mrc")}
<div class="card mrl"><h3 class="h3s">Comfort, safety &amp; care</h3><ul class="tick">{mp}</ul></div>''')

# ---------- glories: shlokas ----------
sl = "".join(f'''<div class="sl s{i}"><div class="sln mont">{i+1}</div><h3>{E(t)}</h3><div class="dev">{dv}</div><div class="tr">{E(tr)}</div>
<p>“{E(en)}”</p><div class="src">— {E(src)}</div></div>''' for i, (t, dv, tr, en, src) in enumerate(SHLOKAS))
page("Glories of Kailash", f'''{head("Glories of","Kailash Manasa Sarovar")}<p class="lead">What do the scriptures promise to the pilgrim who reaches Kailash and Manasa Sarovar? Twelve verses from the Puranas on the blessings of this yatra.</p>
<div class="sls">{sl}</div>''')
sl2 = "".join(f'''<div class="sl s{i}"><div class="sln mont">{i+7}</div><h3>{E(t)}</h3><div class="dev">{dv}</div><div class="tr">{E(tr)}</div>
<p>“{E(en)}”</p><div class="src">— {E(src)}</div></div>''' for i, (t, dv, tr, en, src) in enumerate(SHLOKAS2))
page("Glories of Kailash", f'''{head("More Glories of","Kailash Manasa Sarovar")}<div class="sls">{sl2}</div>
<div class="slcta"><div><b>Receive these blessings in 2027</b><span>🔱 Rudrabhishekam · 🌊 Holy bath in Lake Mansarovar · 🏔️ Darshan &amp; parikrama of Kailash – with ISKCON devotees</span></div><div class="slph mont">{PHONE_SVG.format(w="14pt",c="#fff",s="vertical-align:-0.12em;margin-right:2mm")}{CONTACT["phone"]}</div></div>''')

# ---------- 3 highlights ----------
hl = "".join(f"<li>{E(x)}</li>" for x in HIGHLIGHTS[P["key"]])
ph3 = "".join(f'<div class="hp">{img(k)}</div>' for k in ["j_t11","j_t12","j_t4"])
page("Highlights", f'''{head("Yatra","Highlights")}<div class="hlwrap"><ul class="tick star hl">{hl}</ul><div class="hphotos">{ph3}</div></div>''')

# ---------- temples & holy places ----------
TPL_SVG = '<svg viewBox="0 0 24 24"><path fill="#fff" d="M12 2l1.6 3.2H10.4zM8 6h8l1 3H7zM6 10h12v2H6zm1 3h10v7h-3v-4h-4v4H7zM4 21h16v1H4z"/></svg>'
TC = ["#E65100", "#C2185B", "#6A1B9A", "#0277BD", "#00838F", "#2E7D32", "#AD1457", "#5D4037"]
tl = TEMPLES[P["key"]]; tg = ""; last = None
for i, (reg, nm, wh, pj, ik) in enumerate(tl):
    if reg != last:
        tg += f'<div class="treg">{E(reg)}</div>'; last = reg
    th = img(ik) if ik else TPL_SVG
    ch = "".join(f'<i>{E(x)}</i>' for x in pj)
    if NRIV and nm.startswith("Shri Ram"): wh = "On the complimentary buffer day, if we return on time (Kathmandu temples for NRIs ex Kathmandu)"
    tg += f'<div class="tcard"><div class="tth" style="background:{TC[i % 8]}">{th}<span>{i+1}</span></div><div><b>{E(nm)}</b><small>{E(wh)}</small>{f"<div class=tch>{ch}</div>" if ch else ""}</div></div>'
tph = ('<div class="tphs">' + "".join(f'<div>{img(k)}</div>' for k in ["kailash", "gaurikund", "darchen"]) + "</div>") if len(tl) <= 9 else ""
page("Temples & Holy Places", f'''{head("Temples & Holy Places","you will visit")}<p class="lead">All {len(tl)} temples and holy places on this yatra, with the special pujas we perform for you and your family.</p><div class="tgrid{" dense" if len(tl) > 16 else ""}">{tg}</div>{tph}''')

# ---------- 4 price & key facts ----------
if NP:
    PRICEL = f'<div class="amt" style="font-size:20pt;line-height:1.2">Call {CONTACT["phone"]}</div><div class="pn">for package details and booking</div>'
elif len(PR) == 1:
    PRICEL = f'<div class="amt">{PR[0][1]}</div><div class="pn">{TAX} · per person · {E(PR[0][0].split(" · ")[1])}</div>'
else:
    PRICEL = '<table class="ptab">' + "".join(f'<tr><td>{E(a.replace("NRI · ", ""))}</td><td class="pa">{b}</td></tr>' for a, b, c in PR) + f'</table><div class="pn">per person · {TAX}</div>'
nfm = len([b for b in BATCH if b in FULL])
PRICER = "".join(f'<div class="mont">{x}</div>' for x in [
    "✅ <b>Package price includes the Chinese visa, Kailash permit charges and travel insurance.</b>",
    ("NRIs: 5% GST applies; TCS does not apply." if NRIV else "5% GST and 2% TCS apply; TCS can be claimed in your Income Tax Return."),
    *(["NRI Overland bookings need a group of at least 4 yatris."] if V == "overland_nri" else []),
    f"{MOON} <b>{nfm} full-moon batches</b> – Purnima during the yatra at Kailash Manasarovar" + ("" if NP else f": +{FULL_MOON_EXTRA} per person."),
    f"★ <b>{E(EARLY)}</b>",
    f"👥 <b>{E(brand.GROUP_BATCH)}</b>",
    E(brand.PAY_SHORT) + ".",
    f"{len(BATCH)} batches from {f_short(BATCH[0])} to {f_short(BATCH[-1])} 2027 · free orientation on Zoom, Google Meet or in person."] + ([f"<b>{BUF}</b> – stay, food and travel free." ] if HELIB else []))
stays = "".join(f"<tr><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in P["stays"])
page("Package Details" if NP else "Package Price", f'''{head("Package","Details" if NP else "Price")}
<div class="pricebox"><div class="l"><div class="lbl mont">{E(P["mode"])} · {E(P["duration"])}</div>{PRICEL}<div class="pn2">Excluding flight ticket charges to and from {E(P["start_city"])}</div></div>
<div class="r">{PRICER}</div></div>
<h3 class="h3">Where you stay</h3><table class="tbl stt"><tr><th>Place</th><th>Stay</th><th>Nights</th></tr>{stays}</table>
<p class="small" style="margin-top:1.5mm"><b>Single occupancy</b> is available only in {"Lucknow and Nepalgunj" if HELIB else "Kathmandu"}, at extra charge. It is not available once we enter Tibet (China) – rooms there are shared as shown above.</p>
<h3 class="h3">Before you book your tickets</h3><ul class="tick"><li>{E(P["day1_note"])}</li>
<li>Mountain flights, border crossings and road conditions depend on weather and on Nepal and China authorities, so dates can shift by a day or two.</li>
<li>Book travel to {E(P["start_city"])} only after we confirm your seat, visa and permit.</li>
<li><b>Please book flexi tickets</b> that can be rescheduled, so your flights can be changed if weather delays the yatra.</li>
<li>📱 <b>Activate international roaming</b> on your mobile phone before departure.</li></ul>''')

# ---------- add-ons & full moon ----------
at = "".join(f'<tr><td><b>{E(a)}</b><br><span class="muted">{E(b)}</span></td><td class="r">{c}</td><td class="r">₹{d}</td></tr>' for a, b, c, d in ADDONS_TIBET)
an = "".join(f'<div class="addn"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in ADDONS_NEPAL)
def fmchip(b):
    en = b + D.timedelta(P["days"] - 1); pd, k, pl = purn(b)
    return f'<div class="fmd">{MOON}<b>{b:%a %d %b}</b><span>to {en:%a %d %b}</span><em>Purnima {pd:%d %b} · Day {k}, {E(pl)}</em><i>{E(offline(b, en))}</i></div>'
fmd = "".join(fmchip(b) for b in BATCH if b in FULL)
page("Add-on Services", f'''{head("Full-moon","Batches")}<div class="fmbox"><p>On these batches the <b>full moon (Purnima)</b> falls while the group is at Kailash Manasarovar – a most auspicious time for puja and darshan of Kailash in the moonlight. The day and place of the Purnima are shown for each batch.{"" if NP else f" Full-moon batches cost <b>{FULL_MOON_EXTRA} extra per person</b>."}</p><div class="fmds">{fmd}</div></div>
{head("Add-on","Services")}<h3 class="h3">In Tibet · pay directly during the yatra</h3>
<table class="tbl adt"><tr><th>Add-on service</th><th class="r">Chinese Yuan (approx.)</th><th class="r">INR (approx.)</th></tr>{at}</table>
<h3 class="h3">In Nepal · add to your yatra</h3><div class="addns">{an}</div>
<p class="small" style="margin-top:3mm">Nepal add-ons are arranged before or after the yatra; please call {CONTACT["phone"]} for dates and prices. Yuan amounts are approximate and are paid directly during the yatra; INR values are indicative.</p>''')

# ---------- batch pages ----------
rows = []
for i, st in enumerate(BATCH, 1):
    en = st + D.timedelta(P["days"] - 1)
    sp = specials(st)
    spt = "".join(f'<div class="sp"><span class="sd">{f_short(d)}</span><span><b>{E(n)}</b> <span class="spl">· Day {k}, {E(pl)}</span></span></div>' for d, n, k, pl in sp) or '<span class="muted">—</span>'
    fm = (f'<br><span class="fmtag">{MOON} Full-moon batch{"" if NP else " · +" + FULL_MOON_EXTRA}</span>'
          f'<br><span class="fmp">Purnima {purn(st)[0]:%a %d %b} · Day {purn(st)[1]}, {E(purn(st)[2])}</span>') if st in FULL else ""
    off = f'<br><span class="off">{E(offline(st, en))}</span>'
    rows.append(f'<tr class="m{st.month}{" fm" if st in FULL else ""}"><td class="no">{i}</td><td class="bd"><b>{f_long(st)}</b><br><span class="to">to</span> {f_long(en)}<br><span class="dur">{E(P["duration"])}</span>{f'<br><span class="buf">Buffer day {st + D.timedelta(10):%a %d %b} · depart {en:%a %d %b}</span>' if HELIB else ""}{off}{fm}</td><td>{spt}</td></tr>')
PER = 5 if HELIB else 6
chunks = [rows[i:i+PER] for i in range(0, len(rows), PER)]
for ci, ch in enumerate(chunks):
    intro = ""
    if ci == 0:
        intro = f'''<p class="small">All {len(BATCH)} {"NRI " if NRIV else ""}batches of the {"helicopter" if P["key"]=="heli" else "overland"} yatra with the special days (festivals, Ekadashi, Purnima, Amavasya, Pradosh, Sankranti) that fall during each yatra, and where the group will be that day. Dates as per Drik Panchang 2027 (Bengaluru, Amanta). Day 1 is the arrival day in {E(P["start_city"])}. Under each batch you can see how many Saturdays / Sundays and Central Government holidays fall within it, to help plan your leave.{" Day 11 is the complimentary buffer day and Day 12 the departure day – book your return for Day 12." if HELIB else ""}</p>'''
    foot = ""
    if ci == len(chunks) - 1:
        foot = f'''<p class="small" style="margin-top:3mm">The place shown for each special day follows the planned itinerary and may change with weather or flights.</p>'''
    page("Batch Dates & Special Days", f'''{head("Batch Dates","& Special Days") if ci==0 else ""}{intro}
<table class="btbl"><tr><th>#</th><th>Yatra dates · {E(P["duration"])}</th><th>Special days during the yatra</th></tr>{"".join(ch)}</table>{foot}''',
         sub=f"{P['mode']} · {P['duration']}" if NP else f"{P['mode']} · {PRICE_SHORT} · {TAX}")

# ---------- journey at a glance ----------
stops = "".join(f'<div class="stop"><div class="dot"></div><div class="sn"><b>{E(n)}</b> <span>{a:,} ft</span>{f"<em>{E(x)}</em>" if x else ""}</div>{f"<div class=leg>{E(l)}</div>" if l else ""}</div>' for n, a, x, l in P["stops"])
W, H, L, R, T, B = 560, 230, 46, 14, 18, 40
pr = P["profile"]; xmax = P["days"]
X = lambda d: L + (d - 1) / (xmax - 1) * (W - L - R)
Y = lambda a: T + (1 - a / 20000) * (H - T - B)
poly = " ".join(f"{X(d):.1f},{Y(a):.1f}" for d, _, a in pr)
area = f"{X(1):.1f},{Y(0):.1f} " + poly + f" {X(xmax):.1f},{Y(0):.1f}"
grid = "".join(f'<line x1="{L}" x2="{W-R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="g"/><text x="{L-4}" y="{Y(v)+3:.1f}" class="ax" text-anchor="end">{v//1000}k</text>' for v in range(0, 20001, 5000))
labs = ""; prev = None
for d, n, a in pr:
    labs += f'<circle cx="{X(d):.1f}" cy="{Y(a):.1f}" r="3"/>'
    if n != prev: labs += f'<text x="{X(d):.1f}" y="{Y(a)-6:.1f}" class="pl" text-anchor="middle">{E(n)}</text>'
    prev = n
days = "".join(f'<text x="{X(d):.1f}" y="{H-B+14}" class="ax" text-anchor="middle">D{d}</text>' for d in range(1, xmax + 1))
svg = f'''<svg viewBox="0 0 {W} {H}" class="prof"><defs><linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8445A" stop-opacity=".55"/><stop offset="1" stop-color="#F28C28" stop-opacity=".08"/></linearGradient></defs>
{grid}<polygon points="{area}" fill="url(#gr)"/><polyline points="{poly}" fill="none" stroke="#3A1452" stroke-width="2"/>{labs}{days}
<text x="{L}" y="{H-6}" class="ax">Altitude of each night's stop / highest point (feet) · day of the yatra</text></svg>'''
page("Journey at a Glance", f'''{head("Your Journey","at a Glance")}<div class="jg"><div class="stops">{stops}</div><div class="jr"><div class="card">{svg}</div>
<div class="card acc"><h3>Acclimatisation is built in</h3><p>We climb slowly: {"Simikot / Hilsa and two nights at Purang come before Mansarovar, and a rest evening at Darchen before the parikrama." if P["key"]=="heli" else "two nights at Saga (4,640 m) come before Mansarovar, and a rest day at Darchen before the parikrama."} Rest, drink water often and tell the tour leader at once about headache or breathlessness.</p></div></div></div>''')

if P["key"] == "heli":
    page("Journey at a Glance", f'''{head("Route","Map")}<p class="lead">Lucknow to Nepalgunj by road, a flight to Simikot and a helicopter to Hilsa, then by road to Purang, Lake Mansarovar and Darchen – and the Kailash parikrama on foot via Dirapuk, Dolma La and Zutulpuk.</p><div class="rmap">{img("p_route_heli")}</div><h3 class="h3" style="margin-top:6mm">How you travel</h3><div class="tlegs"><div class="tleg" style="background:#E65100"><i>🚗</i><b>Lucknow → Nepalgunj</b><span>By road, about 180 km</span></div><div class="tleg" style="background:#00897B"><i>✈️</i><b>Nepalgunj → Simikot</b><span>Flight, 40–50 minutes</span></div><div class="tleg" style="background:#C2185B"><i>🚁</i><b>Simikot → Hilsa</b><span>Helicopter, about 20 minutes</span></div><div class="tleg" style="background:#3949AB"><i>🚌</i><b>Hilsa → Purang → Mansarovar → Darchen</b><span>By road on the Tibet side</span></div><div class="tleg" style="background:#6A1B9A"><i>🥾</i><b>Kailash parikrama</b><span>3 days on foot via Dirapuk, Dolma La &amp; Zutulpuk</span></div></div>''')
# ---------- day pages: 2 per page ----------
def dayblock(d):
    ims = "".join(f'<div class="dimg">{img(k)}</div>' for k in d["img"][:2])
    pts = "".join(f"<li>{x}</li>" for x in d["pts"])
    return f'''<div class="day c{d["n"]%6}{' bufday' if 'Buffer' in d['t'] else ''}"><div class="dh"><span class="badge mont">Day {d["n"]:02d}</span><div><h3>{E(d["t"])}</h3><div class="meta">{E(d["meta"])}</div></div></div>
<div class="dbody{' noimg' if not ims else ''}">{f'<div class="dims n{len(d["img"][:2])}">{ims}</div>' if ims else ""}<ul class="tick">{pts}</ul></div>
<div class="dfoot"><span><b>Stay:</b> {E(d["stay"])}</span><span><b>Meals:</b> {E(d["meals"])}</span></div></div>'''
dd = P["days_"]
for i in range(0, len(dd), 2):
    pair = dd[i:i+2]
    page("Day-wise Itinerary", (head("Day-wise","Itinerary") if i == 0 else "") + "".join(dayblock(x) for x in pair))

# ---------- parikrama ----------
ptab = '''<table class="tbl"><tr><th>Day</th><th>Parikrama trekking route</th><th>Distance</th><th>Trek time</th><th>Max altitude</th></tr>
<tr><td>1</td><td>Yam Dwar – Dirapuk</td><td>14 km</td><td>5–6 hrs</td><td>4,630 m</td></tr>
<tr><td>2</td><td>Dirapuk – Dolma La Pass – Zutulpuk</td><td>22 km</td><td>11–12 hrs</td><td>5,630 m</td></tr>
<tr><td>3</td><td>Zutulpuk – bus pick-up point</td><td>8 km</td><td>3 hrs</td><td>4,660 m</td></tr></table>'''
dist = ""
if P["distance_chart"]:
    pts = [("Hilsa",0),("Purang",27),("Rakshastal",124),("Mansarovar",149),("Darchen",184),("Yam Dwar",196),("Dirapuk",206),("Dolma La",212),("Zutulpuk",234)]
    dist = '<h3 class="h3">Distance from Hilsa (km, going)</h3><div class="dchart">' + "".join(f'<div><b>{k}</b><span>{n}</span></div>' for n, k in pts) + "</div>"
page("Kailash Parikrama", f'''{head("Kailash","Parikrama")}<p class="lead">The outer parikrama of Mount Kailash is about 44 km, walked over three days from Yam Dwar via Dirapuk, the Dolma La Pass and Zutulpuk. It is the heart of the yatra – walked with prayer, chanting and the holy names.</p>
{ptab}{dist}
<div class="grid2" style="margin-top:4mm"><div class="card"><h3 class="h3s">Good to know</h3><ul class="tick">
<li>The parikrama is optional. Yatris who do not trek stay at a hotel in Darchen and rejoin the group after the third parikrama day: the <b>first night is on us</b>; the second night (approx. 300–500 Yuan per person) is paid by the yatri.</li>
<li>🐎 <b>Pony / horse with porter</b> for the 3 days: approx. <b>4,200–4,500 Yuan</b>. The steep 6 km descent after Dolma La is walked on foot by everyone.</li>
<li>🎒 <b>Porter only</b> (for yatris not taking a pony) to carry one bag for the 3 days: approx. <b>1,200–1,500 Yuan</b> (up to about ₹20,000).</li>
<li>Pony and porter charges are paid directly to the Chinese guide; we negotiate the best (lowest) price for you.</li>
<li>📻 Walkie-talkies keep the group connected and coordinated on the trek.</li>
<li>We try to provide portable toilets on the parikrama, subject to permission from the Chinese authorities.</li>
<li>A packed lunch is given on parikrama days; carry dry fruits, protein bars and water.</li></ul></div>
<div class="card"><h3 class="h3s">Health &amp; safety on the trek</h3><ul class="tick">
<li>Decide carefully at Dirapuk, after Day 1, whether to continue.</li>
<li>An ambulance to Darchen can be arranged from Dirapuk if needed (subject to availability); none is available at Zutulpuk.</li>
<li>🩺 24×7 medical support and medical aid, with oxygen on hand; we try to arrange a doctor to travel with the group.</li></ul></div></div>''')

# ---------- spiritual programme & why us ----------
exp = "".join(f'<div class="exp"><div class="ic">{ICONS[i]}</div><span>{E(x)}</span></div>' for i, x in enumerate(EXPERIENCES))
why = "".join(f'<div class="why"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in WHY if a not in ("Free orientation", "Family-like yatra"))
sp_extra = ("<li><b>Special Rudrabhishekam and Rudra Homa at Pashupatinath</b>; special puja, sankalpa and archana at every temple, incl. ISKCON Kathmandu</li>" if P["key"]=="overland" else "<li><b>Special puja, sankalpa and archana</b> at <b>Bageshwari Shakti Peeth</b>, Nepalgunj</li>")
# ---------- the yatra in pictures ----------
for t1,t2,L in JUNE26:
    page("Our Yatris – June 2026", f'''{head(t1,t2)}<p class="lead">From our own Kailash Manasa Sarovar Yatra, June 2026.</p>{pics([("j_"+k,c) for k,c in L], "pics p2")}''')
if P["key"] == "heli":
    page("The Yatra in Pictures", f'''{head("The Yatra","in Pictures")}<p class="lead">From Nepalgunj by flight and helicopter to the Tibet border – the stays and the journey to Purang.</p>{pics(PICS_HELI, "pics p3")}''')
page("The Yatra in Pictures", f'''{head("Lake Mansarovar","& the Faces of Kailash")}{pics(PICS_MSV, "pics p3 ps")}<h3 class="h3">The faces of Mount Kailash</h3>{pics(FACES, "pics p4")}''')
page("The Yatra in Pictures", f'''{head("The Kailash Parikrama","in Pictures")}{pics(PICS_KORA, "pics p2")}''')
page("Spiritual Programme", f'''{head("Curated Special","Experiences")}
<div class="grid2"><div class="card"><h3 class="h3s">Our spiritual programme</h3><ul class="tick star sp2">
<li><b>Sankalpa – Archana – Puja</b> for all your family members</li>{sp_extra}
<li><b>Rudrabhishekam</b>, Group Hawan / Homam and special sankalpa archana puja near Lake Mansarovar</li>
<li><b>Pitru tarpanam</b> and <b>holy bath</b> in Lake Manasarovar</li>
<li>🎶 Melodious bhajans and ecstatic kirtans every day, with divine dance</li><li>📖 Sthala purana narrations in multiple languages</li>
<li>🪔 Lively satsang and katha – stories and narrations from the Puranas and Vedas, Ramayana, Mahabharata and Srimad Bhagavatam</li><li>❓ Question and answer sessions</li><li>🎁 Vedic games and prizes</li>
<li>Special mantras and special havan at Kailash Manasarovar</li>
<li>Yatra led by ISKCON leaders – monks, senior Swamijis and devotees</li>
<li>“I am Kailashi” certificate at the award ceremony on the last day</li></ul></div>
<div class="card"><h3 class="h3s">Curated experiences</h3><div class="exps">{exp}</div><div class="mom">{img("j_a35")}</div></div></div>
<h3 class="h3">How we are different</h3><div class="whys">{why}</div>''')

# ---------- inclusions ----------
inc = "".join(f"<li>{E(x)}</li>" for x in INCL_COMMON[:2] + P["incl_route"] + INCL_COMMON[2:])
exc = "".join(f"<li>{E(x)}</li>" for x in P["excl_route"] + [("GST 5% (TCS does not apply to NRIs)" if NRIV and x.startswith("GST 5%") else x) for x in EXCL_COMMON])
page("Inclusions & Exclusions", f'''{head("What's","Included")}<div class="grid2 ie"><div class="card"><h3 class="h3s ok">Included</h3><ul class="tick">{inc}</ul></div>
<div class="card"><h3 class="h3s no">Not included</h3><ul class="tick cross">{exc}</ul></div></div>
<p class="small" style="margin-top:3mm">Inclusions and exclusions may vary in unavoidable circumstances. Itinerary and details may change due to weather, flights, roads or government rules; any additional cost arising from such changes is borne by the yatris.</p>''')

# ---------- goodies ----------
gl = "".join(f"<li>{E(x)}</li>" for x in GOODIES)
page("Yatra Goodies", f'''{head("Yatra","Goodies")}<p class="lead">Every yatri receives almost 20 goodies – including a winter jacket worth ₹5,000, a duffle bag, a backpack, a Kailash crystal and a Rudraksha locket with holy dust from Kailash Manasarovar to wear – handed over at the start of the yatra{" at the Kathmandu briefing" if P["key"]=="overland" else ""}.</p>
<div class="gd"><div class="gcol"><div class="gimg">{img("goodies","ph","object-fit:contain;background:#fff")}</div><div class="gsm"><figure>{img("p_shivling","ph","object-fit:contain;background:#fff")}<figcaption>Shivling for your own Abhishekam</figcaption></figure><figure>{img("p_rudraband","ph","object-fit:contain;background:#fff")}<figcaption>Original Rudraksha band for each yatri</figcaption></figure></div></div><div class="card"><h3 class="h3s">In your kit</h3><ul class="tick">{gl}</ul></div></div>''')

# ---------- registration & documents ----------
page("Registration & Documents", f'''{head("Registration","& Documents")}
<div class="grid2"><div class="card"><h3 class="h3s">How to register</h3><ol class="ol">
<li>Call <b>{CONTACT["phone"]}</b> or contact any temple devotee you are in touch with to reserve your seat on a batch.</li>
<li>Fill in the Kailash Manasa Sarovar Yatra registration form and sign every page.</li>
<li>Attach the first and last pages of your valid passport, 2 colour passport-size photographs{"" if NRIV else " and your PAN card copy"}.</li>
<li>Pay the registration amount and mention the transaction number on the form.</li>
<li>E-mail the form, passport scan and transaction number to <b>{EMAIL}</b>, and hand over self-attested hard copies.</li></ol></div>
<div class="card"><h3 class="h3s">Documents at registration</h3><ul class="tick">
<li>Registration form (signed on all pages)</li><li>Passport copy – first and last pages, clear and self-attested</li>
{"" if NRIV else "<li>Voter ID and PAN card (self-attested)</li>"}<li>Recent photo 35 × 45 mm, white background (354 × 472 pixels)</li><li>Registration amount</li></ul>
<h3 class="h3s" style="margin-top:3mm">One month before the yatra</h3><ul class="tick">
<li>Original passport</li><li>Visa form (format shared by us)</li>{"" if NRIV else "<li>TCS declaration (format shared by us)</li>"}
<li>Medical fitness certificate from a Govt. / private MBBS doctor (format on page {{MEDPAGE}})</li><li>Remaining payment</li></ul></div></div>
<div class="grid2" style="margin-top:4mm"><div class="card"><h3 class="h3s">Eligibility</h3><ul class="tick">
<li>Indian passport holders: age 10 to 70 years</li><li>Foreign passport holders: <b>no age restriction</b></li><li>{"Passport" if NRIV else "Indian passport"} with at least 3 blank pages and validity of at least 7 months from the yatra date</li>
{"<li>OCI / foreign-passport holders: please call us before booking, as visa and permit rules differ</li><li>Birth certificate for children</li>" if NRIV else "<li>Voter ID; birth certificate for children</li>"}<li>Medical fitness certificate (mandatory)</li></ul></div>
<div class="card"><h3 class="h3s">Chinese visa photo (soft copy)</h3><ul class="tick">
<li>Size 35 × 45 mm · 354 × 472 pixels</li><li>White background, no borders</li><li>JPEG / JPG file, 40 KB to 120 KB</li>
<li>Full rules and examples on page {{VISAPAGE}}</li></ul></div></div>''')


# ---------- visa & permit for foreign passport holders ----------
vf = "".join(f"<li>{E(c)}</li>" for c in VISA_FREE)
page("Registration & Documents", f'''{head("Yatra Permit","& Group Visa – Sample")}<p class="lead">For Indian passport holders the Chinese visa is a <b>group visa</b>, issued together with the Tibet entry permit (invitation letter) for the whole group. We apply for both after you register and submit your documents. Below is a sample of what these documents look like (personal details blurred).</p>
<div class="vsamp"><figure>{img("p_visa1")}<figcaption>Group visa with the list of the group</figcaption></figure><figure>{img("p_visa2")}<figcaption>Tibet permit / invitation letter (PU)</figcaption></figure></div>''')
page("Visa & Permit", f'''{head("Visa & Permit","for Foreign Passport Holders")}
<div class="vgrid"><div class="vbox vin"><b>Indian passport holders</b><span>Both the Kailash Yatra permit and the Chinese visa are mandatory. We process both for you.</span></div>
<div class="vbox vok"><b>Passport from a country listed below</b><span>No visa is required – your Kailash yatra is processed on a permit basis. <b>No early arrival needed.</b></span></div>
<div class="vbox vno"><b>Passport from a country NOT listed below</b><span>{"Please call us before booking for visa arrangements on the helicopter route – " + CONTACT["phone"] + " · " + EMAIL + "." if P["key"]=="heli" else "Please arrive in Kathmandu <b>3–4 working days before the departure date</b> for visa processing."}</span></div></div>
<h3 class="h3">Kailash Manasarovar Yatra is visa free for these {len(VISA_FREE)} countries</h3>
<ol class="vlist">{vf}</ol>
<p class="small" style="margin-top:3mm"><b>No age restriction for foreign passport holders</b> – the age limit of 10 to 70 years applies only to Indian passport holders. This list applies only to foreign passport holders. Rules are set by the Chinese authorities and may change; we confirm the current rules for your passport at registration.</p>
<div class="igbox"><img src="img/iskcon_global.png"><div><b>Travel with Srila Prabhupada's ISKCON Global</b><span>An organisation with many decades of legacy, with temples and devotees across the world. For NRI and foreign yatris, ISKCON's worldwide family means trusted care at every step – from your first call to your return home. ISKCON has already led multiple Kailash batches for thousands of yatris.</span></div></div>
<div class="orient"><b>Free orientation before you decide</b><span>{E(ORIENT)} Call {CONTACT["phone"]} or write to {EMAIL}.</span></div>''')
# ---------- health & season ----------
page("Season, Health & Preparation", f'''{head("Season, Health","& Preparation")}
<div class="hs"><div class="hsi">{img("j_t5")}</div><div class="card"><h3 class="h3s">Best season &amp; climate</h3><p>The best time for Mount Kailash is May to September, when the weather is favourable for travel and parikrama: clear skies, excellent visibility and day temperatures of 10°C to 18°C, while nights can drop to 0°C to –5°C. Snow melts in this period and the parikrama routes become more accessible and safer.</p></div></div>
<div class="card" style="margin-top:4mm"><h3 class="h3s">Altitude &amp; safety measures</h3><p>The Kailash region lies between 4,500 m and 5,645 m, where oxygen levels drop to 50–60%. Some yatris may feel mild altitude sickness – headache, breathlessness or fatigue. For your safety, medical fitness certificates are mandatory, 24×7 medical support and medical aid with oxygen are available and daily health monitoring is done; we also try to arrange a doctor to travel with the group. Senior citizens receive special care throughout.</p></div>
<div class="card" style="margin-top:4mm"><h3 class="h3s">Preparation, clothing &amp; food</h3><p><b>We conduct online yoga preparation sessions with a yoga instructor for the 2 months before the yatra.</b> Begin preparing two months before the yatra: diet, yoga, a brisk 5 km walk daily, deep-breathing exercises and Anulom Vilom help the lungs. Proper cold-weather clothing, thermal wear and UV protection are essential. Only vegetarian meals are served, with safe drinking water at hotels, guest houses and authorised shops throughout the journey.</p></div>
<div class="grid2" style="margin-top:4mm"><div class="card"><h3 class="h3s">Do's</h3><ul class="tick"><li>Activate international roaming on your mobile phone before departure</li><li>Carry your passport at all times</li><li>Drink plenty of water; walk slowly</li><li>Report any headache or breathlessness at once</li><li>Stay with the group and follow the guides at borders</li></ul></div>
<div class="card"><h3 class="h3s">Don'ts</h3><ul class="tick cross"><li>No photography at border posts</li><li>Don't carry religious or political literature or pictures into Tibet</li><li>Don't rush or skip meals at altitude</li><li>Don't wear new shoes; don't wander off alone</li></ul></div></div>''')

# ---------- packing ----------
cl = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in CLOTHING)
page("What to Pack", f'''{head("What to","Pack")}<h3 class="h3">Clothing</h3><table class="tbl pk"><tr><th>Item</th><th>Details</th><th>Qty</th></tr>{cl}</table>''')
lst = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
page("What to Pack", f'''<div class="grid2"><div class="card"><h3 class="h3s">Medical kit</h3><ul class="tick">{lst(MEDICAL)}</ul></div>
<div class="card"><h3 class="h3s">Toiletries</h3><ul class="tick">{lst(TOILETRY)}</ul></div></div>
<div class="card" style="margin-top:4mm"><h3 class="h3s">Miscellaneous</h3><ul class="tick cols2">{lst(MISC)}</ul></div>
<p class="small" style="margin-top:3mm">Items marked “can be bought on the way” are available in {"Purang" if P["key"]=="heli" else "Kathmandu, Nyalam and Saga"}. Please consult your doctor before taking Diamox or any other medicine.</p>''')

# ---------- medical certificate ----------
MED = len(pages) + 1
ln = '<span class="ln"></span>'
page("Medical Fitness Certificate", f'''<div class="cert"><h2>MEDICAL FITNESS CERTIFICATE</h2><div class="cs">(For Kailash Manasa Sarovar Yatra)</div>
<p>Date: {ln}</p>
<p>This is to certify that Sri / Smt / Kumari {ln}{ln}</p><p>S/o / D/o / W/o {ln}{ln}</p><p>Age: <span class="ln s"></span> years, Gender: <span class="ln s"></span></p>
<p>has been medically examined by me on the above-mentioned date.</p>
<p>Based on clinical examination and medical history, no signs or symptoms of any acute or chronic illness, cardiovascular disease, respiratory disorder, neurological condition, or other medical condition that would render the individual unfit for travel were observed at the time of examination.</p>
<p>The above-named individual is hereby declared <b>Medically Fit</b> to undertake the Kailash Manasa Sarovar Yatra, subject to adherence to prescribed precautions, medications (if any), and medical advice.</p>
<p>This certificate is issued at the request of the individual for the purpose of pilgrimage travel.</p>
<h3>Doctor's details</h3>
<p>Name of Medical Officer: {ln}</p><p>Qualification &amp; Registration No.: {ln}</p><p>Hospital / Clinic Name: {ln}</p>
<p>Signature of Medical Officer: {ln}</p><p>Official Stamp:</p><div class="stamp"></div><p>Date: {ln}</p></div>''')

# ---------- visa photo ----------
VIS = len(pages) + 1
page("Chinese Visa Photo", f'''{head("Photo Requirements","for the Chinese Visa")}
<div class="card"><h3 class="h3s">General requirements</h3><p>Two copies of a recent photo taken within the last 6 months. White background, with no shadows over the face or the background. The photo must show a clear frontal view of the full face, neck and upper shoulders. Print in colour on matte or glossy photo paper, without any alteration. Photos that do not meet the requirements must be replaced before the application can be processed.</p></div>
<div class="grid2" style="margin-top:4mm"><div class="card"><h3 class="h3s">Size of the photo</h3><p>Printed photo 33 mm wide × 48 mm high. Head width between 15 mm and 22 mm; head height between 28 mm and 33 mm, from the bottom of the chin to the top of the head. Space between the top of the head and the top of the photo: 3 mm to 5 mm.</p><p style="margin-top:2mm">Soft copy for the visa form: 354 × 472 pixels, JPEG, 40–120 KB, white background, no borders.</p></div>
<div class="card"><h3 class="h3s">Face and head coverings</h3><p>Neutral expression with eyes open and all facial features clearly visible. Glasses are allowed only if the lenses are not tinted and there is no glare, shadow or frame covering the eyes. Hearing aids are allowed. Hats or head coverings are allowed only if worn for religious reasons and they do not hide any facial feature.</p></div></div>
<div class="vimg">{img("visaphotos","ph","object-fit:contain")}</div>''')

# ---------- terms ----------
extra = [("Itinerary changes","Itinerary & details are subject to change/modification in unavoidable circumstances. Any additional payments shall be borne by the yatris."),("High altitude & fitness","Kailash Manasa Sarovar is a high-altitude yatra up to 18,600 ft. A medical fitness certificate is mandatory. Yatris must follow the tour leader and guides on rest and acclimatisation; anyone unwell may be asked to stay back or return."),
 ("Weather, flights, roads & permits","Flights, helicopters, roads and border crossings depend on weather and on the rules of the Nepal and China authorities, which can change. Extra stay, food or transport caused by these is borne by the yatris" + (" beyond the 2 days covered" if P["key"]=="heli" else "") + ". Book return tickets only after our confirmation, preferably flexi fares."),
 (("Taxes","5% GST applies to NRI package prices; TCS does not apply to NRIs.") if NRIV else ("GST & TCS","5% GST and 2% TCS apply to this overseas tour package in addition to the package price. TCS can be claimed in your Income Tax Return."))]
CANCEL = ("Cancellation by yatri","Requests must be sent in writing to {cancel_email}. Cancelled 90 days or more before the travel date: 75% refunded. Cancelled 60 to 89 days before: 50% refunded. Cancelled less than 60 days before travel, no-show, or after the yatra starts: no refund. Refunds are paid after 30 days of cancellation.")
T = [CANCEL if a == "Cancellation by yatri" else (a, b) for a, b in TERMS[:3]] + extra + TERMS[3:]
assert CANCEL in T
tt = "".join(f'<div class="term"><b>{E(a)}</b><p>{E(b.format(**CONTACT))}</p></div>' for a, b in T)
page("Terms & Conditions", f'''{head("Terms","& Conditions")}<div class="terms">{tt}</div>''')

# ---------- back ----------
pages.append(f'''<div class="page back"><div class="cv-bg">{img("kailash","ph","object-position:50% 40%")}</div><div class="bk-shade"></div>
<div class="bk"><div class="cv-top" style="position:static;justify-content:center;gap:8mm"><div class="logo"><img src="brand/hkgt_logo.png"></div><div class="logo ig"><img src="img/iskcon_global.png"></div><div class="logo"><img src="brand/pk_logo.png"></div></div>
<div class="prem mont">✨ 5-Star Premium Package ✨</div><div class="script tg">{E(brand.BACK_TAGLINE)}</div><p class="bl">👥 {E(brand.GROUP_BATCH)}</p><p class="bl">For details &amp; registration – please contact any temple devotee you are in touch with, or</p>
<div class="bph mont">{PHONE_SVG.format(w="24pt",c="#F6D58B",s="vertical-align:-0.15em;margin-right:3mm")}{CONTACT["phone"]}</div>
<p class="bl">{CONTACT["web1"]} · {CONTACT["web2"]}<br>{E(CONTACT["social_line"])}<br>{EMAIL}</p>
<p class="addr">{E(CONTACT["address"])}</p><div class="script tg2">Har Har Mahadev! Hare Krishna!</div></div></div>''')

doc = "\n".join(pages).replace("{MEDPAGE}", str(MED)).replace("{VISAPAGE}", str(VIS))
css = open(os.path.join(here, "guide.css")).read()
os.makedirs(os.path.join(here, "build"), exist_ok=True)
open(os.path.join(here, "build", P["slug"] + ".html"), "w").write(f'''<!doctype html><html><head><meta charset="utf-8"><title>{E(TITLE)}</title>
<link rel="stylesheet" href="style.css"><style>{css}</style></head><body>{doc}<script>window.__fit=Promise.resolve()</script></body></html>''')
json.dump([[str(b), str(b + D.timedelta(P["days"] - 1)), [(str(d), n, k, pl) for d, n, k, pl in specials(b)]] for b in BATCH],
          open(os.path.join(here, "build", V + "_specials.json"), "w"), ensure_ascii=False, indent=0)
print(P["slug"], len(pages), "pages")
