# Kailash Manasa Sarovar 2027 – photo posters (1080x1350) built from our own June 2026 yatra photos.
# Little text: a headline, one line, logos, premium stamp and the phone number. No dates or prices.
# Usage (cwd = guide/build): python3 ../make_photo_posters.py -> photo_<n>.html (one per poster), prints the names
import sys, os, html
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.claude/skills/punya-kshetras-brand/engine"))
import brand
from brand import CONTACT, PHONE_SVG
E = html.escape
J = lambda k: f"img/j_{k}.jpg"

css = open("style.css").read() + """
html,body{margin:0;background:#000}
.po{width:1080px;height:1350px;position:relative;overflow:hidden;color:#fff;font-family:Poppins}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.sh{position:absolute;inset:0}
.top{position:absolute;top:22px;left:26px;right:26px;display:flex;justify-content:space-between;align-items:center;z-index:5}
.lg{background:#fff;border-radius:14px;padding:7px 12px;box-shadow:0 2px 8px rgba(0,0,0,.3)}.lg img{height:48px;display:block}.lg.ig img{height:56px}
.ttl{position:absolute;left:50px;right:50px;z-index:4;text-shadow:0 3px 14px rgba(0,0,0,.55)}
.k{font-family:Montserrat;font-weight:800;letter-spacing:4px;text-transform:uppercase;font-size:22px;color:#FFD54F}
.h{font-family:'Playfair Display',serif;font-weight:800;font-size:92px;line-height:1.02;margin:6px 0}
.s{font-family:'Great Vibes';font-size:60px;color:#FFE082;line-height:1.1}
.l{font-family:Montserrat;font-weight:700;font-size:28px;margin-top:12px}
.pill{display:inline-block;background:linear-gradient(90deg,#F6D58B,#FFB300);color:#2A0D3D;border-radius:40px;padding:8px 26px;font-family:Montserrat;font-weight:800;font-size:22px;text-shadow:none;margin-top:16px}
.bar{position:absolute;left:0;right:0;bottom:0;height:96px;background:rgba(255,255,255,.97);display:flex;align-items:center;justify-content:space-between;padding:0 30px;z-index:5}
.book{background:linear-gradient(90deg,#E91E63,#FF6F00);color:#fff;border-radius:30px;padding:11px 24px;font-family:Montserrat;font-weight:800;font-size:22px;white-space:nowrap}
.ph{font-family:Montserrat;font-weight:800;font-size:42px;color:#3A1452;display:flex;align-items:center;gap:10px}
.web{color:#3A1452;font-family:Montserrat;font-weight:700;font-size:16px;text-align:right;line-height:1.4}
.grid{position:absolute;left:26px;right:26px;display:grid;gap:10px}
.grid img{width:100%;height:100%;object-fit:cover;border-radius:16px;display:block;box-shadow:0 4px 12px rgba(0,0,0,.4)}
.pol{position:absolute;background:#fff;padding:14px 14px 50px;box-shadow:0 10px 26px rgba(0,0,0,.5);border-radius:4px}
.pol img{display:block;object-fit:cover}
.pol span{position:absolute;left:0;right:0;bottom:12px;text-align:center;font-family:'Great Vibes';font-size:34px;color:#3A1452}
.ribbon{position:absolute;left:0;right:0;text-align:center;z-index:4}
.ribbon span{display:inline-block;background:linear-gradient(90deg,#C2185B,#6A1B9A);border-radius:40px;padding:10px 30px;font-family:Montserrat;font-weight:800;font-size:26px;box-shadow:0 4px 12px rgba(0,0,0,.4)}
"""

TOP = '<div class="top"><div class="lg"><img src="brand/hkgt_logo.png"></div><div class="lg ig"><img src="img/iskcon_global.png"></div><div class="lg"><img src="brand/pk_logo.png"></div></div>'
BAR = (f'<div class="bar"><span class="book">{E(brand.CTA)}</span><span class="ph">{PHONE_SVG.format(w="38",c="#3A1452",s="")}{CONTACT["phone"]}</span>'
       f'<span class="web">{CONTACT["web1"]}<br>Kailash Manasa Sarovar Yatra 2027</span></div>')
STAMP = lambda st: brand.stamp("Premium Package", "5-Star", st, "★★★★★")


def full(img, pos, shade, title, foot=""):
    return (f'<img class="bg" src="{J(img)}" style="object-position:{pos}"><div class="sh" style="background:{shade}"></div>'
            + TOP + title + foot + STAMP("font-size:15px;right:34px;top:120px") + BAR)


POSTERS = []
# 1 Kailash darshan
POSTERS.append(("Kailash-Darshan", full("t11", "50% 40%", "linear-gradient(180deg,rgba(0,0,0,.35) 0%,transparent 30%,transparent 55%,rgba(20,6,40,.85) 88%)",
    '<div class="ttl" style="bottom:140px"><div class="k">Yatra 2027 · now booking</div><div class="h">Kailash</div><div class="s">Manasa Sarovar Yatra</div>'
    '<div class="l">Darshan of the abode of Lord Shiva</div></div>')))
# 2 Own group
POSTERS.append(("Our-Own-Group", full("t5", "50% 50%", "linear-gradient(180deg,rgba(20,6,40,.85) 0%,rgba(20,6,40,.2) 34%,transparent 55%,rgba(20,6,40,.8) 90%)",
    '<div class="ttl" style="top:150px"><div class="k">Our yatris · June 2026</div><div class="h" style="font-size:80px">Your own group</div>'
    '<div class="l">We never mix you with any other group</div></div>'
    '<div class="ttl" style="bottom:130px;text-align:center"><span class="pill">Led by ISKCON devotees · 10,000+ yatris served</span></div>')))
# 3 Dolma La
POSTERS.append(("Dolma-La", full("t3", "50% 30%", "linear-gradient(180deg,rgba(0,0,0,.45) 0%,transparent 28%,transparent 60%,rgba(20,6,40,.85) 90%)",
    '<div class="ttl" style="bottom:140px"><div class="k">18,600 ft · Dolma La Pass</div><div class="h" style="font-size:78px">You can do it too</div>'
    '<div class="l">Seasoned tour managers, oxygen &amp; full support at every step</div></div>')))
# 4 Lake Mansarovar
POSTERS.append(("Lake-Mansarovar", full("t12", "40% 50%", "linear-gradient(180deg,rgba(0,0,0,.3) 0%,transparent 30%,transparent 55%,rgba(10,30,70,.85) 90%)",
    '<div class="ttl" style="top:170px;text-align:center"><div class="s" style="font-size:70px">Lake</div><div class="h">Mansarovar</div>'
    '<div class="l">Holy bath, puja &amp; darshan with our group</div></div>')))
# 5 Rudrabhishekam
POSTERS.append(("Rudrabhishekam", full("a35", "50% 60%", "linear-gradient(180deg,rgba(20,6,40,.88) 0%,rgba(20,6,40,.35) 30%,transparent 50%,transparent 70%,rgba(20,6,40,.75) 92%)",
    '<div class="ttl" style="top:150px"><div class="k">At the shore of Lake Mansarovar</div><div class="h" style="font-size:84px">Rudrabhishekam</div>'
    '<div class="s">&amp; Yagya for every yatri</div></div>')))
# 6 Become a Kailashi
POSTERS.append(("Become-a-Kailashi", full("s7", "50% 30%", "linear-gradient(180deg,rgba(20,6,40,.2) 0%,transparent 45%,rgba(20,6,40,.92) 80%)",
    '<div class="ttl" style="bottom:140px;text-align:center"><div class="s" style="font-size:66px">Come home a</div><div class="h">Kailashi</div>'
    '<div class="l">‘I am a Kailashi’ certificate for every yatri</div></div>')))
# 7 Kirtan & satsang
POSTERS.append(("Kirtan-and-Satsang", full("s3", "50% 55%", "linear-gradient(180deg,rgba(0,0,0,.4) 0%,transparent 26%,transparent 55%,rgba(60,10,40,.88) 88%)",
    '<div class="ttl" style="bottom:140px"><div class="k">Not just a tour – a yatra</div><div class="h" style="font-size:80px">Kirtan, Puja</div>'
    '<div class="s">&amp; Satsang every day</div></div>')))
# 8 Collage of 9
g9 = ["t5", "t12", "t3", "a35", "t11", "a42", "t8", "s7", "a36"]
POSTERS.append(("Our-Yatris-Collage", '<div class="po2" style="position:absolute;inset:0;background:linear-gradient(180deg,#2A0D3D,#3A1452 60%,#1A0A2E)"></div>' + TOP
    + '<div class="ttl" style="top:108px;text-align:center"><div class="s" style="font-size:48px">Memories of</div><div class="h" style="font-size:60px">Our Kailash Yatra<br>June 2026</div></div>'
    + '<div class="grid" style="top:345px;height:805px;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr)">'
    + "".join(f'<img src="{J(k)}">' for k in g9) + '</div>'
    + '<div class="ribbon" style="top:1170px"><span>Now booking the 2027 batches · May to September</span></div>'
    + STAMP("font-size:12px;right:22px;top:150px") + BAR))
# 9 Polaroids
pol = [("t11", "Kailash", 60, 300, 440, 330, -6), ("t12", "Mansarovar", 560, 280, 440, 330, 5), ("t4", "Dolma La", 70, 700, 440, 330, 4),
       ("a36", "Our group", 570, 690, 440, 330, -4)]
POSTERS.append(("Polaroid-Memories", '<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#FFF3E0,#FFCC80 70%,#FF8A65)"></div>' + TOP
    + '<div class="ttl" style="top:120px;text-align:center;color:#3A1452;text-shadow:none"><div class="h" style="font-size:72px">Moments that stay forever</div></div>'
    + "".join(f'<div class="pol" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><img src="{J(k)}" style="width:{w}px;height:{h}px"><span>{c}</span></div>' for k, c, x, y, w, h, r in pol)
    + '<div class="ribbon" style="top:1150px"><span>Kailash Manasa Sarovar Yatra 2027 · with ISKCON devotees</span></div>'
    + STAMP("font-size:13px;right:24px;top:1010px") + BAR))
# 10 Split: group in hall + text
POSTERS.append(("Join-the-Family", f'<div style="position:absolute;inset:0;background:linear-gradient(160deg,#00695C,#004D40 60%,#002B25)"></div>' + TOP
    + f'<img src="{J("a40")}" style="position:absolute;left:0;right:0;top:130px;width:1080px;height:640px;object-fit:cover">'
    + '<div class="ttl" style="top:800px;text-align:center"><div class="s">Join our</div><div class="h">Yatra Family</div>'
    + '<div class="l">Our June 2026 yatris – one family on the path to Kailash</div><span class="pill">Next batches: May – September 2027</span></div>'
    + STAMP("font-size:14px;right:30px;top:700px") + BAR))

def write(posters, prefix="photo"):
    names = []
    for i, (n, body) in enumerate(posters, 1):
        f = f"{prefix}_{i:02d}.html"
        open(f, "w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="po">{body}</div></body></html>')
        names.append(f"{f}:{i:02d}-{n}")
    return " ".join(names)


if __name__ == "__main__":
    print(write(POSTERS))
