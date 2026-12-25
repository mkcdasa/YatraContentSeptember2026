# Kailash Manasa Sarovar 2027 – pictures poster (1080x1350): photo mosaic, no dates, months only, no prices.
# Usage (cwd = guide/build): python3 ../make_gallery.py -> gallery.html
# To swap in the yatra "glimpses" photos later, drop them into ../img and edit PICS below.
import sys, os, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.claude/skills/punya-kshetras-brand/engine"))
import brand
from brand import CONTACT, PHONE_SVG, HELI as HELI_SVG
from content import EARLY, EMAIL
E = html.escape
# (image, caption, grid-area)
PICS = [("kailash", "Mount Kailash", "a"), ("mansarovar2", "Lake Manasarovar", "b"), ("dolma", "Dolma La Pass", "c"),
        ("southface", "Kailash South Face", "d"), ("dirapuk", "Dirapuk · North Face", "e"), ("chortens", "Prayer flags & chortens", "f"),
        ("kora", "Kailash parikrama", "g"), ("gaurikund", "Gauri Kund", "h"), ("rakshastal", "Rakshas Tal", "i"),
        ("kailash2", "Kailash darshan", "j"), ("darchen", "Darchen", "k"), ("karnali", "Karnali river valley", "l")]
tiles = "".join(f'<figure style="grid-area:{g}"><img src="img/{i}.jpg"><figcaption>{E(c)}</figcaption></figure>' for i, c, g in PICS)
MONTHS = [("May", "#E65100"), ("June", "#C2185B"), ("July", "#6A1B9A"), ("August", "#00838F"), ("September", "#2E7D32")]
months = "".join(f'<span style="background:{c}">{m}</span>' for m, c in MONTHS)
css = open("style.css").read() + """
html,body{background:#1A0A2E;margin:0}
.po{width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:Poppins;background:linear-gradient(180deg,#2A0D3D,#3A1452 55%,#1A0A2E)}
.top{position:absolute;top:18px;left:26px;right:26px;display:flex;justify-content:space-between;align-items:center}
.lg{background:#fff;border-radius:14px;padding:7px 12px}.lg img{height:50px;display:block}.lg.ig img{height:58px}
.tt{position:absolute;top:96px;left:0;right:0;text-align:center}
h1{font-size:70px;line-height:1;margin:0;font-weight:800}.t2{font-family:'Great Vibes';font-size:50px;color:#FFD54F;margin-top:-8px}
.with{display:inline-block;background:linear-gradient(90deg,#F6D58B,#FFB300);color:#2A0D3D;border-radius:30px;padding:4px 20px;font-family:Montserrat;font-weight:800;font-size:16px}
.grid{position:absolute;top:262px;left:22px;right:22px;height:690px;display:grid;gap:8px;
 grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(4,1fr);
 grid-template-areas:"a a b c" "a a d e" "f g h i" "j k l l"}
figure{margin:0;position:relative;border-radius:14px;overflow:hidden;box-shadow:0 3px 10px rgba(0,0,0,.45)}
figure img{width:100%;height:100%;object-fit:cover;display:block}
figcaption{position:absolute;left:0;right:0;bottom:0;padding:16px 10px 6px;font-family:Montserrat;font-weight:700;font-size:14px;background:linear-gradient(180deg,transparent,rgba(0,0,0,.75))}
figure[style*="area:a"] figcaption{font-size:20px}
.mo{position:absolute;top:964px;left:22px;right:22px;text-align:center}
.mo h3{margin:0 0 6px;font-family:Montserrat;font-weight:800;letter-spacing:2px;text-transform:uppercase;font-size:17px;color:#FFD54F}
.mo .m{display:flex;justify-content:center;gap:10px}.mo .m span{font-family:Montserrat;font-weight:800;font-size:22px;border-radius:30px;padding:5px 20px;box-shadow:0 2px 6px rgba(0,0,0,.35)}
.rt{position:absolute;top:1052px;left:22px;right:22px;display:grid;grid-template-columns:1fr 1fr;gap:10px}
.rt div{border-radius:14px;padding:8px 12px;text-align:center;font-size:14px;line-height:1.35}
.rt b{display:inline-flex;align-items:center;gap:6px;font-family:Montserrat;font-size:17px;letter-spacing:1px;text-transform:uppercase}
.rt svg{width:28px;height:18px;fill:#fff}
.h{background:linear-gradient(90deg,#00ACC1,#0277BD)}.o{background:linear-gradient(90deg,#43A047,#00897B)}
.trust{position:absolute;top:1150px;left:22px;right:22px;text-align:center;font-family:Montserrat;font-weight:700;font-size:14.5px;line-height:1.3;color:#2A0D3D;background:linear-gradient(90deg,#FFE082,#FFD54F,#FFB300);border-radius:14px;padding:6px 14px}
.eb{position:absolute;top:1222px;left:0;right:0;text-align:center}
.eb span{font-family:Montserrat;font-weight:800;font-size:15px;color:#2A0D3D;background:linear-gradient(90deg,#B9F6CA,#69F0AE);border-radius:30px;padding:4px 18px}
.bar{position:absolute;left:0;right:0;bottom:0;height:84px;background:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 24px}
.book{background:linear-gradient(90deg,#E91E63,#FF6F00);color:#fff;border-radius:30px;padding:10px 20px;font-family:Montserrat;font-weight:800;font-size:20px;white-space:nowrap}
.ph{font-family:Montserrat;font-weight:800;font-size:38px;color:#3A1452;display:flex;align-items:center;gap:10px}
.web{text-align:right;color:#3A1452;font-family:Montserrat;font-weight:600;font-size:14px;line-height:1.35;white-space:nowrap}
.web b{display:inline-block;color:#fff;background:linear-gradient(90deg,#00838F,#0277BD);border-radius:10px;padding:2px 10px;margin-bottom:2px}
"""
open("gallery.html", "w").write(f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="po">
<div class="top"><div class="lg"><img src="brand/hkgt_logo.png"></div><div class="lg ig"><img src="img/iskcon_global.png"></div><div class="lg"><img src="brand/pk_logo.png"></div></div>
<div class="tt"><h1>Kailash</h1><div class="t2">Manasa Sarovar Yatra 2027</div><div class="with">{E(brand.WITH_LINE)}</div></div>
<div class="grid">{tiles}</div>
{brand.stamp("Premium Package", "5-Star", "font-size:14px;right:30px;top:96px", "★★★★★")}
<div class="mo"><h3>Yatra batches in 2027</h3><div class="m">{months}</div></div>
<div class="rt"><div class="h"><b>{HELI_SVG} By Helicopter</b><br>via Lucknow · Nepalgunj · Simikot<br>special puja at Bageshwari Shakti Peeth</div>
<div class="o"><b>Overland by Road</b><br>via Kathmandu · 5-star hotel<br>Rudrabhishekam &amp; Rudra Homa at Pashupatinath</div></div>
<div class="trust">✅ Visa, permit &amp; insurance included · ISKCON Global (International Society for Krishna Consciousness) · 10,000+ yatris served<br>🔱 Rudrabhishekam &amp; 🌊 holy bath at Manasarovar · 🧓 Senior-friendly · 👥 Group batches on any dates</div>
<div class="eb"><span>★ {E(EARLY)}</span></div>
<div class="bar"><span class="book">{E(brand.CTA)}</span><span class="ph">{PHONE_SVG.format(w="34",c="#3A1452",s="")}{CONTACT["phone"]}</span><span class="web"><b>✉&nbsp;{EMAIL}</b><br>{CONTACT["web1"]}<br>{CONTACT["social"]}</span></div>
</div></body></html>''')
print("wrote gallery.html")
