# AGENTS.md

<!-- handoff:learnings:begin -->
## Session Learnings (auto-updated by handoff)

### Implicit Rules
- Rebuild chain: build_workbook.py + /mnt/skills/public/xlsx/scripts/recalc.py; maps/build_day_maps.py; marketing build_marketing.py + render.cjs, export_word_data.py + build_word.cjs + soffice (repeat with YATRA_BRAND=bhakti); punya-kshetras make_rows.py, make_imgmap.py, build.sh; kh/build_kh.py + render_kh.cjs; kh/build_posters*.py + render_posters*.cjs
- Node scripts need NODE_PATH=$(npm root -g)
- Living doc edits need ifHash+ifRev on block replaces
- Never print photo credits; no driver tips/optional extras/Who-can-join on creatives
- Commit trailer: Co-Authored-By Claude Opus 5.5 + Claude-Session line; remove __pycache__ and punya-kshetras/out/*.png before commit

### Key Decisions
- Decision: no-train change only in living doc — Reason: user said 'Update in living document ONLY'
- Decision: Day 2 order Tussauds, Soho lunch, British Museum, Akshaya Patra short stop, Manor evening — Reason: agreed in 16 Nov meeting; revised file bullet order was incoherent
- Decision: last night Pisa with 04:30 departure to Malpensa (335 km) — Reason: revised file says overnight Pisa; flagged as open
- Decision: Colosseum outside only on 1 May — Reason: closed on 1 May
- Decision: Florence city tour dropped, Historic Florence removed from UNESCO list (10 sites, 68 attractions) — Reason: revised file has no Florence stop
- Decision: price left untouched (brochures ₹5,49,000 incl flights; latest posters ₹4,60,000 incl visas, flights extra) — Reason: awaiting user decision
- Decision: Bhakti versions never name airlines/departure cities — Reason: standing user rule; enforced via marketing/brand.py FLIGHT_TEXT

<!-- handoff:learnings:end -->
