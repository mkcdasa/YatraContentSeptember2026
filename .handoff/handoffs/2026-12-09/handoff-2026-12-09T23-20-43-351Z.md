---
date: 2026-12-09T23:20:43.351Z
project: YatraContentSeptember2026
session: a2c47e0d
schema_version: 1
next_steps_count: 5
has_blockers: false
keywords: kailash manasarovar, google sheet, drik panchang, special day, batch dates, haridwar, vaishno devi, punya kshetras
headline: Goal: produce HKGT/Punya Kshetras yatra marketing + ops content (posters, brochures, itineraries, sheets) in repo YatraC
---

# Session Handoff Snapshot
> **Generated:** 12/9/2026, 11:20:43 PM

## 🎯 High-Level Objective
* **Goal:** Goal: produce HKGT/Punya Kshetras yatra marketing + ops content (posters, brochures, itineraries, sheets) in repo YatraContentSeptember2026, branch claude/pensive-galileo-twgsa0. Intent: team sells pilgrimages; content must be accurate (dates, prices, festivals) and on-brand. Latest unit: Kailash Manasarovar 2027 operator quotation turned into Google Sheet with special-day info per batch.

## 📌 Current State & Next Steps
* **Status:** Done: sheet built, formatted, verified via get_values; special days filled for all batches + aerial. Remaining: user to confirm trip durations and Mahashivratri date; several older pending items await user replies.
* **Next Action:** Get user confirmation of Heli/Overland trip durations; if changed, rerun build.py and rewrite Batch Dates K:L

### Remaining Queue
- [ ] Confirm with operator: Mahashivratri 5 Mar (quotation) vs Sat 6 Mar (Drik); USD 3,250 ex KTM; NRI GST
- [ ] Pending older: Vaishno Devi flight card on posters/itineraries (8D source lost, needs rebuild)
- [ ] Pending older: remove PK/HKGT text mentions in Haridwar PDFs?; Haridwar Day 2 ritual timings; original ISKCON logo file
- [ ] Pending older: Kailash visa/permit/insurance inclusion + registration close date; Indore team terms/email/address

## 🛠️ Modified Files Delta
* .claude/settings.json: new; permissions.allow for mcp__Google_Sheets__*, mcp__Google_Drive__*, mcp__Google_Docs__*, mcp__Google_Slides__*

## 🚫 Failed Approaches (DO NOT RETRY)
* Approach: updateSpreadsheetProperties locale en_IN → Result: 'Unsupported locale' rejected whole batch → Lesson: set only timeZone; use custom number pattern for lakhs
* Approach: write '+ GST' text via update_values → Result: #NAME? (parsed as formula) → Lesson: avoid leading + / = in text cells, use 'Plus GST' or apostrophe

## 🔑 Crucial Context & Implicit Rules
* Commit trailer: Co-Authored-By Claude Opus 5.5 + Claude-Session link; push with git push -u origin claude/pensive-galileo-twgsa0; Stop hook expects all changes committed/pushed
* Brand engine: .claude/skills/punya-kshetras-brand/engine (build.sh, brandmode.py, i18n); node scripts must be .cjs (package.json type module)
* Languages: English, Telugu, Hindi, Kannada, Tamil
* Drik Panchang 2027 PDF: 2 pages/month, even page = grid, odd page = festival list (Mar p7 … Oct p21); Bengaluru Amanta
* Sheets: get_spreadsheet returns no revisionId; send batch updates without writeControl

## Key Decisions
- Decision: Heli=11 days, Overland=14 days in yellow Duration column — Reason: quotation gives start dates only; operator screenshot shows 10N/11D heli; overland length unknown
- Decision: special days written as static text computed in scratchpad km/fest.py + build.py — Reason: Drik festival data not in sheet; must re-run if durations change
- Decision: excluded Ishti, Anvadhan, Chandra Darshana; kept Ekadashi/Purnima/Amavasya/Pradosh/Sankranti/Sankashti/major festivals; listed Smarta + Vaishnava Kamika Ekadashi — Reason: ISKCON audience, match screenshot style
- Decision: Drik dates override user screenshot — Reason: screenshot had wrong dates (Janmashtami 22 Aug vs Drik 25 Aug, Varalakshmi 11 vs 13 Aug)
- Decision: '3250&' read as USD 3,250 and NRI tax marked 'Not stated' — Reason: PDF typo/silence; flagged in sheet note
- Decision: lakh grouping via custom pattern [>=100000]##\,##\,##0;##,##0 — Reason: en_IN locale rejected by API

## 🙋 User Contribution (human-authored)
Supplied ISKCON 2027 Quotation PDF, operator 10N/11D heli screenshot with special days, Drik Panchang 2027 PDF + website link; asked for proper Google Sheet with 2027 year and special day/date per batch; asked to stop permission prompts and approved adding settings rules.

## 🙋 User Decisions (made by the human)
- **Add Google connector allow rules to project settings**
  - Reason: Too many approval prompts; blanket approval intended

## Summary
Kailash quotation PDF → Google Sheet https://docs.google.com/spreadsheets/d/1kwKmgTsAMbBdFxdvxy0skTAETEOZiw13OihfDK0uR-E. Tabs: Quotation (sheetId 0, pricing/group/FOC/departure counts via COUNTIF/MINIFS), Batch Dates (1; 45 departures A-L: S.No, date, day, month, category, mode, package, visa, Duration, End Date formula, Special Day, Special Date), Month-wise View (2; FILTER+TEXTJOIN grid May-Sep + aerial block), Aerial Darshan (3; 12 flights, special day F:G). Special days from user's 2027 Drik Panchang PDF festival list pages. Added .claude/settings.json allowing Google Sheets/Drive/Docs/Slides MCP tools (commit 9aed84f pushed).

---
*A short hint surfaces on session start; full context loads only if your next prompt matches a keyword above, or via manual `/handoff-resume`. The same record is available as a sibling `.json` file for external tools.*