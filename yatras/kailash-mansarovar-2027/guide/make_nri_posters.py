# Kailash Manasa Sarovar 2027 – NRI photo posters (1080x1350), for both NRI routes. Little text, no dates or prices.
# Usage (cwd = guide/build): python3 ../make_nri_posters.py -> nri_<n>.html, prints the names
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_photo_posters as _M
from make_photo_posters import css, TOP, BAR, STAMP, full, write
from brand import HELI as HELI_SVG
from content import VISA_FREE

I = lambda k: f"img/{k}.jpg"
_M.J = I  # plain image keys
NVF = len(VISA_FREE)
css2 = css + """
.nri{display:inline-block;background:linear-gradient(90deg,#E91E63,#FF6F00);border-radius:40px;padding:8px 24px;font-family:Montserrat;font-weight:800;font-size:24px;letter-spacing:3px;text-shadow:none;box-shadow:0 4px 12px rgba(0,0,0,.35);color:#fff}
.two{position:absolute;left:26px;right:26px;top:350px;height:800px;display:grid;grid-template-columns:1fr 1fr;gap:16px}
.card{position:relative;border-radius:20px;overflow:hidden;box-shadow:0 8px 20px rgba(0,0,0,.45)}
.card img{width:100%;height:100%;object-fit:cover;display:block}
.card div{position:absolute;left:0;right:0;bottom:0;padding:60px 20px 22px;background:linear-gradient(180deg,transparent,rgba(0,0,0,.85));text-align:center}
.card b{display:block;font-family:Montserrat;font-weight:800;font-size:32px}.card span{display:block;font-size:22px;margin-top:6px;line-height:1.3}
.card svg{width:52px;height:32px;fill:#fff;vertical-align:-6px}
.big{font-family:Montserrat;font-weight:800;font-size:150px;line-height:1;color:#FFD54F}
.tick{list-style:none;padding:0;margin:18px 0 0;font-family:Montserrat;font-weight:700;font-size:30px;line-height:1.55}
"""
NRI = '<span class="nri">NRI BATCHES 2027</span>'
HS = HELI_SVG

P = []
# 1 Hero
P.append(("NRI-Kailash-Darshan", full("j_t11", "50% 40%", "linear-gradient(180deg,rgba(0,0,0,.35) 0%,transparent 30%,transparent 50%,rgba(20,6,40,.88) 86%)",
    f'<div class="ttl" style="bottom:140px">{NRI}<div class="h" style="margin-top:14px">Kailash</div><div class="s">Manasa Sarovar Yatra</div>'
    '<div class="l">Join from anywhere in the world</div></div>')))
# 2 Two ways
P.append(("NRI-Two-Ways-to-Kailash", '<div style="position:absolute;inset:0;background:linear-gradient(180deg,#2A0D3D,#4A148C 60%,#1A0A2E)"></div>' + TOP
    + f'<div class="ttl" style="top:118px;text-align:center">{NRI}<div class="h" style="font-size:72px;margin-top:10px">Two ways to Kailash</div></div>'
    + f'<div class="two"><div class="card"><img src="{I("simikot")}" style="object-position:30% 50%"><div><b>{HS} By Helicopter</b><span>Start from Lucknow<br>or Kathmandu</span></div></div>'
    + f'<div class="card"><img src="{I("j_t7")}"><div><b>🚌 Overland</b><span>Start from Kathmandu<br>5-star hotel</span></div></div></div>'
    + STAMP("font-size:12px;right:22px;top:150px") + BAR))
# 3 Visa-free
P.append(("NRI-Visa-Free-Countries", full("j_t12", "40% 50%", "linear-gradient(180deg,rgba(10,30,70,.9) 0%,rgba(10,30,70,.5) 40%,transparent 62%,rgba(10,30,70,.85) 92%)",
    f'<div class="ttl" style="top:140px">{NRI}<div class="big" style="margin-top:14px">{NVF}</div><div class="h" style="font-size:66px">countries visa-free</div>'
    '<div class="l">Passport holders of these countries go on a Kailash permit – no visa needed. We arrange it all.</div></div>')))
# 4 No TCS
P.append(("NRI-No-TCS", full("j_t5", "50% 50%", "linear-gradient(180deg,rgba(20,6,40,.9) 0%,rgba(20,6,40,.45) 40%,transparent 60%,rgba(20,6,40,.85) 92%)",
    f'<div class="ttl" style="top:140px">{NRI}<div class="h" style="font-size:96px;margin-top:14px">No TCS</div><div class="s">just 5% GST</div>'
    '<div class="l">Simple, transparent NRI pricing</div></div>')))
# 5 No age limit
P.append(("NRI-No-Age-Restriction", full("j_s6", "50% 40%", "linear-gradient(180deg,rgba(20,6,40,.85) 0%,rgba(20,6,40,.3) 34%,transparent 55%,rgba(20,6,40,.88) 90%)",
    f'<div class="ttl" style="top:140px">{NRI}<div class="h" style="font-size:80px;margin-top:14px">No age restriction</div>'
    '<div class="l">for foreign passport holders – with senior care at every step</div></div>')))
# 6 Free orientation
P.append(("NRI-Free-Orientation", full("j_s4", "50% 40%", "linear-gradient(180deg,rgba(20,6,40,.9) 0%,rgba(20,6,40,.4) 36%,transparent 55%,rgba(20,6,40,.88) 90%)",
    f'<div class="ttl" style="top:140px">{NRI}<div class="s" style="margin-top:12px">Free</div><div class="h" style="font-size:84px">Orientation</div>'
    '<div class="l">On Zoom, Google Meet or in person – decide after the call</div></div>')))
# 7 Rudrabhishekam
P.append(("NRI-Rudrabhishekam", full("j_a35", "50% 60%", "linear-gradient(180deg,rgba(20,6,40,.88) 0%,rgba(20,6,40,.3) 30%,transparent 50%,transparent 68%,rgba(20,6,40,.8) 92%)",
    f'<div class="ttl" style="top:140px">{NRI}<div class="h" style="font-size:80px;margin-top:12px">Rudrabhishekam</div>'
    '<div class="s">&amp; holy bath at Mansarovar for every yatri</div></div>')))
# 8 Worldwide family
P.append(("NRI-ISKCON-Worldwide-Family", full("a40" if False else "j_a40", "50% 50%", "linear-gradient(180deg,rgba(0,60,50,.92) 0%,rgba(0,60,50,.5) 36%,transparent 58%,rgba(0,40,35,.88) 90%)",
    f'<div class="ttl" style="top:140px">{NRI}<div class="s" style="margin-top:12px">Travel with</div><div class="h" style="font-size:76px">ISKCON\u2019s worldwide family</div>'
    '<div class="l">Trusted care from your first call to your return home</div></div>')))
# 9 Kailashi
P.append(("NRI-Come-Home-a-Kailashi", full("j_a37", "50% 25%", "linear-gradient(180deg,rgba(20,6,40,.2) 0%,transparent 45%,rgba(20,6,40,.92) 80%)",
    f'<div class="ttl" style="bottom:140px;text-align:center">{NRI}<div class="s" style="font-size:62px;margin-top:10px">Come home a</div><div class="h">Kailashi</div>'
    '<div class="l">‘I am a Kailashi’ certificate for every yatri</div></div>')))
# 10 Collage
g9 = ["j_t11", "j_t12", "j_t4", "j_a35", "p_heli", "j_t5", "j_s3", "j_t8", "j_s7"]
P.append(("NRI-Collage", '<div style="position:absolute;inset:0;background:linear-gradient(180deg,#2A0D3D,#3A1452 60%,#1A0A2E)"></div>' + TOP
    + f'<div class="ttl" style="top:112px;text-align:center">{NRI}<div class="h" style="font-size:60px;margin-top:8px">Kailash Manasa Sarovar</div></div>'
    + '<div class="grid" style="top:300px;height:850px;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr)">'
    + "".join(f'<img src="{I(k)}">' for k in g9) + '</div>'
    + '<div class="ribbon" style="top:1170px"><span>By helicopter or overland · May to September 2027</span></div>'
    + STAMP("font-size:12px;right:22px;top:140px") + BAR))

if __name__ == "__main__":
    _M.css = css2
    print(write(P, "nri"))
