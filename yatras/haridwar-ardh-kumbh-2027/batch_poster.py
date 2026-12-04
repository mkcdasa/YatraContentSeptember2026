# Builds build/batches.html: the "special batches" poster (1132x1700) in the team's own design,
# with the PK / HKGT / ISKCON Banjara Hills logos taken from their photo header.
# Run from the workdir after build.sh (needs build/fonts, build/img). Render with batch_render.js.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from package import BATCHES
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/punya-kshetras-brand/engine"))
from brand import iskcon_logo

H = 1700
HL = [
    "Kumbh Snāna with pūjā at Har Ki Pauri",
    "Ganga Ārati at Har Ki Pauri",
    "Mansa Devi & Chandi Devi by ropeway",
    "Maya Devi Shaktipeeth",
    "Daksha Yajña Sthali, Kankhal",
    "Vidura–Maitreya Sthali, Kushavarta",
    "Pancha Tirtha darshan",
    "Hari-kathā, kīrtana & sāttvika prasādam",
]
rows = "\n".join(
    f'<div class="b"><span class="n">{n}</span><span class="d">{d}</span><span class="f">{f}</span></div>'
    for n, d, f in BATCHES)
hl = "\n".join(f'<div class="h"><i>✦</i><span>{h}</span></div>' for h in HL)
FIT = """window.__fit=document.fonts.ready.then(()=>{const m=document.querySelector('.main'),q=s=>[...document.querySelectorAll(s)];
const T=q('.plq h1,.plq h2');T.forEach(e=>{let f=parseFloat(getComputedStyle(e).fontSize);e.style.whiteSpace='nowrap';e.style.display='inline-block';while(e.getBoundingClientRect().width>780&&f>26){f-=1;e.style.fontSize=f+'px';}});
let f=21,g=20,i=0;while(m.scrollHeight>m.clientHeight+1&&i++<40){f-=.5;g-=.5;q('.b').forEach(e=>e.style.fontSize=f+'px');q('.b .n,.b .d').forEach(e=>e.style.fontSize=(f-1)+'px');q('.h').forEach(e=>e.style.fontSize=g+'px');}
if(m.scrollHeight>m.clientHeight+1)document.title+=' OVERFLOW';});"""
html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<link rel="stylesheet" href="fonts/local.css">
<style>
:root{{--m1:#7a0f1f;--m2:#a8162b;--g1:#f6d58b;--g2:#e7b24a;--cream:#fff7ea;--ink:#2a2131;--grn:#1f5b3a}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1132px;height:{H}px;overflow:hidden}}
body{{font-family:Poppins,sans-serif;color:var(--ink);background:var(--cream)}}
.bp{{position:relative;width:1132px;height:{H}px;background:linear-gradient(#fff7ea,#fdeccd)}}
.top{{position:absolute;left:0;top:0;width:1132px;height:470px;background:url(img/batch_top.jpg) center/cover}}
.top:after{{content:"";position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(rgba(255,247,234,0),#fff7ea)}}
.lg{{position:absolute;top:24px;left:36px;right:36px;display:flex;justify-content:space-between;align-items:center}}
.lg>div{{background:#fff;border-radius:18px;padding:10px 18px;box-shadow:0 4px 14px rgba(0,0,0,.18);height:112px;display:flex;align-items:center}}
.plq{{position:absolute;left:150px;right:150px;top:360px;height:190px;border-radius:30px;background:radial-gradient(circle at 50% 30%,var(--m2),var(--m1));
 border:5px solid var(--g2);box-shadow:0 10px 30px rgba(80,0,10,.35),inset 0 0 0 3px rgba(246,213,139,.5);text-align:center;padding-top:14px}}
.plq h1{{font-family:'Playfair Display',serif;font-weight:900;font-size:74px;line-height:1;background:linear-gradient(#fff3c4,#e7b24a);-webkit-background-clip:text;color:transparent}}
.plq h2{{font-family:'Playfair Display',serif;font-weight:800;font-size:46px;color:#fff;margin-top:6px;line-height:1.1}}
.plq .yr{{color:var(--g1)}}
.main{{position:absolute;top:562px;left:0;right:0;bottom:104px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:0 0 14px}}
.pill{{border-radius:40px;font-family:Montserrat;font-weight:700;text-align:center;max-width:1090px}}
.isk{{background:linear-gradient(90deg,#e8445a,#f28c28);color:#fff;font-size:22px;padding:8px 30px;letter-spacing:.03em}}
.any{{background:linear-gradient(#fff3d0,#f6d58b);border:3px solid var(--g2);color:var(--m1);font-size:27px;padding:10px 34px}}
.any small{{display:block;text-align:center;font-weight:600;font-size:18px;color:#5a2a10;margin-top:2px}}
.sh{{text-align:center;font-family:'Playfair Display',serif;font-weight:800;font-size:32px;color:var(--m1)}}
.sh:before,.sh:after{{content:"";display:inline-block;width:120px;height:3px;background:var(--g2);vertical-align:middle;margin:0 18px}}
.bl{{width:1020px;background:#fff;border-radius:22px;border:2px solid #f0d9a8;padding:12px 22px;box-shadow:0 6px 18px rgba(120,60,0,.08)}}
.b{{display:flex;align-items:baseline;gap:14px;padding:5px 0;border-bottom:1px dashed #ecd9b5;font-size:21px;line-height:1.25}}
.b:last-child{{border:0}}
.b .n{{flex:0 0 auto;min-width:112px;font-family:Montserrat;font-weight:800;color:var(--grn);font-size:19px}}
.b .d{{flex:0 0 auto;min-width:250px;font-family:Montserrat;font-weight:800;color:var(--m2);font-size:20px}}
.b .f{{flex:1;color:var(--ink)}}
.pr{{width:792px;padding-bottom:10px;border-radius:26px;background:radial-gradient(circle at 50% 30%,var(--m2),var(--m1));border:4px solid var(--g2);text-align:center;color:#fff;padding-top:8px}}
.pr .a{{font-family:'Playfair Display',serif;font-weight:900;font-size:66px;line-height:1;color:var(--g1)}}
.pr .a span{{font-family:Montserrat;font-size:30px;font-weight:800;color:#fff}}
.pr .s{{font-family:Montserrat;font-weight:600;font-size:21px;margin-top:6px}}
.hls{{width:1012px;display:grid;grid-template-columns:1fr 1fr;gap:6px 26px}}
.h{{display:flex;gap:10px;font-size:20px;font-weight:500;line-height:1.3}}
.h i{{font-style:normal;color:#e8445a}}
.pl{{max-width:1090px;text-align:center;background:linear-gradient(#fff3d0,#f6d58b);border-radius:40px;padding:8px 30px;font-size:21px;font-weight:600}}
.pl b{{color:var(--m1);font-family:Montserrat;font-weight:800}}
.ft{{position:absolute;left:0;right:0;bottom:0;height:104px;background:#fff;border-top:4px solid var(--g2);display:flex;align-items:center;justify-content:space-between;padding:0 40px}}
.ft .w{{font-family:Montserrat;font-weight:600;font-size:19px;line-height:1.45;color:var(--ink)}}
.ft .bk{{background:linear-gradient(90deg,#e8445a,#f28c28);color:#fff;font-family:Montserrat;font-weight:800;font-size:24px;border-radius:40px;padding:10px 26px;white-space:nowrap}}
.ft .ph{{font-family:Montserrat;font-weight:800;font-size:44px;color:var(--m1);white-space:nowrap}}
</style></head><body><div class="bp">
<div class="top"></div>
<div class="lg"><div><img src="brand/hkgt_logo.png" style="height:84px"></div><div>ISKLOGO</div><div><img src="brand/pk_logo.png" style="height:74px"></div></div>
<div class="plq"><h1>Haridwar</h1><br><h2>Ardha Kumbha Mela <span class="yr">2027</span></h2></div>
<div class="main"><div class="pill isk">with ISKCON Hare Krishna Devotees</div>
<div class="pill any">Choose any dates of your choice · 14 January – 20 April 2027<small>2 Nights / 3 Days · any day, any batch</small></div>
<div class="sh">Special snan days · Special batches</div>
<div class="bl">
{rows}
</div>
<div class="pr"><div class="a">₹29,000 <span>+ 5% GST</span></div><div class="s">per person · excluding flight ticket charges</div></div>
<div class="hls">
{hl}
</div>
<div class="pl"><b>Places to visit:</b> Haridwar, Har Ki Pauri, Kankhal, Pancha Tirthas & local temples</div></div>
<div class="ft"><div class="w">www.punyakshetras.com<br>www.hkmhyderabad.org<br>@punyakshetras</div><div class="bk">Book Now →</div><div class="ph">☎ 95053 88886</div></div>
</div><script>FITJS</script></body></html>"""
html = html.replace('ISKLOGO', iskcon_logo(86)).replace('FITJS', FIT)
open(os.path.join(os.path.dirname(__file__) or ".", "build", "batches.html"), "w").write(html)
print("build/batches.html")
