# Remove the package price from finished PDFs whose source is not in the repo.
# python3 redact.py <src_root> <dst_root> <relpath>...
import sys, os, json, subprocess, warnings
warnings.filterwarnings("ignore")
import pymupdf as fitz
ENG = "/home/user/YatraContentSeptember2026/.claude/skills/punya-kshetras-brand/engine"
ASSETS = os.path.abspath(ENG + "/../assets")
sys.path.insert(0, ENG)
from i18n import fontcss
HERE = os.path.dirname(os.path.abspath(__file__))
L = {"Hindi": "hi", "Telugu": "te", "Kannada": "kn", "Tamil": "ta"}
T = {"Limited Seats": {"te": "పరిమిత సీట్లు", "hi": "सीमित सीटें", "kn": "ಸೀಮಿತ ಆಸನಗಳು", "ta": "குறைந்த இடங்களே"},
     "Call for package details": {"te": "ప్యాకేజీ వివరాల కోసం కాల్ చేయండి", "hi": "पैकेज विवरण के लिए कॉल करें", "kn": "ಪ್ಯಾಕೇಜ್ ವಿವರಗಳಿಗೆ ಕರೆ ಮಾಡಿ", "ta": "தொகுப்பு விவரங்களுக்கு அழைக்கவும்"},
     "DATES & BOOKING": {"te": "తేదీలు & బుకింగ్", "hi": "तिथियाँ और बुकिंग", "kn": "ದಿನಾಂಕಗಳು & ಬುಕಿಂಗ್", "ta": "தேதிகள் & முன்பதிவு"}}
tr = lambda s, l: T[s][l] if l else s
GOLD = 0xf6d58b
SC = 4  # px per pt for overlays

def spans(p):
    return [s for b in p.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if s["text"].strip()]

def rows(ss):
    out = []
    for s in sorted(ss, key=lambda s: (s["bbox"][1] + s["bbox"][3]) / 2):
        c = (s["bbox"][1] + s["bbox"][3]) / 2
        if out and abs(out[-1]["c"] - c) < 4: out[-1]["s"].append(s)
        else: out.append({"c": c, "s": [s]})
    for r in out:
        R = fitz.Rect(r["s"][0]["bbox"])
        for s in r["s"][1:]: R |= fitz.Rect(s["bbox"])
        r["rect"] = R
    return out

JOBS = []
def overlay(html, w, h, out):
    JOBS.append({"html": html, "w": w * SC, "h": h * SC, "out": out})

def head(lang):
    return f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{ASSETS}/fonts/local.css"><style>{fontcss(lang, "file://" + ASSETS + "/") if lang else ""}
html,body{{margin:0;background:transparent}}[data-fit]{{white-space:nowrap}}*{{box-sizing:border-box}}</style></head><body>"""

def do(src, dst):
    lang = next((v for k, v in L.items() if f"/{k}/" in "/" + src), None)
    d = fitz.open(src); poster = len(d) == 1; ins = []
    for p in d:
        ss = spans(p)
        rs = [s for s in ss if "₹" in s["text"]]
        if not rs: continue
        rr = rows(ss); k = next(i for i, r in enumerate(rr) if any("₹" in s["text"] for s in r["s"]))
        if poster:
            # gold pill under the price: smallest filled path containing the ₹ glyph
            c = fitz.Rect(rs[0]["bbox"]); cands = [fitz.Rect(i["bbox"]) for i in p.get_image_info() if fitz.Rect(i["bbox"]).contains(fitz.Point((c.x0 + c.x1) / 2, (c.y0 + c.y1) / 2)) and fitz.Rect(i["bbox"]).width < p.rect.width * .6]
            pill = min(cands, key=lambda r: r.get_area())
            red = [fitz.Rect(s["bbox"]) for s in ss if fitz.Rect(s["bbox"]).intersects(pill)]
            pad = 1.5; box = fitz.Rect(pill.x0 - pad, pill.y0 - pad, pill.x1 + pad, pill.y1 + pad)
            fs = pill.height * SC * .44
            html = head(lang) + f"""<div style="width:{box.width*SC}px;height:{box.height*SC}px;display:flex;align-items:center;justify-content:center">
<div style="width:{pill.width*SC}px;height:{pill.height*SC}px;border-radius:{pill.height*SC*.28}px;background:linear-gradient(90deg,#C9A227,#F6D58B);color:#2A0D3D;display:flex;align-items:center;justify-content:center;flex-direction:column;line-height:1.05;font-family:Montserrat,'sans-serif-indic',sans-serif;white-space:nowrap">
<b data-fit style="font-weight:800;font-size:{fs}px">{tr("Limited Seats", lang)}</b><span data-fit style="font-weight:700;font-size:{fs*.56}px">{tr("Call for package details", lang)}</span></div></div></body></html>"""
            png = f"{HERE}/ov/{len(JOBS)}.png"; overlay(html, box.width, box.height, png); ins.append((p.number, box, png))
        else:
            # brochure price card: heading row above dates, price row, per-person rows (white, before the gold reg-close row)
            ss = [s for s in ss if s["bbox"][0] > p.rect.width * .52]
            rr = rows(ss); k = next(i for i, r in enumerate(rr) if any("₹" in s["text"] for s in r["s"]))
            pr = rr[k]; red = [pr["rect"]]
            j = k + 1; pp = []
            while j < len(rr) and all(s["color"] != GOLD for s in rr[j]["s"]) and rr[j]["rect"].y0 - (pp[-1].y1 if pp else pr["rect"].y1) < 6 and not any("Call" in s["text"] for s in rr[j]["s"]) and (not pp or rr[j]["rect"].width < 120):
                pp.append(rr[j]["rect"]); j += 1
            red += pp
            hd = next(r for r in reversed(rr[:k]) if all(s["color"] == GOLD and abs(s["size"] - 8) < .3 for s in r["s"]) and pr["rect"].y0 - r["rect"].y1 < 60)
            red.append(hd["rect"])
            cx = (pr["rect"].x0 + pr["rect"].x1) / 2
            card_w = 210
            red = [fitz.Rect(cx - 112, r.y0 + 2, cx + 112, r.y1 - 2) if r != hd["rect"] else fitz.Rect(cx - 112, r.y0 - 1.5, cx + 112, r.y1 + 1.5) for r in red]
            # heading overlay
            hb = fitz.Rect(cx - card_w / 2, hd["rect"].y0 - 1, cx + card_w / 2, hd["rect"].y1 + 1)
            html = head(lang) + f"""<div style="width:{hb.width*SC}px;height:{hb.height*SC}px;display:flex;align-items:center;justify-content:center;font-family:Montserrat,'sans-serif-indic',sans-serif;font-weight:700;font-size:{8*SC}px;color:#F6D58B;letter-spacing:{(0.6*2.835 if not lang else 0)*SC}px">{tr("DATES & BOOKING", lang)}</div></body></html>"""
            png = f"{HERE}/ov/{len(JOBS)}.png"; overlay(html, hb.width, hb.height, png); ins.append((p.number, hb, png))
            top = pr["rect"].y0; bot = (pp[-1].y1 if pp else pr["rect"].y1)
            bb = fitz.Rect(cx - card_w / 2, top, cx + card_w / 2, bot)
            html = head(lang) + f"""<div style="width:{bb.width*SC}px;height:{bb.height*SC}px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Montserrat,'sans-serif-indic',sans-serif;line-height:1.15">
<b data-fit style="font-weight:800;font-size:{18*SC}px;color:#F6D58B">{tr("Limited Seats", lang)}</b><span data-fit style="font-size:{8.4*SC}px;color:#fff">{tr("Call for package details", lang)}</span></div></body></html>"""
            png = f"{HERE}/ov/{len(JOBS)}.png"; overlay(html, bb.width, bb.height, png); ins.append((p.number, bb, png))
        for r in red: p.add_redact_annot(r)
        p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE, text=fitz.PDF_REDACT_TEXT_REMOVE)
    return d, ins

if __name__ == "__main__":
    src_root, dst_root, rels = sys.argv[1], sys.argv[2], sys.argv[3:]
    os.makedirs(f"{HERE}/ov", exist_ok=True)
    work = []
    for rel in rels:
        d, ins = do(os.path.join(src_root, rel), None); work.append((rel, d, ins))
    json.dump(JOBS, open(f"{HERE}/ov/jobs.json", "w"))
    subprocess.run(["node", f"{HERE}/shoot.cjs", f"{HERE}/ov/jobs.json"], check=True)
    for rel, d, ins in work:
        for pn, rect, png in ins: d[pn].insert_image(rect, filename=png, overlay=True)
        out = os.path.join(dst_root, rel); os.makedirs(os.path.dirname(out), exist_ok=True)
        d.save(out, garbage=3, deflate=True)
        if len(d) == 1:
            pm = d[0].get_pixmap(matrix=fitz.Matrix(2160 / d[0].rect.width, 2160 / d[0].rect.width))
            pm.pil_save(out[:-4] + ".jpg", quality=90)
        print("wrote", out)
