---
date: 2026-12-26T06:04:51.190Z
project: YatraContentSeptember2026
session: fe5b8a78
schema_version: 1
next_steps_count: 5
has_blockers: false
keywords: kailash photo posters, kailash guide, nri posters, heli posters, june 2026 photos, make_photo_posters, punya-kshetras-brand, render.sh
headline: Goal: Kailash Manasa Sarovar 2027 collateral (guides, posters) for HKGT / Punya Kshetras / ISKCON Hyderabad, pure ISKCON
---

# Session Handoff Snapshot
> **Generated:** 12/26/2026, 6:04:51 AM

## 🎯 High-Level Objective
* **Goal:** Goal: Kailash Manasa Sarovar 2027 collateral (guides, posters) for HKGT / Punya Kshetras / ISKCON Hyderabad, pure ISKCON branding. Intent: use team's own June-2026 yatra photos for authenticity + many low-text social posters for marketing all routes (overland, helicopter, NRI).

## 📌 Current State & Next Steps
* **Status:** Done: photo placement, 30 photo posters, render.sh wiring, docs delivery, zips, push, files sent. Remaining: only optional tweaks awaiting user input (see nextSteps).
* **Next Action:** Optional: add 'foreign passport holders' wording to NRI poster 3 (visa-free) if user wants

### Remaining Queue
- [ ] Replace generic captions with real place names if user sends them
- [ ] Higher-res helicopter photos from user would allow full-page heli posters
- [ ] Still awaiting user confirmation: Saga nights, 'Formont' spelling
- [ ] Offer no-price guides/posters separately if full zip (406 MB) too big

## 🛠️ Modified Files Delta
* yatras/kailash-mansarovar-2027/img/j_*.jpg: 36 cropped June-2026 photos (a31-a42, s1-s12, t1-t12)
* yatras/kailash-mansarovar-2027/guide/content.py: day images use j_ photos, owngroup card j_a36, new JUNE26 gallery data
* yatras/kailash-mansarovar-2027/guide/make_guide.py: pics() j_ handling, 3 'Our Yatris – June 2026' pages, highlights/spiritual/season images
* yatras/kailash-mansarovar-2027/guide/make_gallery.py: pictures poster uses own photos
* yatras/kailash-mansarovar-2027/guide/make_photo_posters.py: new, 10 overland posters + write() helper
* yatras/kailash-mansarovar-2027/guide/make_heli_posters.py: new, 10 helicopter posters
* yatras/kailash-mansarovar-2027/guide/make_nri_posters.py: new, 10 NRI posters
* yatras/kailash-mansarovar-2027/guide/render.sh: photo/heli/NRI poster loops (priced run only)
* docs/brochures*/Kailash-Manasa-Sarovar-2027/Photo-Posters/: 30 jpg + 30 pdf each

## 🚫 Failed Approaches (DO NOT RETRY)
* Approach: reuse full() helper with plain image keys → Result: helper prefixed j_ so heli/NRI backgrounds rendered black → Lesson: override make_photo_posters.J to plain img path in derived scripts
* Approach: 400px p_heli stretched as half-poster card on NRI poster 2 → Result: blurry → Lesson: use high-res photo (simikot) for large areas
* Approach: zip -f to refresh final zip → Result: new Photo-Posters files not added → Lesson: use zip -qr for new files
* Approach: pics() adding p_ prefix to all keys → Result: p_j_* missing images → Lesson: skip prefix for keys starting j_

## 🔑 Crucial Context & Implicit Rules
* Rebuild all: bash scratchpad all.sh (~20 min, run in background); copies out/photo-posters into both docs folders
* Photo poster names: Kailash-Yatra-2027-[Helicopter-|NRI-]Photo-Poster-NN-Name.{jpg,pdf}, 1080x1350, rendered by engine rposter.js
* Final zips in scratchpad final/: Kailash-Manasa-Sarovar-2027-Final.zip (all incl no-price), Kailash-2027-Photo-Posters-30.zip
* Testimonial names never printed without written permission

## Key Decisions
- Decision: generic captions, no names — Reason: CLAUDE.md rule, testimonial names need written permission
- Decision: heli day pages use only Kailash/Mansarovar/parikrama own photos — Reason: June 2026 group travelled overland; Nepal/road shots would mislead on heli days
- Decision: low-res partner heli/flight screenshots (~400px) only as small framed tiles/polaroids — Reason: blurry when full-bleed
- Decision: make_photo_posters.py exposes write(posters,prefix); make_heli_posters.py and make_nri_posters.py import it and override module J (image path) and css — Reason: share TOP/BAR/STAMP/full() without duplicating
- Decision: photo posters built only in priced render run into out/photo-posters — Reason: building into out/no-price broke cp out/no-price/*.*
- Decision: NRI posters carry no prices/dates; claims sourced from guide (63 visa-free countries, no age limit for foreign passports, 5% GST no TCS, free orientation, heli ex LKO/KTM, overland ex KTM)

## 🙋 User Contribution (human-authored)
Supplied 36 photos from their own June 2026 Kailash yatra; asked to place them throughout PDFs and make low-text posters; requested helicopter and NRI poster sets; confirmed Rudrabhishekam and 'I am a Kailashi' certificate are for every yatri; asked to share updated posters and PDFs.

## 🙋 User Decisions (made by the human)
- **Posters should have little text**
  - Reason: User: posters need not have too much information or text
- **Rudrabhishekam and certificate claimed for every yatri**
  - Reason: User confirmed both are given to every yatri

## Summary
36 user June-2026 photos cropped (logos + caption bar removed) into yatras/kailash-mansarovar-2027/img/j_*.jpg; placed across guides (day pages, highlights, spiritual, season, More Reasons own-group card, 3 'Our Yatris – June 2026' gallery pages). Pictures poster switched to own photos. 30 photo posters built: 10 overland, 10 helicopter, 10 NRI; JPG+PDF in docs/brochures*/Kailash-Manasa-Sarovar-2027/Photo-Posters. Commits 776e469, 9a188a0, 2202165 pushed to claude/pensive-galileo-twgsa0. All guides, main posters, photo-poster zip and full zip sent to user.

---
*A short hint surfaces on session start; full context loads only if your next prompt matches a keyword above, or via manual `/handoff-resume`. The same record is available as a sibling `.json` file for external tools.*