# Social posters – senior-designer system (Tailwind colours only)

Instagram / Facebook / WhatsApp posters built by `engine/social.py`. Every colour comes from the Tailwind CSS v3 palette (`engine/tw.py`, tokens like `indigo-950`, `amber-400`) plus pure white/black. Brand colours are not required here; brand identity comes from the three logos, the premium stamp, the watermark and the footer.

## Build
```bash
bash <skill>/engine/social.sh <workdir>                  # English, reads <workdir>/social.py
bash <skill>/engine/social.sh <workdir> te hi kn ta      # + Telugu, Hindi, Kannada, Tamil
bash <skill>/engine/social.sh <workdir> extract          # writes <workdir>/i18n/social_en.json (strings to translate)
SPEC=path/to/other_spec.py bash <skill>/engine/social.sh <workdir> ...   # a second spec (use a different <workdir>: the build folder is per workdir)
```
Translations live next to the spec: `i18n/social_<lang>.json` = {"English": "translation"}; one subagent per language, reuse the yatra guide's approved terms; the build prints `TRANSLATION MISSING` for gaps. Languages render to `out/social/<Language>/<PREFIX>-<Language>-NN-Name.*`. Indic fonts and size-adjust are added automatically; the footer shrinks the website line first, then Book Now, so long yatra names never collide with the phone.
Photos go in `<workdir>/img/`. Output: `<workdir>/out/social/<PREFIX>-NN-Name.jpg` + `.pdf` (PDF page = poster size).
Worked examples in the content repo: `yatras/kailash-mansarovar-2027/social.py` (10 posters, every info layout) and `social_photo.py` (10 image-first classic + trendy posters with branding, both route prices and the season months), each in 5 languages.

Spec file:
```python
PREFIX = "Yatra-2027-Social"          # file-name prefix
YATRA  = "Vaishno Devi Yatra 2027"    # second line of the footer (default: www.hkmhyderabad.org)
POSTERS = [dict(name="Hero", layout="hero", theme="midnight", size="feed", photo="x.jpg", pos="50% 40%",
                kicker="Yatra 2027", title="Vaishno Devi", script="by helicopter", line="…", chips=["…"]), …]
```

## Formats (`size`)
| size | px | use | safe zone |
|---|---|---|---|
| `feed` (default) | 1080×1350 (4:5) | Instagram/Facebook feed – biggest feed footprint | 40 px margins |
| `square` | 1080×1080 | WhatsApp status preview, FB, carousels | 40 px margins |
| `story` | 1080×1920 (9:16) | Stories, Reels cover, WhatsApp status | keep text out of the top 230 px and bottom 270 px (app UI) |

## Layouts (`layout`)
| layout | job | fields |
|---|---|---|
| `hero` | one stunning photo, title at bottom (`align="top"` for sky-heavy photos) | photo, pos, kicker, title, script, line, chips |
| `split` | photo top, the offer below: 4 icon points + price | photo, photo_share (.4–.55), kicker, title, points=[(emoji,text)×4], price=(amount, note) |
| `mosaic` | 3–6 own-group photos – social proof | photos, kicker, title, script |
| `stat` | one big number (10,000+, 12 Days, 63 countries) + 3-photo strip | number, label, line, kicker, photos |
| `quote` | Srila Prabhupada / scripture quote with round portrait | quote, source, photo, kicker |
| `dates` | batch calendar cards; gold card = special (full moon) | dates=[(weekday, "13 May", "Full moon", True)], cols, note |
| `classic` | **image-first classic**: photo in an arch (`frame="arch"`) or gold-ruled frame (`frame="frame"`) ~55 % of the poster, serif title + script, ornament line, month chips, two route price tiles, tax line | photo, pos, frame, title, script, ornament, months, routes=[(emoji, label, price, note)], tax |
| `trendy` | **image-first trendy**: full-bleed photo; `look="glass"` (frosted price panel), `"bold"` (huge title + gold script second line, gold month pills), `"sticker"` (rotated badge + white price tiles) | photo, pos, look, kicker, title, script / title2, sticker=(big, small), months, routes, tax |
| `offer` | early bird / limited seats, ticket-shaped coupon | big ("Early [bird] offer" – brackets = gradient word), line, ticket=(head, sub), photo (dimmed bg) |

Every poster gets automatically: logo row (HKGT · ISKCON Global · Punya Kshetras on white pills), the round premium stamp (`stamp=` dict with main/top/bottom, or `stamp=False` on photo-proof and quote posters), the footer card (Book Now · phone · website · yatra line) and fit-to-box text shrinking for every language.

## Themes (`theme`) – all Tailwind
| theme | background | accent | mood / use |
|---|---|---|---|
| `midnight` | indigo-950 → violet-950 → slate-950 | amber-400 | premium, night sky, default |
| `himalaya` | sky-950 → slate-900 | cyan-300 / amber-300 | mountains, snow, helicopter |
| `maroon` | rose-950 → red-950 → stone-950 | amber-300 | temple, devotional, offers |
| `tulsi` | emerald-950 → teal-950 | lime-300 / amber-300 | trust, numbers, nature |
| `saffron` | orange-50 → amber-100 (light) | rose-700 | quotes, scripture, soft |
| `lotus` | rose-50 → pink-100 → fuchsia-100 (light) | fuchsia-700 | festive, family, dates |
Add a theme by adding a dict in `THEMES` – Tailwind tokens only.

## Image-first posters (the team's favourite brief)
"Less text, more image" + mandatory branding + price + season + routes → use `classic` / `trendy`. Every one carries: 3 logos, premium stamp, watermark, footer CTA; months of the season as chips; one price tile per route (from the yatra content file) with the tax line. Make a campaign of ~4 classic + ~4 trendy feed posters plus a story and a square; vary themes and photos; only high-res photos (≥1600 px wide) full-bleed; crop camera date stamps.

## Design rules (world-class, low text)
1. **One message per poster.** One headline (≤ 4 words if possible), one support line, max 4 points or 4 chips. Everything else lives in the PDF guide.
2. **Hierarchy in 3 sizes:** title 96–140 px (Playfair Display), script accent 60–70 px (Great Vibes, accent2 colour), body 22–30 px (Poppins/Montserrat). Kicker chip in caps with tracking.
3. **60-30-10 colour:** 60 % background/photo, 30 % text colour, 10 % accent (kicker, numbers, CTA). Never more than 2 accents.
4. **Contrast:** text on photos only over a scrim gradient (theme `scrim`) – WCAG AA (4.5:1) for body text. Light themes use dark ink (stone-900/rose-950).
5. **Photos:** prefer the group's own photos; faces visible (`pos`), no partner logos or caption bars, low-res images only in mosaic tiles or strips, never full-bleed. Don't show a misleading place (e.g. road photos on a helicopter poster).
6. **Grid:** 64 px side margins for text, 40 px for photo blocks, 14 px gutters, 28 px radius on cards/photos, 999 px pills.
7. **CTA always visible:** footer card with gradient Book Now pill, phone in 44 px bold, website – never covered.
8. **Series consistency:** a campaign uses 2–3 themes max; same logo row, stamp and footer on all.
9. **Truth:** prices, dates and claims only from the yatra's content file; NRI posters carry no price or dates. No testimonial names without written permission.
10. **Languages:** the same spec works for te/hi/kn/ta – translate the strings; the fit script shrinks long lines. Keep phone, URLs, ISKCON and numbers in Latin script.

## QA before sending
Make a contact sheet of all JPGs (PIL thumbnails) and look at it: nothing under the stamp or footer, no clipped words, faces visible, logos crisp. Re-render one poster alone if something looks off.
