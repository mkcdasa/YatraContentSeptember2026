# Kailash Manasa Sarovar 2027 – helicopter-route photo posters (1080x1350). Little text, no dates or prices.
# Big backgrounds use high-resolution photos only; the small helicopter / flight photos appear as framed tiles.
# Usage (cwd = guide/build): python3 ../make_heli_posters.py -> heli_<n>.html, prints the names
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_photo_posters import css, TOP, BAR, STAMP, full, write, J, E
from brand import HELI as HELI_SVG

I = lambda k: f"img/{k}.jpg"
import make_photo_posters as _M
_M.J = I  # full() takes plain image keys here (no j_ prefix)
css2 = css + """
.chip{display:inline-flex;align-items:center;gap:10px;background:linear-gradient(90deg,#00ACC1,#0277BD);border-radius:40px;padding:8px 24px;font-family:Montserrat;font-weight:800;font-size:24px;text-shadow:none;box-shadow:0 4px 12px rgba(0,0,0,.35)}
.chip svg{width:44px;height:28px;fill:#fff}
.legs{position:absolute;left:30px;right:30px;display:flex;justify-content:center;align-items:center;gap:8px;flex-wrap:wrap}
.legs span{background:#fff;color:#3A1452;border-radius:30px;padding:8px 16px;font-family:Montserrat;font-weight:800;font-size:21px;box-shadow:0 3px 8px rgba(0,0,0,.3)}
.legs i{font-style:normal;color:#FFD54F;font-size:26px;font-weight:800}
.step{position:relative;border-radius:18px;overflow:hidden;box-shadow:0 6px 16px rgba(0,0,0,.45)}
.step img{width:100%;height:100%;object-fit:cover;display:block}
.step b{position:absolute;left:0;right:0;bottom:0;padding:30px 14px 12px;font-family:Montserrat;font-weight:800;font-size:28px;background:linear-gradient(180deg,transparent,rgba(0,0,0,.8))}
.step em{position:absolute;top:12px;left:12px;width:46px;height:46px;border-radius:50%;background:#FFB300;color:#2A0D3D;font-style:normal;font-family:Montserrat;font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center}
"""
HSMALL = HELI_SVG.replace('class="hico"', 'style="width:34px;height:22px;fill:#fff;vertical-align:-4px"')
CHIP = f'<span class="chip">{HELI_SVG} By Helicopter</span>'
COMP = '<span class="pill">🎁 1 extra day + Ayodhya darshan complimentary*</span>'
NOTE = '<div style="position:absolute;bottom:104px;left:0;right:0;text-align:center;font-size:15px;opacity:.85;z-index:4">*complimentary buffer day, if we return on time</div>'


def pol(k, x, y, w, h, r, cap):
    return f'<div class="pol" style="left:{x}px;top:{y}px;transform:rotate({r}deg);z-index:3"><img src="{I(k)}" style="width:{w}px;height:{h}px"><span>{cap}</span></div>'


P = []
# 1 Kailash by Helicopter – mountain backdrop + two framed photos
P.append(("Kailash-by-Helicopter", full("simikot", "50% 60%", "linear-gradient(180deg,rgba(20,6,40,.85) 0%,rgba(20,6,40,.25) 32%,transparent 50%,rgba(20,6,40,.85) 92%)",
    f'<div class="ttl" style="top:140px"><div class="k">Yatra 2027 · now booking</div><div class="h">Kailash</div><div class="s">by Helicopter</div></div>'
    + pol("p_heli", 90, 640, 400, 272, -5, "Helicopter to Hilsa") + pol("p_airline", 560, 610, 400, 272, 4, "Flight to Simikot")
    + f'<div class="ttl" style="bottom:122px;text-align:center">{CHIP}</div>')))
# 2 Route map
P.append(("Route-by-Air", '<div style="position:absolute;inset:0;background:linear-gradient(180deg,#0D2A4A,#123E6B 55%,#0A1F38)"></div>' + TOP
    + '<div class="ttl" style="top:122px;text-align:center"><div class="s">Your route</div><div class="h" style="font-size:76px">to Mount Kailash</div></div>'
    + f'<img src="{I("p_route_heli")}" style="position:absolute;left:30px;top:385px;width:1020px;height:587px;object-fit:cover;border-radius:18px;box-shadow:0 8px 24px rgba(0,0,0,.5)">'
    + '<div class="legs" style="top:1000px"><span>🚗 Lucknow</span><i>›</i><span>Nepalgunj</span><i>›</i><span>✈️ Simikot</span><i>›</i><span>🚁 Hilsa</span><i>›</i><span>🚌 Purang</span></div>'
    + '<div class="legs" style="top:1070px"><span>🌊 Lake Mansarovar</span><i>›</i><span>Darchen</span><i>›</i><span>🥾 Kailash parikrama</span></div>'
    + STAMP("font-size:13px;right:26px;top:150px") + BAR))
# 3 Over the Himalaya
P.append(("Over-the-Himalaya", full("karnali", "50% 40%", "linear-gradient(180deg,rgba(0,0,0,.55) 0%,transparent 32%,transparent 58%,rgba(10,40,30,.88) 90%)",
    '<div class="ttl" style="bottom:140px"><div class="k">Karnali valley · Nepal</div><div class="h" style="font-size:80px">Over the Himalaya</div>'
    '<div class="l">Flight to Simikot and helicopter to Hilsa</div></div>')))
# 4 Four steps
steps = [("p_airline", "Fly to Simikot"), ("p_heli", "Helicopter to Hilsa"), ("j_t12", "Holy bath at Mansarovar"), ("j_t4", "Kailash parikrama")]
P.append(("Four-Steps-to-Kailash", '<div style="position:absolute;inset:0;background:linear-gradient(180deg,#4A148C,#311B92 60%,#1A0A2E)"></div>' + TOP
    + '<div class="ttl" style="top:118px;text-align:center"><div class="s">Four steps</div><div class="h" style="font-size:80px">to Kailash</div></div>'
    + '<div class="grid" style="top:350px;height:800px;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:16px">'
    + "".join(f'<div class="step"><img src="{I(k)}"><em>{n}</em><b>{t}</b></div>' for n, (k, t) in enumerate(steps, 1)) + '</div>'
    + f'<div class="ribbon" style="top:1170px"><span>{HSMALL} Kailash Manasa Sarovar Yatra 2027 by Helicopter</span></div>'
    + STAMP("font-size:13px;right:24px;top:140px") + BAR))
# 5 Fly to the abode of Shiva
P.append(("Fly-to-Kailash", full("j_t11", "50% 40%", "linear-gradient(180deg,rgba(0,0,0,.35) 0%,transparent 30%,transparent 55%,rgba(20,6,40,.88) 88%)",
    f'<div class="ttl" style="bottom:140px"><div class="k">Darshan of Mount Kailash</div><div class="h" style="font-size:84px">Fly to the abode</div>'
    f'<div class="s">of Lord Shiva</div><div style="margin-top:14px">{CHIP}</div></div>')))
# 6 Mansarovar
P.append(("Mansarovar-Rudrabhishekam", full("j_a35", "50% 60%", "linear-gradient(180deg,rgba(20,6,40,.88) 0%,rgba(20,6,40,.3) 30%,transparent 50%,transparent 68%,rgba(20,6,40,.8) 92%)",
    f'<div class="ttl" style="top:150px"><div class="k">Lake Mansarovar</div><div class="h" style="font-size:80px">Rudrabhishekam</div>'
    f'<div class="s">&amp; holy bath for every yatri</div></div><div class="ttl" style="bottom:126px;text-align:center">{CHIP}</div>')))
# 7 Parikrama with support
P.append(("Parikrama-with-Support", full("j_t4", "50% 30%", "linear-gradient(180deg,rgba(0,0,0,.45) 0%,transparent 28%,transparent 58%,rgba(20,6,40,.88) 90%)",
    '<div class="ttl" style="bottom:140px"><div class="k">Dolma La Pass · 18,600 ft</div><div class="h" style="font-size:76px">Complete the parikrama</div>'
    '<div class="l">Seasoned tour managers, oxygen &amp; full support at every step</div></div>')))
# 8 Kailashi
P.append(("Come-Home-a-Kailashi", full("j_a41", "50% 25%", "linear-gradient(180deg,rgba(20,6,40,.2) 0%,transparent 45%,rgba(20,6,40,.92) 80%)",
    '<div class="ttl" style="bottom:140px;text-align:center"><div class="s" style="font-size:66px">Come home a</div><div class="h">Kailashi</div>'
    '<div class="l">‘I am a Kailashi’ certificate for every yatri</div></div>')))
# 9 Collage
g9 = ["p_heli", "j_t11", "p_simikot_rw", "j_t12", "j_t3", "j_a35", "p_hilsa_bridge", "j_t8", "j_a36"]
P.append(("Helicopter-Yatra-Collage", '<div style="position:absolute;inset:0;background:linear-gradient(180deg,#0D2A4A,#123E6B 60%,#0A1F38)"></div>' + TOP
    + '<div class="ttl" style="top:108px;text-align:center"><div class="s" style="font-size:48px">Kailash Manasa Sarovar Yatra</div><div class="h" style="font-size:66px">by Helicopter</div></div>'
    + '<div class="grid" style="top:300px;height:850px;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr)">'
    + "".join(f'<img src="{I(k)}">' for k in g9) + '</div>'
    + '<div class="ribbon" style="top:1170px"><span>Now booking the 2027 batches · May to September</span></div>'
    + STAMP("font-size:12px;right:22px;top:140px") + BAR))
# 10 Own group + complimentary day
P.append(("Own-Group-and-Ayodhya", full("j_a36", "50% 50%", "linear-gradient(180deg,rgba(20,6,40,.85) 0%,rgba(20,6,40,.2) 34%,transparent 52%,rgba(20,6,40,.85) 88%)",
    f'<div class="ttl" style="top:150px"><div class="k">By helicopter via Lucknow</div><div class="h" style="font-size:80px">Your own group</div>'
    f'<div class="l">We never mix you with any other group</div></div><div class="ttl" style="bottom:140px;text-align:center">{COMP}</div>' + NOTE)))

if __name__ == "__main__":
    import make_photo_posters as M
    M.css = css2
    print(M.write(P, "heli"))
