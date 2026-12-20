---
date: 2026-12-20T15:34:11.761Z
project: YatraContentSeptember2026
session: 630bec9d
schema_version: 1
next_steps_count: 4
has_blockers: false
keywords: yatra brochures, temples page, promise page, kailash guide, punya-kshetras-brand, vaishno devi, haridwar, i18n
headline: Goal: ISKCON-branded yatra collateral (brochures, posters, itineraries, WhatsApp texts) for Kailash guides/11D, Vaishno 
---

# Session Handoff Snapshot
> **Generated:** 12/20/2026, 3:34:11 PM

## 🎯 High-Level Objective
* **Goal:** Goal: ISKCON-branded yatra collateral (brochures, posters, itineraries, WhatsApp texts) for Kailash guides/11D, Vaishno Devi 4D/8D, Haridwar — priced + no-price, en/te/hi/kn/ta. Intent: consistent trust/USP messaging + full temple list on every yatra to convert pilgrims.

## 📌 Current State & Next Steps
* **Status:** Done: all requested content, rebuilds, delivery, push. Remaining: native-speaker proofreading; photos missing for Brahmaputra, Doleshwor Mahadev; confirm 11D Manasarovar pujas; testimonials awaited (reminder 22 Dec 2026, trigger trig_016t3XmRbTah8WjnuiwcV8Sv).</currentStatus>
<parameter name="keyDecisions">["Decision: engine optional PKG['temples'] = (region, name, what, [puja chips], img|None), page after places; photo strip if <=12 items — Reason: reusable for all future yatras", "Decision: Kailash guide temples in guide/content.py TEMPLES (overland in user order, heli derived) — Reason: guides are custom generators, not engine", "Decision: Pitru tarpanam + holy bath only on guides' Manasarovar, not 11D package — Reason: 11D itinerary only says puja by the lake; user unconfirmed", "Decision: Indian-language headings swap A/B halves (Our promise/to every yatri; Temples/you will visit) — Reason: natural word order", "Decision: brand PROMISE porter line ends '– paid separately'; excl lists say same — Reason: user said porterage paid separately on all yatras", "Decision: travel insurance in Kailash inclusions; exclusion reworded to medical beyond insurance cover — Reason: user confirmed", "Decision: Kailash WHY box drops Free orientation + Family-like yatra — Reason: page overflow; covered elsewhere"]
* **Next Action:** Get native-speaker proofreading of te/hi/kn/ta promise + temple strings

### Remaining Queue
- [ ] Ask user for photos of Brahmaputra and Doleshwor Mahadev; add to guide/img and TEMPLES img keys
- [ ] Confirm whether 11D package includes Rudrabhishekam/Pitru tarpanam/holy bath; update PKG temples chips
- [ ] On 22 Dec 2026 collect testimonials + children's policy; add testimonials page

## 🛠️ Modified Files Delta
* .claude/skills/punya-kshetras-brand/engine/brand.py: YATRIS, TRUSTED, PROMISE, CARE_SHORT, PAY_SHORT; porter line paid separately
* .claude/skills/punya-kshetras-brand/engine/gen.py: promise page, temples page + TPCSS, back-page YATRIS, pay line
* .claude/skills/punya-kshetras-brand/engine/poster.py + i18n.py: care strip + fit loop
* .claude/skills/punya-kshetras-brand/assets/i18n/{te,hi,kn,ta}.json: promise + temples strings
* .claude/skills/punya-kshetras-brand/{SKILL.md,reference/brand.md,reference/content-rules.md,engine/PACKAGE_SPEC.md}: docs for new fields/rules
* yatras/kailash-mansarovar-2027/guide/{content.py,make_guide.py,make_poster.py,make_master.py,make_gallery.py,guide.css}: USPS doctor, promise page, temples page, insurance, porter excl, Doleshwor day 2, care strips
* yatras/*/package.py: PKG['temples'] appended; Haridwar/11D porterage excl; 11D travel insurance
* yatras/*/i18n/{te,hi,kn,ta}.json: temple strings
* yatras/haridwar-ardh-kumbh-2027/{batch_poster.py,whatsapp/*.txt}: care strip, new lines
* docs/**: rebuilt PDFs/JPGs, skill zip

## 🚫 Failed Approaches (DO NOT RETRY)
* Approach: separate care strip div on Kailash master poster → Result: USP row clipped under footer → Lesson: merge into trust box as small line, shorten text, shift body top
* Approach: Haridwar WhatsApp payment line from missing brand key → Result: 'None' written → Lesson: compose from existing PROMISE item translations
* Approach: zip Vaishno via find *Vaishno* → Result: picked Indore files → Lesson: exclude Indore path

## 🔑 Crucial Context & Implicit Rules
* Rebuild all: bash scratchpad all.sh (Kailash render.sh priced+NOPRICE, 11D engine, deliver_vaishno.sh x2, hall.sh Haridwar, WhatsApp copy)
* chk.js output [] = no overflow; page numbers 1-based
* Final zips in scratchpad final/; skill zip excludes __pycache__/node_modules/build/out
* Testimonial names never printed without written permission

## 🙋 User Decisions (made by the human)
- **Kailash includes travel insurance; porterage paid separately on all yatras**
  - Reason: stated by user
- **Add section listing all temples/places visited, with given Kailash overland list incl. Rudrabhishekam, Pitru tarpanam, holy bath at Manasarovar**
  - Reason: showcase places better

## Summary
Added promise points (10,000+ yatris, doctor/oxygen, insurance, 24x7 helpline, part payment, welcome kit, memories) as engine promise page + poster care strip + price-card pay line; Kailash custom generators updated. Added "Temples & holy places you will visit" page to all yatras (engine PKG temples field; Kailash guide TEMPLES). Porterage/pony/palki = arranged in advance, paid separately. Kailash insurance included. Translations via subagents. All rebuilt, delivered to docs/, zips sent, pushed (cd5bb94, e903233).

---
*A short hint surfaces on session start; full context loads only if your next prompt matches a keyword above, or via manual `/handoff-resume`. The same record is available as a sibling `.json` file for external tools.*