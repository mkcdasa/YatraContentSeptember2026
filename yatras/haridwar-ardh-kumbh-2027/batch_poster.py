# Builds build/batches.html: the "choose your own dates" + special batches poster (1132x1700).
# Only the "Srila Prabhupada's ISKCON" logo; festive multi-colour palette (not the brand colours).
# Run from the workdir after build.sh (needs build/fonts, build/img, build/brand). Render with batch_render.cjs.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "../../.claude/skills/punya-kshetras-brand/engine"))
from package import BATCHES
from brand import stamp, STAMP_CSS, iskcon_global, offline, EARLY, LEGACY_SHORT, ORIENT_SHORT, YATRIS, CARE_SHORT
import re, datetime as _d
MON = {m: i for i, m in enumerate(["January","February","March","April","May","June","July","August","September","October","November","December"], 1)}
def wd(txt):
    "'13–15 January 2027' -> ('Wed 13 – Fri 15 Jan 2027', '1 Sat/Sun · …')"
    a, b, m, y = re.match(r"(\d+)–(\d+) (\w+) (\d+)", txt).groups()
    s = _d.date(int(y), MON[m], int(a)); e = _d.date(int(y), MON[m], int(b))
    return f"{s:%a} {s.day} – {e:%a} {e.day} {e:%b %Y}", offline(s.isoformat(), (e - s).days + 1)

H = 1700
FEATS = [("Sankalpita Vedic Kumbha Snāna", "#E4572E", "#FF8C42"),
         ("Maha Kumbha Yajña / Homa", "#C2185B", "#F06292"),
         ("Vishnu Sahasranāma Pārāyaṇa", "#00838F", "#26C6DA"),
         ("Upanyāsam on Gaṅgā Māhātmya", "#2E7D32", "#7CB342")]
ICON = ['<path d="M12 3c2 3-1 4 1 7 1-1 2-2 2-4 3 3 3 9-3 11-6-2-6-8-2-11 0 2 1 3 2 3z"/>',          # flame
        '<path d="M4 18h16l-2 3H6zM7 17c0-4 2-6 5-10 3 4 5 6 5 10z"/>',                                  # homa kund
        '<path d="M5 4h9a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM8 8h6M8 11h6M8 14h4"/>',                       # book
        '<path d="M2 15c3-3 5 3 8 0s5-3 8 0 3 1 4 0M2 19c3-3 5 3 8 0s5-3 8 0 3 1 4 0M12 3v8M9 8l3 3 3-3"/>']  # river
feats = "\n".join(
    f'<div class="ft1" style="background:linear-gradient(135deg,{a},{b})"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" '
    f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[i]}</svg><span>{t}</span></div>'
    for i, (t, a, b) in enumerate(FEATS))
cols = ["#FF8C42", "#F06292", "#26C6DA", "#9CCC65", "#FFD54F", "#BA68C8"]
rows = "\n".join(
    f'<div class="b" style="border-left-color:{cols[i % 6]}"><div class="d">{wd(d)[0]}</div><div class="f">{f}</div>'
    + (f'<div class="o">{wd(d)[1]}</div>' if wd(d)[1] else '') + '</div>'
    for i, (n, d, f) in enumerate(BATCHES))
html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<link rel="stylesheet" href="fonts/local.css">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1132px;height:{H}px;overflow:hidden}}
body{{font-family:Poppins,sans-serif;color:#fff;background:#0A1F3C}}
.bp{{position:relative;width:1132px;height:{H}px;background:linear-gradient(180deg,#0A1F3C 0%,#16244F 45%,#3B1352 100%)}}
{STAMP_CSS}
.hero{{position:absolute;left:0;top:0;width:1132px;height:560px;background:url(img/aarti2.jpg) center 60%/cover}}
.hero:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,31,60,.55) 0%,rgba(10,31,60,.05) 30%,rgba(10,31,60,.25) 60%,#0A1F3C 100%)}}
.lg{{position:absolute;top:26px;left:50%;transform:translateX(-50%);background:#fff;border-radius:20px;padding:12px 26px;box-shadow:0 6px 20px rgba(0,0,0,.35);z-index:2;display:flex}}
.tt{{position:absolute;top:212px;left:0;right:0;text-align:center;z-index:2}}
.tt h1{{font-family:'Playfair Display',serif;font-weight:900;font-size:110px;line-height:1;color:#FFD54F;text-shadow:0 4px 18px rgba(0,0,0,.6);display:inline-block;white-space:nowrap}}
.tt h2{{font-family:'Playfair Display',serif;font-weight:800;font-size:52px;line-height:1.15;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.6);display:inline-block;white-space:nowrap}}
.tt h2 b{{color:#FF8C42}}
.tt .with{{display:inline-block;margin-top:14px;background:rgba(255,255,255,.16);border:2px solid rgba(255,255,255,.55);border-radius:40px;padding:6px 26px;font-family:Montserrat;font-weight:700;font-size:22px}}
.main{{position:absolute;top:488px;left:0;right:0;bottom:104px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:0 44px 16px;z-index:2}}
.cd{{width:100%;border-radius:26px;background:linear-gradient(90deg,#C2185B,#E4572E 55%,#FFA62B);padding:16px 26px 18px;text-align:center;box-shadow:0 10px 30px rgba(194,24,91,.45);border:3px solid #FFE08A}}
.cd .k{{font-family:Montserrat;font-weight:800;font-size:40px;line-height:1.1;letter-spacing:.01em}}
.cd .s{{font-family:Montserrat;font-weight:700;font-size:25px;margin-top:6px;color:#FFF3C4}}
.cd .n{{font-size:19px;margin-top:4px;font-weight:500}}
.sec{{font-family:'Playfair Display',serif;font-weight:800;font-size:30px;color:#FFD54F;text-align:center}}
.sec:before,.sec:after{{content:"✦";color:#FF8C42;margin:0 14px;font-size:22px;vertical-align:middle}}
.fts{{display:grid;grid-template-columns:1fr 1fr;gap:12px;width:100%}}
.ft1{{display:flex;align-items:center;gap:14px;border-radius:18px;padding:12px 18px;font-family:Montserrat;font-weight:800;font-size:23px;line-height:1.2;box-shadow:0 6px 16px rgba(0,0,0,.3)}}
.ft1 svg{{flex:0 0 46px;height:46px;background:rgba(255,255,255,.2);border-radius:50%;padding:7px}}
.bs{{display:grid;grid-template-columns:1fr 1fr;gap:8px 12px;width:100%}}
.b{{background:#fff;color:#1C2B33;border-radius:12px;border-left:9px solid;padding:6px 12px;line-height:1.2}}
.b .d{{font-family:Montserrat;font-weight:800;font-size:17px;color:#C2185B}}
.b .f{{font-size:16px;font-weight:500}}
.b .o{{font-size:12.5px;font-weight:600;color:#6A1B9A}}
.eb{{background:linear-gradient(90deg,#B9F6CA,#69F0AE);color:#0A1F3C;border-radius:30px;padding:5px 22px;font-family:Montserrat;font-weight:800;font-size:19px;text-align:center}}
.cr{{background:#fff;color:#0A1F3C;border-radius:14px;padding:5px 16px;font-family:Montserrat;font-weight:700;font-size:16px;text-align:center;width:100%}}
.tl{{background:linear-gradient(90deg,#FFE082,#FFD54F,#FFB300);color:#0A1F3C;border-radius:16px;padding:6px 18px;font-family:Montserrat;font-weight:700;font-size:17px;text-align:center;line-height:1.3;width:100%}}
.bn{{font-size:17px;color:#E0E7FF;text-align:center;margin-top:-4px}}
.pr{{display:flex;align-items:center;gap:22px;background:#fff;border-radius:22px;padding:8px 30px;border:4px solid #FFD54F}}
.pr .a{{font-family:'Playfair Display',serif;font-weight:900;font-size:62px;line-height:1;color:#0A1F3C}}
.pr .t{{font-family:Montserrat;color:#0A1F3C;font-size:20px;font-weight:600;line-height:1.3}}
.pr .t b{{color:#C2185B;font-size:28px}}
.pl{{font-size:20px;text-align:center;color:#E0E7FF}}
.pl b{{color:#FFD54F;font-family:Montserrat}}
.ftr{{position:absolute;left:0;right:0;bottom:0;height:104px;background:#fff;border-top:6px solid;border-image:linear-gradient(90deg,#C2185B,#E4572E,#FFA62B,#26C6DA,#7CB342) 1;display:flex;align-items:center;justify-content:space-between;padding:0 40px;color:#0A1F3C}}
.ftr .w{{font-family:Montserrat;font-weight:600;font-size:19px;line-height:1.45}}
.ftr .bk{{background:linear-gradient(90deg,#C2185B,#E4572E);color:#fff;font-family:Montserrat;font-weight:800;font-size:24px;border-radius:40px;padding:10px 26px;white-space:nowrap}}
.ftr .ph{{font-family:Montserrat;font-weight:800;font-size:44px;color:#C2185B;white-space:nowrap}}
</style></head><body><div class="bp">
<div class="hero"></div>
<div class="lg">{iskcon_global(96)}</div>
{stamp(style="font-size:15px;right:44px;top:40px;z-index:5")}
<div class="tt"><h1>Haridwar</h1><br><h2>Ardha Kumbha Mela <b>2027</b></h2><br><div class="with">with ISKCON Hare Krishna Devotees</div></div>
<div class="main">
<div class="cd"><div class="k">Come on any date you choose!</div><div class="s">Customised dates · any day from 14 January to 20 April 2027</div><div class="n">2 Nights / 3 Days · not only the batches below – tell us your dates</div></div>
<div class="sec">Special features of this yatra</div>
<div class="fts">
{feats}
</div>
<div class="sec">Special snan days · Special batches</div>
<div class="bs">
{rows}
</div>
{{PRICE}}
<div class="eb">★ {EARLY}</div>
<div class="tl">{LEGACY_SHORT} · {YATRIS} · {ORIENT_SHORT}</div>
<div class="cr">{CARE_SHORT}</div>
<div class="pl"><b>Places to visit:</b> Haridwar, Har Ki Pauri, Kankhal, Pancha Tirthas & local temples</div>
</div>
<div class="ftr"><div class="w">www.punyakshetras.com<br>www.hkmhyderabad.org<br>@punyakshetras</div><div class="bk">Book Now →</div><div class="ph">☎ 95053 88886</div></div>
</div><script>FITJS</script></body></html>"""
FIT = """window.__fit=document.fonts.ready.then(()=>{const m=document.querySelector('.main'),q=s=>[...document.querySelectorAll(s)],r=e=>e.getBoundingClientRect();
q('.tt h1,.tt h2').forEach(e=>{let f=parseFloat(getComputedStyle(e).fontSize);while(r(e).width>1060&&f>24){f-=1;e.style.fontSize=f+'px';}});
let k=0,sc=1;const shrink=()=>{sc-=.03;q('.b .d,.b .f,.b .o,.ft1,.cd .k,.cd .s,.cd .n,.sec,.pl,.eb,.tl,.cr').forEach(e=>{if(!e.dataset.f)e.dataset.f=parseFloat(getComputedStyle(e).fontSize);e.style.fontSize=(e.dataset.f*sc)+'px';});};
while(m.scrollHeight>m.clientHeight+1&&k++<12)shrink();
if(m.scrollHeight>m.clientHeight+1)document.title+=' OVERFLOW';});"""
html = html.replace("FITJS", FIT)
html = html.replace("{PRICE}", '<div class="pr"><div class="a" style="font-size:50px">Limited Seats</div><div class="t"><b>Call us</b><br>for package details and booking.</div></div>' if os.environ.get("NOPRICE") == "1" else '<div class="pr"><div class="a">₹29,000</div><div class="t"><b>+ 5% GST</b><br>per person · excluding flight ticket charges</div></div>')
open(os.path.join(HERE, "build", "batches.html"), "w").write(html)
print("build/batches.html")
