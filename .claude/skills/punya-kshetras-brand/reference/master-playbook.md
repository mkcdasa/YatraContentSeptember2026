# Master playbook – every yatra, every time

General lessons from all the yatra chats (Vaishno Devi, Haridwar, Indore, Kailash Manasa Sarovar …). Yatra-specific facts never go in this skill: keep them in the yatra's own folder (`yatras/<slug>/NOTES.md`, `package.py` / `content.py`).

## 1. Branding – non-negotiable
- **Pure ISKCON identity.** No third-party / operator / "Trip to Temples" branding anywhere: no partner logos, names, watermarks, phone numbers or caption bars – crop or blur them out of partner photos and screenshots.
- Logos on every piece: Hare Krishna Golden Temple, Srila Prabhupada's ISKCON Global, Punya Kshetras (see brand.md).
- Every page has the watermark; every poster has the round premium stamp ("Premium Package", or a yatra-specific top line such as "5-Star").
- Contact: phone 95053 88886, www.punyakshetras.com, www.hkmhyderabad.org, @punyakshetras. Emails: booking@punyakshetras.com (bookings) and connect@hkmhyderabad.org (enquiries/cancellations) unless the yatra overrides `EMAIL`.
- Common highlights on every yatra: ISKCON Global "many decades of legacy", led by ISKCON devotees, 10,000+ yatris, free orientation (Zoom/Google Meet), early bird for the first 20 registrations, Premium Yatra, senior-citizen care, special batch for big groups on any dates, satsang/kirtan, 24×7 medical support.
- Colour: documents use the brand tokens in `assets/style.css`; social posters may use any **Tailwind** colours (social-posters.md). Multiple colours are welcome – make it attractive, not flat.

## 2. Collateral set for a yatra (offer this list; build what is asked)
1. **Guide PDF** (A4) per route / audience – including an **NRI version** when NRIs are targeted.
2. **Batch posters** (1080×1350): dates with weekday chips, holidays line, special (e.g. full-moon) batches in gold with a legend, NRI badge where relevant.
3. **All-batches master poster** (1240×1754).
4. **Pictures poster** (collage of the group's own photos).
5. **Photo posters**: sets of ~10 low-text posters per route and for NRIs.
6. **Social posters** (feed / square / story) – `engine/social.py`.
7. **Yatri itinerary PDF** (no timings, Google Maps links, meal plan).
8. **Priced and no-price** versions (no-price → `docs/brochures-no-price/`), when asked.
9. **Languages**: English + Telugu, Hindi, Kannada, Tamil, when asked.
10. WhatsApp message texts, Google Sheets/Docs summaries, when asked.

## 3. Content rules that apply everywhere
- Read `content-rules.md`. All-inclusive wording; "probable" restaurants; "as allotted" for temple-board items; porter/pony paid separately; "guest house", "packed lunch".
- Dates always with weekdays; flag weekends and public holidays.
- **NRI collateral carries no prices and no dates** unless told otherwise; state GST/TCS rules only as given by the team.
- **Testimonial names are never printed without written permission** – generic captions only.
- A fact changed by the team changes **everywhere**: every PDF, poster, translation, sheet and doc.
- Posters: little text. One message per poster; details live in the guide.

## 4. Photos
- Prefer the team's own yatra photos – they are the most authentic. Crop partner logos and caption bars; blur visa/passport names.
- Keep faces visible (`object-position`); check every face crop on the PNG.
- Low-res images (~400 px) only as small tiles or polaroids – never full-bleed.
- Never put a misleading photo on a page (e.g. road photos on helicopter-day pages).
- Wikimedia Commons only with permission; credits kept in `imgmap.json`, not printed.

## 5. Translation process (custom HTML generators)
1. Extract every visible string from the English HTML → `i18n/en.json`.
2. Chunk (~740 strings) → one subagent per language per chunk → `i18n/parts/<lang>_*.json`.
3. Check coverage (every key present, placeholders/numbers intact), merge, apply, render.
4. Keep in Latin script: ISKCON, ISKCON Global, Zoom, Google Meet, phone, URLs, emails, hotel names, GST/TCS. Shlokas stay in Devanagari.
5. Sentences that contain an email/link are often skipped by extractors – do a second pass for them.
6. Indic fit fixes (`engine/i18n_fit.py`: POSTERFIT, COVERFIT, POSTERCSS, fontcss; social posters have their own FIT in `social.py`): line-height ≥ 1.25 on titles, `size-adjust: 90%` for Indic fonts on posters, shrink-to-fit footers, nothing under the stamp, phone never wraps.
7. Ask the team to get a native speaker to proofread before print.

## 6. QA before delivery
- Render, then **look** at the PNG previews: cover, price page, every poster. Use a contact sheet.
- Overflow checker (`chk.js`) can give false alarms under heavy load – re-run alone and trust the PNG.
- Grep the text for banned words, old prices, removed places, partner names.

## 7. Delivery
- `docs/brochures/<Yatra>/<Language>/` (photo posters in `Photo-Posters/`); no-price in `docs/brochures-no-price/…`.
- Zip with `zip -qr` (not `-f`, which skips new files). Send files with absolute paths.
- Commit per language for big sets; push and verify with `git fetch` + `git rev-parse`.

## 8. Working style
- Ask questions whenever something is unclear – the team prefers a question to a mistake.
- Don't invent facts, prices, dates, hotel names or claims; source them from the team's sheets or the yatra content file.
- Tell the team plainly what was changed, what was not, and anything still waiting on them.
