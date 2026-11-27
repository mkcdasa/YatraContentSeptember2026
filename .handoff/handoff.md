---
date: 2026-11-27T09:24:36.893Z
project: YatraContentSeptember2026
session: b91bb656
schema_version: 1
next_steps_count: 4
has_blockers: false
keywords: london europe yatra, living document, no trains coach, itinerary_data, posters, vina world, bhakti yatra, brochure
headline: London & Europe Yatra 2027 (17 Apr–2 May, 8 countries) marketing + ops content for Hare Krishna Golden Temple / Punya Ks
---

# Session Handoff Snapshot
> **Generated:** 11/27/2026, 9:24:36 AM

## 🎯 High-Level Objective
* **Goal:** London & Europe Yatra 2027 (17 Apr–2 May, 8 countries) marketing + ops content for Hare Krishna Golden Temple / Punya Kshetras and Bhakti Yatra (HKM Indore). Goal: keep living doc, itinerary data, PDFs, brochures, posters consistent with team's latest plan so sales material matches what Vina World (tour operator) delivers.

## 📌 Current State & Next Steps
* **Status:** Done: repo regenerated to 19 Nov plan, committed+pushed on claude/new-session-yaq8x4. Living doc (Claude Docs project 41969992-a942-449c-8cfc-39fa59681168, node 01869f60-e37d, https://claude.ai/artifact/96kSc9Lverwvxj1phuNgjZ) updated to all-coach plan: Day 4 London→Paris coach + Channel crossing; Seine cruise + ISKCON Paris moved to Day 5; Day 11 coach Lucerne→Interlaken; Day 14 coach Mestre 05:45→Rome 12:30. Remaining: repo outputs still show Eurostar, Luzern–Interlaken Express, Frecciarossa because user restricted change to living doc.
* **Next Action:** Get user/Vina World answers: Channel crossing for coach (ferry vs Le Shuttle, itself a train); driver hours Days 4, 5, 14, 15; Rome ZTL permit; Pisa 04:30 vs night near Malpensa; price ₹5,49,000 vs ₹4,60,000

### Remaining Queue
- [ ] Attraction count drops to 66 without Luzern–Interlaken Express and Frecciarossa — update posters if no-train change is propagated
- [ ] If asked, propagate no-train plan into itinerary_data.py and regenerate all outputs via the rebuild chain
- [ ] Translated language posters (marketing/lang) not yet updated to 19 Nov plan

## 🛠️ Modified Files Delta
* itineraries/london-europe-yatra/itinerary_data.py: Days 2–16 rewritten to 19 Nov plan, new PLACES, pros/cons, tickets, booking, hotels, budget
* itineraries/london-europe-yatra/maps/build_day_maps.py: FIX coords for new places
* itineraries/london-europe-yatra/doc_markdown.py: summary/meal/section prose
* itineraries/london-europe-yatra/marketing/build_marketing.py, build_word.cjs, brand.py, build_photo_poster.py: day text, route map, Bhakti flight strip
* itineraries/london-europe-yatra/punya-kshetras/package.py, kh/kh_days.py, kh/build_kh.py: attractions, day pages, route map, stays
* itineraries/london-europe-yatra/punya-kshetras/kh/build_posters*.py, render_posters6.cjs: counts 68/10, file names

## 🚫 Failed Approaches (DO NOT RETRY)
* Approach: multi-line exact string replacements in punya-kshetras/package.py → Result: assert failures from indentation differences → Lesson: use line-based or regex edits
* Approach: Docs find with within kind blocks → Result: refused, within supports only cell → Lesson: replace whole paragraph by id with ifHash+ifRev
* Approach: pasting full doc_markdown day tables → Result: very long payloads → Lesson: use compact generator (scratchpad gen/compact.py) with shortened text

## 🔑 Crucial Context & Implicit Rules
* Rebuild chain: build_workbook.py + /mnt/skills/public/xlsx/scripts/recalc.py; maps/build_day_maps.py; marketing build_marketing.py + render.cjs, export_word_data.py + build_word.cjs + soffice (repeat with YATRA_BRAND=bhakti); punya-kshetras make_rows.py, make_imgmap.py, build.sh; kh/build_kh.py + render_kh.cjs; kh/build_posters*.py + render_posters*.cjs
* Node scripts need NODE_PATH=$(npm root -g)
* Living doc edits need ifHash+ifRev on block replaces
* Never print photo credits; no driver tips/optional extras/Who-can-join on creatives
* Commit trailer: Co-Authored-By Claude Opus 5.5 + Claude-Session line; remove __pycache__ and punya-kshetras/out/*.png before commit

## Key Decisions
- Decision: no-train change only in living doc — Reason: user said 'Update in living document ONLY'
- Decision: Day 2 order Tussauds, Soho lunch, British Museum, Akshaya Patra short stop, Manor evening — Reason: agreed in 16 Nov meeting; revised file bullet order was incoherent
- Decision: last night Pisa with 04:30 departure to Malpensa (335 km) — Reason: revised file says overnight Pisa; flagged as open
- Decision: Colosseum outside only on 1 May — Reason: closed on 1 May
- Decision: Florence city tour dropped, Historic Florence removed from UNESCO list (10 sites, 68 attractions) — Reason: revised file has no Florence stop
- Decision: price left untouched (brochures ₹5,49,000 incl flights; latest posters ₹4,60,000 incl visas, flights extra) — Reason: awaiting user decision
- Decision: Bhakti versions never name airlines/departure cities — Reason: standing user rule; enforced via marketing/brand.py FLIGHT_TEXT

## 🙋 User Decisions (made by the human)
- **Whole tour by coach, no trains; update living document only**
  - Rejected: Eurostar, Luzern–Interlaken Express, Frecciarossa
- **Apply revised 19 Nov itinerary file everywhere**

## Summary
Applied team's revised 19 Nov plan (16_Days_Europe_Spiritual_Itinerary_191126.pdf) to itinerary_data.py; regenerated Excel, day maps, Word/PDF itineraries (HKGT + Bhakti), marketing brochure/posters, Punya Kshetras brochures, all poster sets (attractions 68, UNESCO 10). Added 16 Nov Vina World meeting notes to living doc. 23 Nov: user said no trains, all coach — applied to LIVING DOC ONLY (rev 142).

---
*A short hint surfaces on session start; full context loads only if your next prompt matches a keyword above, or via manual `/handoff-resume`. The same record is available as a sibling `.json` file for external tools.*