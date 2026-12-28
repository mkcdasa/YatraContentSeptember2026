---
name: punya-kshetras-brand
description: Master skill for every Punya Kshetras / Hare Krishna Golden Temple / ISKCON Hyderabad (HKM Hyderabad) yatra – all branding (logos, colours, fonts, contact, watermark, premium stamp, standard highlights, terms) and the team's general rules, plus engines that build A4 guide/brochure PDFs, batch and photo posters, world-class social media posters (Instagram/Facebook/WhatsApp feed, square, story; Tailwind colour themes), yatri itinerary PDFs, no-price versions and Telugu/Hindi/Kannada/Tamil translations. Use whenever someone asks for a yatra, pilgrimage or tour brochure, guide, poster, flyer, social post, itinerary, WhatsApp text or translation for Punya Kshetras, Hare Krishna Golden Temple, HKGT, ISKCON or HKM Hyderabad, even if they don't name the skill.
---

# Punya Kshetras – master yatra skill

One skill for every yatra. Branding and general rules live here; **yatra-specific facts never do** – they go in the yatra's own folder (`package.py` / `content.py`, `NOTES.md`).

Read in this order:
- `reference/master-playbook.md`: **the general playbook** – ISKCON-only branding, collateral set, photos, NRI, priced/no-price, translation process, QA, delivery, working style. **Read first.**
- `reference/brand.md`: logos, colours, fonts, contact and call-to-action details, page formats.
- `reference/content-rules.md`: price wording, meals, timings, maps, temples, wording rules. **Read before writing any content.**
- `reference/social-posters.md`: senior-designer social poster system (Tailwind palette, 7 layouts, 6 themes, 3 formats) – `engine/social.sh`.
- `engine/PACKAGE_SPEC.md`: every field of a yatra's `package.py`.
- `examples/vaishno-devi-helicopter-4d/`: a complete worked example.

Engine files: `build.sh` (guide + poster + itinerary, all languages), `social.sh` / `social.py` / `tw.py` (social posters), `i18n_fit.py` (fit fixes for translated custom HTML), `rposter.js` (any HTML → PNG/PDF at poster size), `brand.py` (all brand constants – never re-type them).

Paths: in the content repo the skill is at `.claude/skills/punya-kshetras-brand/`; when installed as a plugin, use this SKILL.md's own folder as `<skill>` in the commands below.

## What you need from the team (ask only for what's missing)
1. Yatra name, route, dates, duration, and the batch/registration-close date
2. Day-wise plan: places, overnight stops, transport (car/flight/helicopter/train), arrival and departure times
3. Price (per person, + 5% GST, flights excluded unless they say otherwise) and the inclusions
4. The USP to headline (e.g. helicopter, special Aarti, darshan arrangement)
5. Photos they want, or permission to use Wikimedia Commons images
6. Which languages they need (te, hi, kn, ta)

## Workflow for a new yatra
1. **Make a work folder:** copy `examples/vaishno-devi-helicopter-4d/` to `yatras/<slug>/` in the repo, or to the scratchpad. Delete its `img/`, `imgmap.json`, `i18n/*.json` and `restaurants.json` contents, and keep the structure.
2. **Schedule:** write `rows.json` with `engine/new_rows.py` (`m()` for map links, `d()` for directions, `save()` prints km per day and checks continuity). Follow the daily rhythm in content-rules: breakfast 07:30–08:30, leave 09:00, lunch near the temple.
3. **Restaurants:** research pure-veg places near each lunch stop (web search) and put a probable choice plus a backup with Maps links in `restaurants.json`.
4. **Photos:** put them in `img/` and register each in `imgmap.json` with its caption and credit (kept for records only; credits are never printed on the collateral).
5. **Content:** fill `package.py` (title, dates, price, kicker, highlights, day pages, inclusions/exclusions, flights, poster block, itinerary block). Brand constants (phone, websites, quote, Why us, terms) come from `engine/brand.py`. **Never re-type them in a package.** Use the `why`, `extra_terms`, `faq` overrides only for yatra-specific lines.
6. **Build:**
   ```bash
   bash <skill>/engine/build.sh <workdir>            # English
   bash <skill>/engine/build.sh <workdir> te hi kn ta # + languages
   NOPRICE=1 bash <skill>/engine/build.sh <workdir> ... # no package amount: price box becomes "Limited Seats · Call for package details"
   ```
   Outputs go to `<workdir>/out/`: `<slug>-Brochure.pdf`, `-Poster.jpg/.png/.pdf`, `-Yatri-Itinerary.pdf`, and `out/<Language>/…`.
7. **Check:** the build reports overflowing pages. Fix them by shortening text. Look at the cover, the price page and the poster PNG (`build/prev_brochure-NN.png`, `out/*Poster.png`). Grep the text for banned payment words and for places the team removed.
8. **Translations:** if the build prints `TRANSLATION NEEDED`, translate `i18n/en.json` into `i18n/<lang>.json` (an object mapping each English string to its translation, covering every key). Use one subagent per language. Keep phone, websites, "Punya Kshetras", "ISKCON", GST, numbers, times and photo credits in English, and keep symbols (→ · ⇄ ₹). Rebuild. Untranslated strings are listed in `i18n/missing_<lang>.json`. When English changes later, translate only the new keys.
9. **Deliver:** copy the outputs to `docs/brochures/` (languages in `docs/brochures/<Language>/`), commit, and send the files to the user. Tell them to have a native speaker proofread translations before printing.

## Rules that are easy to forget
- Poster `hl` must have **exactly 8** short lines. Itinerary `special` takes 2 or 4 items; the 4 brand promise cards are added automatically.
- The yatri itinerary never shows timings.
- Every piece shows the ISKCON Global logo and the four marketing highlights (ISKCON Global legacy – "many decades", led by ISKCON devotees, free orientation, early bird for the first 20). The engine also adds the "Our Promise" page (`PROMISE`), the 10,000+ yatris line (`YATRIS`), the poster care strip (`CARE_SHORT`) and the price-card payment line (`PAY_SHORT`), plus the Premium Yatra badge, the special group batch line, senior-citizen care, the satsang band and a watermark on every page (see reference/brand.md and content-rules.md "Wording rules"). The engine adds them; hand-made posters must include them too. Dates always carry weekdays; set `start_date` so Sat/Sun and holidays are shown.
- Write all-inclusive wording only: never "group pays", "complimentary", "MAP", "pay at counter", "optional (book online)".
- Say "probable" for restaurants and "as allotted" for anything a temple board controls.
- If the team changes a fact (a place removed, a price, an Aarti arrangement), change it everywhere: brochure, poster, itinerary, translations, and any living doc, Excel sheet or SQL content made for that yatra.

## Social posters
```bash
bash <skill>/engine/social.sh <workdir>   # <workdir>/social.py spec + <workdir>/img/
```
See reference/social-posters.md.

## Requirements
python3 with `bs4` and `Pillow`, node, and Playwright with Chromium (present in Claude Code cloud sessions). `engine/package.json` must stay: it keeps the renderers CommonJS inside this ES-module repo.
