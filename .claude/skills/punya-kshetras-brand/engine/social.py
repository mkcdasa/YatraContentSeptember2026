# Social posters (Instagram / Facebook / WhatsApp) – world-class layouts, Tailwind colours only.
# Usage (run by social.sh, cwd = <workdir>/social-build):  python3 social.py <workdir>/social.py
# The spec file defines YATRA (footer line) and POSTERS (list of dicts). See reference/social-posters.md.
import html, json, os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand
from brand import CONTACT, PHONE_SVG
from tw import tw

E = html.escape
SIZES = {"feed": (1080, 1350), "square": (1080, 1080), "story": (1080, 1920)}
# Safe zones: Instagram/WhatsApp stories cover ~250 px at the top and ~300 px at the bottom with UI.
SAFE = {"feed": (0, 0), "square": (0, 0), "story": (230, 270)}

# ---- Themes: every colour is a Tailwind token ----------------------------------------------------------
# bg: gradient stops (top -> bottom); ink/muted: text; accent: kicker chip, numbers; accent2: script line;
# on_accent: text on the accent chip; cta: Book Now gradient; scrim: photo shade; bar/bar_ink: footer card.
THEMES = {
 "midnight": dict(bg=["indigo-950", "violet-950", "slate-950"], ink="white", muted="indigo-200", accent="amber-400",
                  accent2="amber-200", on_accent="stone-950", cta=["rose-600", "orange-500"], scrim="indigo-950",
                  glass="white", bar="white", bar_ink="indigo-950", light=False),
 "saffron":  dict(bg=["orange-50", "amber-100", "orange-100"], ink="stone-900", muted="stone-600", accent="rose-700",
                  accent2="orange-600", on_accent="white", cta=["rose-600", "orange-500"], scrim="stone-950",
                  glass="orange-900", bar="stone-900", bar_ink="white", light=True),
 "himalaya": dict(bg=["sky-950", "slate-900", "slate-950"], ink="white", muted="sky-200", accent="cyan-300",
                  accent2="amber-300", on_accent="slate-950", cta=["orange-500", "amber-500"], scrim="slate-950",
                  glass="white", bar="white", bar_ink="slate-900", light=False),
 "lotus":    dict(bg=["rose-50", "pink-100", "fuchsia-100"], ink="rose-950", muted="rose-800", accent="fuchsia-700",
                  accent2="rose-600", on_accent="white", cta=["fuchsia-600", "rose-500"], scrim="rose-950",
                  glass="rose-900", bar="rose-950", bar_ink="white", light=True),
 "tulsi":    dict(bg=["emerald-950", "teal-950", "slate-950"], ink="white", muted="emerald-200", accent="lime-300",
                  accent2="amber-300", on_accent="emerald-950", cta=["amber-500", "orange-500"], scrim="emerald-950",
                  glass="white", bar="white", bar_ink="emerald-950", light=False),
 "maroon":   dict(bg=["rose-950", "red-950", "stone-950"], ink="white", muted="rose-200", accent="amber-300",
                  accent2="amber-200", on_accent="rose-950", cta=["amber-400", "orange-500"], scrim="rose-950",
                  glass="white", bar="amber-50", bar_ink="rose-950", light=False),
}


def theme_css(t):
    c = lambda k: tw(t[k])
    return (f"--bg:linear-gradient(165deg,{','.join(tw(x) for x in t['bg'])});--bg0:{tw(t['bg'][0])};--ink:{c('ink')};--muted:{c('muted')};"
            f"--accent:{c('accent')};--accent2:{c('accent2')};--on-accent:{c('on_accent')};"
            f"--cta:linear-gradient(90deg,{tw(t['cta'][0])},{tw(t['cta'][1])});--bar:{c('bar')};--bar-ink:{c('bar_ink')};"
            f"--glass:{tw(t['glass'], .1)};--glass-line:{tw(t['glass'], .22)};--scrim:{tw(t['scrim'], .92)};--scrim0:{tw(t['scrim'], 0)};"
            f"--scrim5:{tw(t['scrim'], .55)};--glow:{tw(t['accent'], .22)};--accent-soft:{tw(t['accent'], .16)}")


CSS = """
html,body{margin:0;background:#000}
.po{position:relative;overflow:hidden;color:var(--ink);background:var(--bg);font-family:Poppins,sans-serif}
.po *{box-sizing:border-box}
.ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
/* header: three brand logos on white pills */
.hd{position:absolute;left:40px;right:40px;display:flex;justify-content:space-between;align-items:center;z-index:20}
.lg{background:#fff;border-radius:18px;padding:8px 14px;box-shadow:0 6px 18px rgba(2,6,23,.28)}.lg img{height:52px;display:block}.lg.c img{height:60px}
/* footer: floating white card */
.ft{position:absolute;left:32px;right:32px;height:108px;border-radius:30px;background:var(--bar);color:var(--bar-ink);z-index:20;
    display:flex;align-items:center;justify-content:space-between;padding:0 22px 0 16px;box-shadow:0 14px 40px rgba(2,6,23,.35)}
.cta{background:var(--cta);color:#fff;border-radius:999px;padding:16px 28px;font:800 24px Montserrat,sans-serif;white-space:nowrap;box-shadow:0 6px 16px rgba(2,6,23,.25)}
.tel{font:800 44px Montserrat,sans-serif;display:flex;align-items:center;gap:12px;white-space:nowrap;letter-spacing:.01em}
.web{font:600 17px/1.45 Montserrat,sans-serif;text-align:right;white-space:nowrap;opacity:.85}
/* type scale: kicker 22 · body 30 · script 64 · title 96-140 */
.kick{display:inline-flex;align-items:center;gap:10px;background:var(--accent);color:var(--on-accent);border-radius:999px;padding:11px 24px;
      font:800 22px Montserrat,sans-serif;letter-spacing:.16em;text-transform:uppercase}
.ttl{font:800 120px/0.98 'Playfair Display',serif;letter-spacing:-.02em;margin:22px 0 0}
.scr{font:400 66px/1.1 'Great Vibes',cursive;color:var(--accent2);margin-top:4px}
.lin{font:500 30px/1.4 Poppins,sans-serif;color:var(--muted);margin-top:18px;max-width:900px}
.chips{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.chip{background:var(--glass);border:1.5px solid var(--glass-line);border-radius:999px;padding:12px 22px;font:700 22px Montserrat,sans-serif;backdrop-filter:blur(8px)}
.stack{position:absolute;left:64px;right:64px;z-index:10}
.mid{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}.mid.l{align-items:flex-start;text-align:left}
.shadow{text-shadow:0 4px 22px rgba(2,6,23,.55)}
:lang(te) .po *,:lang(hi) .po *,:lang(kn) .po *,:lang(ta) .po *{letter-spacing:0!important}
:lang(te) .ttl,:lang(hi) .ttl,:lang(kn) .ttl,:lang(ta) .ttl{line-height:1.25}
/* split */
.sp-photo{position:absolute;left:0;right:0;top:0;clip-path:ellipse(115% 100% at 50% 0%)}
.sp-photo::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,var(--scrim5),var(--scrim0) 30%)}
.pts{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:26px}
.pt{display:flex;align-items:center;gap:14px;background:var(--glass);border:1.5px solid var(--glass-line);border-radius:22px;padding:14px 16px;font:600 23px/1.3 Poppins,sans-serif}
.pt i{flex:none;width:54px;height:54px;border-radius:16px;background:var(--accent-soft);display:flex;align-items:center;justify-content:center;font-style:normal;font-size:28px}
.price{display:flex;align-items:baseline;gap:16px;margin-top:24px;flex-wrap:wrap}
.price b{font:800 76px 'Playfair Display',serif;color:var(--accent)}.price span{font:600 22px/1.35 Montserrat,sans-serif;color:var(--muted)}
/* mosaic */
.mz{position:absolute;left:40px;right:40px;display:grid;gap:14px;z-index:5}
.mz>div{position:relative;min-height:0;min-width:0;border-radius:28px;overflow:hidden;box-shadow:0 10px 30px rgba(2,6,23,.35)}
.mz img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
/* stat */
.glow{position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,var(--glow),transparent 60%)}
.num{font:900 250px/0.9 'Playfair Display',serif;letter-spacing:-.04em;background:linear-gradient(180deg,var(--accent2),var(--accent));
     -webkit-background-clip:text;background-clip:text;color:transparent}
.lbl{font:800 40px/1.2 Montserrat,sans-serif;letter-spacing:.08em;text-transform:uppercase;margin-top:10px}
.strip{position:absolute;left:40px;right:40px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px;z-index:5}
.strip img{width:100%;height:100%;min-height:0;object-fit:cover;border-radius:26px;display:block}
/* quote */
.qm{position:absolute;font:900 520px/1 'Playfair Display',serif;color:var(--accent);opacity:.14;left:40px;z-index:1}
.qt{font:italic 600 54px/1.32 'Playfair Display',serif}
.qs{font:800 22px Montserrat,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin-top:28px}
.ring{width:300px;height:300px;border-radius:50%;padding:8px;background:conic-gradient(var(--accent),var(--accent2),var(--accent));box-shadow:0 18px 40px rgba(2,6,23,.35)}
.ring img{width:100%;height:100%;border-radius:50%;object-fit:cover;display:block;border:6px solid var(--bg0)}
/* dates */
.dg{display:grid;gap:14px;margin-top:30px;width:100%}
.dc{background:var(--glass);border:1.5px solid var(--glass-line);border-radius:24px;padding:16px 18px;text-align:center}
.dc small{display:block;font:800 18px Montserrat,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
.dc b{display:block;font:800 44px/1.1 'Playfair Display',serif;margin-top:4px}.dc span{display:block;font:500 19px Poppins,sans-serif;color:var(--muted);margin-top:4px}
.dc.hi{background:linear-gradient(135deg,#fde68a,#fbbf24 55%,#f59e0b);border-color:#fef3c7;color:#1c1917;box-shadow:0 0 0 3px rgba(255,255,255,.7),0 10px 26px rgba(245,158,11,.45)}
.dc.hi small{color:#9f1239}.dc.hi span{color:#44403c}
.note{margin-top:22px;font:700 24px Montserrat,sans-serif;color:var(--muted)}
/* offer ticket */
.tk{position:relative;display:inline-block;background:#fff;color:#1c1917;border-radius:28px;padding:30px 60px;margin-top:34px;
    -webkit-mask:radial-gradient(circle 22px at 0 50%,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 22px at 100% 50%,transparent 98%,#000) right/51% 100% no-repeat;
    box-shadow:0 18px 40px rgba(2,6,23,.4)}
.tk b{display:block;font:800 40px 'Playfair Display',serif;color:#be123c}.tk span{display:block;font:700 24px Montserrat,sans-serif;margin-top:6px;color:#44403c}
.big{font:900 150px/0.92 'Playfair Display',serif;letter-spacing:-.03em;margin-top:26px}
.big em{font-style:normal;background:linear-gradient(90deg,var(--accent),var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent}

/* ---- image-first: shared info blocks ---- */
.mo{display:flex;justify-content:center;flex-wrap:wrap;gap:10px}
.mo span{font:800 21px Montserrat,sans-serif;letter-spacing:.14em;text-transform:uppercase;padding:9px 16px;border-radius:999px}
.rt{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.rt>div{border-radius:24px;padding:14px 18px;display:flex;align-items:center;gap:14px;min-width:0}
.rt i{font-style:normal;font-size:40px;flex:none}
.rt small{display:block;font:800 18px Montserrat,sans-serif;letter-spacing:.12em;text-transform:uppercase}
.rt b{display:block;font:800 44px/1.05 'Playfair Display',serif;white-space:nowrap}
.rt em{display:block;font:600 16px Montserrat,sans-serif;font-style:normal;opacity:.8;white-space:nowrap}
.tax{font:600 17px Montserrat,sans-serif;opacity:.8;text-align:center;margin-top:8px}
/* classic */
.cl-ph{position:absolute;left:44px;right:44px;overflow:hidden;z-index:2;
       box-shadow:0 0 0 6px var(--bg0),0 0 0 9px var(--accent),0 24px 50px rgba(2,6,23,.45)}
.cl-ph.arch{border-radius:520px 520px 30px 30px}.cl-ph.frame{border-radius:30px}
.cl{position:absolute;left:52px;right:52px;z-index:10;text-align:center}
.cl .ttl{margin:0;text-align:center}.cl .scr{margin-top:0}
.orn{display:flex;align-items:center;justify-content:center;gap:14px;color:var(--accent);margin:10px 0 12px;font-size:20px}
.orn:before,.orn:after{content:"";height:2px;width:140px;background:linear-gradient(90deg,transparent,var(--accent))}.orn:after{transform:scaleX(-1)}
.cl .mo span{color:var(--accent);border:1.5px solid var(--glass-line);padding:7px 14px}
.cl .rt>div{background:var(--glass);border:1.5px solid var(--glass-line);text-align:left}
.cl .rt small{color:var(--accent)}
/* trendy */
.tr-sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(2,6,23,.55) 0%,rgba(2,6,23,0) 20%,rgba(2,6,23,0) 50%,rgba(2,6,23,.78) 80%)}
.tr{position:absolute;left:40px;right:40px;z-index:10;color:#fff}
.gl{background:rgba(255,255,255,.14);border:1.5px solid rgba(255,255,255,.32);backdrop-filter:blur(18px) saturate(1.3);-webkit-backdrop-filter:blur(18px)}
.tr .mo span{background:rgba(255,255,255,.16);border:1.5px solid rgba(255,255,255,.35);backdrop-filter:blur(10px)}
.tr .mo span.on{background:var(--accent);color:var(--on-accent);border-color:transparent}
.tr .rt>div{color:#fff}.tr .rt small{color:var(--accent2)}
.tr .rt>div.solid{background:#fff;color:#0f172a;border:0}.tr .rt>div.solid small{color:#be123c}
.huge{font:900 168px/0.86 'Playfair Display',serif;letter-spacing:-.03em;color:#fff;text-shadow:0 8px 40px rgba(2,6,23,.45)}
.outl{color:var(--accent);font-family:'Great Vibes',cursive;font-weight:400;letter-spacing:0;line-height:1.1}
.stk{position:absolute;z-index:12;background:var(--accent);color:var(--on-accent);border-radius:22px;padding:14px 22px;
     font:800 24px/1.15 Montserrat,sans-serif;text-align:center;box-shadow:0 12px 30px rgba(2,6,23,.4)}
.stk b{display:block;font:900 40px 'Playfair Display',serif}
"""

# Fit: shrink text so nothing overflows the canvas, its box, the footer or the round stamp (works for every language).
FIT = """window.__fit=document.fonts.ready.then(()=>{
 const P=document.querySelector('.po'),R=P.getBoundingClientRect(),fs=e=>parseFloat(getComputedStyle(e).fontSize);
 const txt=e=>[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
 const ft=P.querySelector('.ft'),fb=ft?ft.getBoundingClientRect().top-24:R.bottom-24;
 // footer: one line, shrink the Book Now pill until the card fits
 if(ft){const c=ft.querySelector('.cta'),w=ft.querySelector('.web'),t=ft.querySelector('.tel');const over=()=>{const kids=[...ft.children].map(x=>x.getBoundingClientRect());return ft.scrollWidth>ft.clientWidth+1||kids.some((r,i)=>i&&r.left<kids[i-1].right+14);};let g=0;while(over()&&g++<40&&fs(w)>12)w.style.fontSize=(fs(w)-1)+'px';g=0;while(over()&&g++<40&&fs(c)>18)c.style.fontSize=(fs(c)-1)+'px';g=0;while(over()&&g++<40&&fs(t)>30)t.style.fontSize=(fs(t)-1)+'px';}
 // titles: at most data-fit lines and never wider than their box
 for(const e of P.querySelectorAll('[data-fit]')){const n=+e.dataset.fit;let k=0;
  const lh=()=>parseFloat(getComputedStyle(e).lineHeight)||fs(e)*1.1;
  while((e.scrollWidth>e.clientWidth+1||e.getBoundingClientRect().height>n*lh()+4)&&k++<80&&fs(e)>20)e.style.fontSize=(fs(e)*0.97)+'px';}
 // the text stack must end above the footer (and the photo strip, if any)
 const lim=P.querySelector('.strip,.mzb');const stop=Math.min(fb,lim?lim.getBoundingClientRect().top-20:fb);
 for(const s of P.querySelectorAll('.stack.up')){const els=[...s.querySelectorAll('*')].filter(txt),b=els.map(fs);let f=1;
  const over=()=>{const r=s.getBoundingClientRect(),k=[...s.children].map(c=>c.getBoundingClientRect());
   const lo=Math.min(...k.map(x=>x.top)),hi=Math.max(...k.map(x=>x.bottom));return hi>Math.min(stop,s.classList.contains('mid')?r.bottom+2:1e9)||(s.classList.contains('mid')&&lo<r.top-2);};
  while(over()&&f>0.6){f-=0.03;els.forEach((e,i)=>e.style.fontSize=(b[i]*f)+'px');}}
 // headlines must not run under the round premium stamp
 const sp=P.querySelector('.pstamp');if(sp){const r=sp.getBoundingClientRect();
  const hit=e=>{const g=document.createRange();g.selectNodeContents(e);return [...g.getClientRects()].some(x=>x.right>r.left-8&&x.left<r.right&&x.bottom>r.top&&x.top<r.bottom);};
  for(const e of [...P.querySelectorAll('.stack *')].filter(txt)){const b=fs(e);let k=0;while(hit(e)&&k++<60&&fs(e)>b*0.6)e.style.fontSize=(fs(e)-1)+'px';}}
 // last guard: no text line outside the canvas
 for(const e of [...P.querySelectorAll('*')].filter(txt)){let k=0;const g=document.createRange();
  while(k++<40&&fs(e)>12){g.selectNodeContents(e);const r=g.getBoundingClientRect();if(r.left>=R.left+20&&r.right<=R.right-20)break;e.style.fontSize=(fs(e)-1)+'px';}}
});"""


def header(top):
    return (f'<div class="hd" style="top:{top}px"><div class="lg"><img src="brand/hkgt_logo.png"></div>'
            f'<div class="lg c"><img src="brand/iskcon_global.png"></div><div class="lg"><img src="brand/pk_logo.png"></div></div>')


def footer(bottom, line):
    web = f'{CONTACT["web1"]}<br>{E(line)}' if line else f'{CONTACT["web1"]}<br>{CONTACT["web2"]}'
    return (f'<div class="ft" style="bottom:{bottom}px"><span class="cta">{E(brand.CTA)}</span>'
            f'<span class="tel">{PHONE_SVG.format(w="40", c="currentColor", s="")}{CONTACT["phone"]}</span><span class="web">{web}</span></div>')


def head_block(p, title_px=120, lines=2):
    out = ""
    if p.get("kicker"): out += f'<span class="kick">{E(p["kicker"])}</span>'
    if p.get("title"): out += f'<div class="ttl" data-fit="{lines}" style="font-size:{p.get("title_px", title_px)}px">{E(p["title"])}</div>'
    if p.get("script"): out += f'<div class="scr" data-fit="2">{E(p["script"])}</div>'
    if p.get("line"): out += f'<div class="lin">{E(p["line"])}</div>'
    return out


def chips(p):
    return f'<div class="chips">{"".join(f"<span class=chip>{E(c)}</span>" for c in p.get("chips", []))}</div>' if p.get("chips") else ""


def img(src, pos="50% 50%", cls="ph", style=""):
    return f'<img class="{cls}" src="img/{src}" style="object-position:{pos};{style}">'


def stamp(p, top):
    if p.get("stamp") is False: return ""
    s = p.get("stamp") or {}
    return brand.stamp(s.get("main", brand.PREMIUM_PKG), s.get("top", "★"), f"font-size:15px;right:44px;top:{top}px", s.get("bottom", "★ ★ ★"))


# ---- Layouts ---------------------------------------------------------------------------------------------
def L_hero(p, W, H, T, B):
    a = p.get("align", "bottom"); fb = B + 108 + 32 + 40
    pos = f"bottom:{fb}px" if a == "bottom" else f"top:{T + 150}px"
    shade = ("linear-gradient(180deg,var(--scrim5) 0%,var(--scrim0) 22%,var(--scrim0) 42%,var(--scrim) 82%)" if a == "bottom" else
             "linear-gradient(180deg,var(--scrim) 0%,var(--scrim5) 30%,var(--scrim0) 55%,var(--scrim0) 75%,var(--scrim5) 100%)")
    return (img(p["photo"], p.get("pos", "50% 50%")) + f'<div class="ph" style="background:{shade}"></div>'
            + f'<div class="stack shadow" style="{pos};color:#fff;--muted:rgba(255,255,255,.86)">{head_block(p, 132)}{chips(p)}</div>')


def L_split(p, W, H, T, B):
    ph = int(H * p.get("photo_share", .5))
    pts = "".join(f'<div class="pt"><i>{E(e)}</i><span>{E(t)}</span></div>' for e, t in p.get("points", []))
    pr = p.get("price")
    price = f'<div class="price"><b>{E(pr[0])}</b><span>{E(pr[1])}</span></div>' if pr else ""
    return (f'<div class="sp-photo" style="height:{ph}px">{img(p["photo"], p.get("pos", "50% 50%"))}</div>'
            + f'<div class="stack up" style="top:{ph + 10}px">{head_block(p, 96)}{f"<div class=pts>{pts}</div>" if pts else ""}{price}</div>')


def L_mosaic(p, W, H, T, B):
    ph = p["photos"]; n = len(ph)
    areas = {3: ("'a a b' 'a a c'", "1fr 1fr 1fr", "1fr 1fr"), 4: ("'a a b' 'a a c' 'd d c'", "1fr 1fr 1fr", "1fr 1fr .8fr"),
             5: ("'a a b' 'a a c' 'd e e'", "1fr 1fr 1fr", "1fr 1fr 1fr"), 6: ("'a a b' 'a a c' 'd e f'", "1fr 1fr 1fr", "1fr 1fr 1fr")}[n]
    top = T + 430 + (70 if p.get("line") else 0)
    cells = "".join(f'<div style="grid-area:{"abcdef"[i]}">{img(s, "50% 50%", "x")}</div>' for i, s in enumerate(ph))
    return ('<div class="glow"></div>' + f'<div class="stack up" style="top:{T + 116}px">{head_block(p, 92, 1)}</div>'
            + f'<div class="mz mzb" style="top:{top}px;bottom:{B + 108 + 32 + 24}px;grid-template-areas:{areas[0]};grid-template-columns:{areas[1]};grid-template-rows:{areas[2]}">{cells}</div>')


def band(T, B, extra=0):
    "top/bottom of the free area between the logo row (and stamp) and the footer card"
    return f"top:{T + 150}px;bottom:{B + 108 + 32 + 30 + extra}px"


def L_stat(p, W, H, T, B):
    strip = ""
    if p.get("photos"):
        sh = 300 if H > 1100 else 220
        strip = f'<div class="strip" style="bottom:{B + 108 + 32 + 24}px;height:{sh}px">{"".join(img(s, "50% 50%", "x") for s in p["photos"][:3])}</div>'
    return ('<div class="glow"></div>' + f'<div class="stack up mid" style="{band(T, B, (330 if H > 1100 else 250) if p.get("photos") else 0)}">'
            + (f'<span class="kick">{E(p["kicker"])}</span>' if p.get("kicker") else "")
            + f'<div class="num" data-fit="1">{E(p["number"])}</div><div class="lbl" data-fit="2">{E(p["label"])}</div>'
            + (f'<div class="lin" style="margin:18px auto 0">{E(p["line"])}</div>' if p.get("line") else "") + '</div>' + strip)


def L_quote(p, W, H, T, B):
    ring = f'<div class="ring" style="margin:0 auto 36px">{img(p["photo"], p.get("pos", "50% 30%"), "x")}</div>' if p.get("photo") else ""
    return ('<div class="glow"></div>' + f'<div class="qm" style="top:{T + 60}px">“</div>'
            + f'<div class="stack up mid" style="{band(T, B)}">{ring}'
            + (f'<span class="kick">{E(p["kicker"])}</span><div style="height:28px"></div>' if p.get("kicker") else "")
            + f'<div class="qt">{E(p["quote"])}</div><div class="qs">{E(p["source"])}</div></div>')


def L_dates(p, W, H, T, B):
    d = p["dates"]; cols = p.get("cols") or (2 if len(d) <= 4 else 3 if len(d) <= 9 else 4)
    cards = "".join(f'<div class="dc{" hi" if (x[3] if len(x) > 3 else False) else ""}"><small>{E(x[0])}</small><b>{E(x[1])}</b>'
                    f'{f"<span>{E(x[2])}</span>" if len(x) > 2 and x[2] else ""}</div>' for x in d)
    return ('<div class="glow"></div>' + f'<div class="stack up mid l" style="{band(T, B)}">{head_block(p, 92, 2)}'
            + f'<div class="dg" style="grid-template-columns:repeat({cols},1fr)">{cards}</div>'
            + (f'<div class="note">{E(p["note"])}</div>' if p.get("note") else "") + '</div>')


def L_offer(p, W, H, T, B):
    bg = (img(p["photo"], p.get("pos", "50% 50%"), "ph", "opacity:.32;filter:saturate(1.2)") if p.get("photo") else "") + '<div class="glow"></div>'
    big = E(p["big"]).replace("[", "<em>").replace("]", "</em>")
    tk = p.get("ticket")
    return (bg + f'<div class="stack up mid" style="{band(T, B)}">'
            + (f'<span class="kick">{E(p["kicker"])}</span>' if p.get("kicker") else "")
            + f'<div class="big" data-fit="3">{big}</div>'
            + (f'<div class="lin" style="margin:22px auto 0">{E(p["line"])}</div>' if p.get("line") else "")
            + (f'<div class="tk"><b>{E(tk[0])}</b><span>{E(tk[1])}</span></div>' if tk else "") + '</div>')


def months(p, on=()):
    return '<div class="mo">' + "".join(f'<span class="{"on" if i in on else ""}">{E(x)}</span>' for i, x in enumerate(p["months"])) + '</div>'


def routes(p, solid=()):
    return '<div class="rt">' + "".join(
        f'<div class="{"solid" if i in solid else "gl"}"><i>{E(r[0])}</i><span><small>{E(r[1])}</small><b>{E(r[2])}</b>'
        f'{f"<em>{E(r[3])}</em>" if len(r) > 3 and r[3] else ""}</span></div>' for i, r in enumerate(p["routes"])) + '</div>'


def L_classic(p, W, H, T, B):
    "Image-first classic: framed / arched photo on a rich background, serif title, months, two route prices."
    ftop = B + 108 + 32 + 26                      # space kept for the footer card
    info = 330 if H > 1100 else 300               # height of the text block under the photo
    ph_top, ph_bot = T + 128, H - ftop - info
    return (f'<div class="cl-ph {p.get("frame", "arch")}" style="top:{ph_top}px;height:{ph_bot - ph_top}px">{img(p["photo"], p.get("pos", "50% 50%"))}</div>'
            f'<div class="stack up cl" style="top:{ph_bot + 22}px;bottom:{ftop}px;display:flex;flex-direction:column;justify-content:space-between">'
            f'<div><div class="ttl" data-fit="1" style="font-size:{p.get("title_px", 78)}px">{E(p["title"])}</div>'
            + (f'<div class="scr" data-fit="1" style="font-size:46px">{E(p["script"])}</div>' if p.get("script") else "")
            + f'<div class="orn">✦ {E(p.get("ornament", ""))} ✦</div>{months(p)}</div>'
            f'<div>{routes(p)}' + (f'<div class="tax">{E(p["tax"])}</div>' if p.get("tax") else "") + '</div></div>')


def L_trendy(p, W, H, T, B):
    "Image-first trendy: full-bleed photo; look = glass | bold | sticker."
    look = p.get("look", "glass"); ftop = B + 108 + 32 + 20
    out = img(p["photo"], p.get("pos", "50% 50%")) + '<div class="tr-sh"></div>'
    if look == "bold":
        out += (f'<div class="stack tr" style="top:{T + 150}px">' + (f'<span class="kick">{E(p["kicker"])}</span>' if p.get("kicker") else "")
                + f'<div class="huge" data-fit="1" style="margin-top:14px">{E(p["title"])}</div>'
                + (f'<div class="huge outl" data-fit="1" style="font-size:120px">{E(p["title2"])}</div>' if p.get("title2") else "") + '</div>')
    else:
        out += (f'<div class="stack tr" style="top:{T + 150}px">' + (f'<span class="kick">{E(p["kicker"])}</span>' if p.get("kicker") else "")
                + f'<div class="ttl shadow" data-fit="1" style="font-size:{p.get("title_px", 104)}px;margin-top:14px">{E(p["title"])}</div>'
                + (f'<div class="scr shadow" data-fit="1">{E(p["script"])}</div>' if p.get("script") else "") + '</div>')
    if look == "sticker":
        st = p.get("sticker", ("", ""))
        out += f'<div class="stk" style="right:52px;top:{int(H * .47)}px;transform:rotate(-6deg)"><b>{E(st[0])}</b>{E(st[1])}</div>'
    solid = (0, 1) if look == "sticker" else ()
    panel = "gl" if look == "glass" else ""
    out += (f'<div class="stack up tr {panel}" style="bottom:{ftop}px;{"border-radius:30px;padding:20px 20px 16px" if panel else ""}">'
            f'{months(p, on=range(9) if look == "bold" else ())}<div style="height:14px"></div>{routes(p, solid)}'
            + (f'<div class="tax">{E(p["tax"])}</div>' if p.get("tax") else "") + '</div>')
    return out


LAYOUTS = {k[2:]: v for k, v in globals().items() if k.startswith("L_")}


# ---- Translation ----------------------------------------------------------------------------------------
TEXT_KEYS = {"months", "routes", "tax", "ornament", "title2", "sticker", "kicker", "title", "script", "line", "chips", "points", "price", "quote", "source", "number", "label",
             "dates", "note", "big", "ticket", "stamp", "footer"}
LANG_NAMES = {"te": "Telugu", "hi": "Hindi", "kn": "Kannada", "ta": "Tamil"}


def strings(m):
    "Every visible English string of a spec (order kept, no duplicates) – the list to translate."
    out = [brand.CTA, brand.PREMIUM_PKG, getattr(m, "YATRA", "")]
    def walk(v):
        if isinstance(v, str): out.append(v)
        elif isinstance(v, (list, tuple)): [walk(x) for x in v]
        elif isinstance(v, dict): [walk(x) for x in v.values()]
    for p in m.POSTERS:
        for k, v in p.items():
            if k in TEXT_KEYS: walk(v)
    return [s for s in dict.fromkeys(out) if s and s.strip() and any(c.isalpha() for c in s)]


def translate(m, tr):
    "Apply an {English: translation} dict to the spec, brand CTA and stamp text. Missing strings stay English."
    t = lambda s: tr.get(s, s) if isinstance(s, str) else s
    def walk(v):
        if isinstance(v, str): return t(v)
        if isinstance(v, list): return [walk(x) for x in v]
        if isinstance(v, tuple): return tuple(walk(x) for x in v)
        if isinstance(v, dict): return {k: walk(x) for k, x in v.items()}
        return v
    m.POSTERS = [{k: (walk(v) if k in TEXT_KEYS else v) for k, v in p.items()} for p in m.POSTERS]
    m.YATRA = t(getattr(m, "YATRA", ""))
    brand.CTA = t(brand.CTA); brand.PREMIUM_PKG = t(brand.PREMIUM_PKG)


def page(p, yatra, lang="en"):
    W, H = SIZES[p.get("size", "feed")]; T, B = SAFE[p.get("size", "feed")]
    t = THEMES[p.get("theme", "midnight")]
    body = LAYOUTS[p["layout"]](p, W, H, T, B)
    fonts = ""
    if lang != "en":
        import i18n
        fonts = i18n.fontcss(lang, "").replace("format('woff2');", "format('woff2');size-adjust:90%;")
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"><style>{CSS}{fonts}</style></head>'
            f'<body><div class="po" style="width:{W}px;height:{H}px;{theme_css(t)}">{body}{header(T + 36)}{stamp(p, T + 150)}'
            f'{footer(B + 32, p.get("footer", yatra))}</div><script>{FIT}</script></body></html>')


def main(spec, lang="en"):
    s = importlib.util.spec_from_file_location("spec", spec); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    i18n_dir = os.path.join(os.path.dirname(spec), "i18n")
    if lang == "extract":
        os.makedirs(i18n_dir, exist_ok=True)
        json.dump(strings(m), open(f"{i18n_dir}/social_en.json", "w"), ensure_ascii=False, indent=0)
        print(len(strings(m)), "strings ->", f"{i18n_dir}/social_en.json"); return
    if lang != "en":
        tr = json.load(open(f"{i18n_dir}/social_{lang}.json"))
        miss = [x for x in strings(m) if x not in tr]
        if miss: print(f"TRANSLATION MISSING ({lang}):", miss)
        translate(m, tr)
    names = []
    for i, p in enumerate(m.POSTERS, 1):
        n = f'{i:02d}-{p["name"]}'
        open(f"social_{n}.html", "w").write(page(p, getattr(m, "YATRA", ""), lang))
        names.append((n, *SIZES[p.get("size", "feed")]))
    json.dump(names, open("social_list.json", "w"))
    print("\n".join(f"{n} {w}x{h}" for n, w, h in names))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "en")
