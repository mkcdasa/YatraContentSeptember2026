# CLAUDE.md

<!-- handoff:learnings:begin -->
## Session Learnings (auto-updated by handoff)

### Implicit Rules
- Commit trailer: Co-Authored-By Claude Opus 5.5 + Claude-Session link; push with git push -u origin claude/pensive-galileo-twgsa0; Stop hook expects all changes committed/pushed
- Brand engine: .claude/skills/punya-kshetras-brand/engine (build.sh, brandmode.py, i18n); node scripts must be .cjs (package.json type module)
- Languages: English, Telugu, Hindi, Kannada, Tamil
- Drik Panchang 2027 PDF: 2 pages/month, even page = grid, odd page = festival list (Mar p7 … Oct p21); Bengaluru Amanta
- Sheets: get_spreadsheet returns no revisionId; send batch updates without writeControl

### Key Decisions
- Decision: Heli=11 days, Overland=14 days in yellow Duration column — Reason: quotation gives start dates only; operator screenshot shows 10N/11D heli; overland length unknown
- Decision: special days written as static text computed in scratchpad km/fest.py + build.py — Reason: Drik festival data not in sheet; must re-run if durations change
- Decision: excluded Ishti, Anvadhan, Chandra Darshana; kept Ekadashi/Purnima/Amavasya/Pradosh/Sankranti/Sankashti/major festivals; listed Smarta + Vaishnava Kamika Ekadashi — Reason: ISKCON audience, match screenshot style
- Decision: Drik dates override user screenshot — Reason: screenshot had wrong dates (Janmashtami 22 Aug vs Drik 25 Aug, Varalakshmi 11 vs 13 Aug)
- Decision: '3250&' read as USD 3,250 and NRI tax marked 'Not stated' — Reason: PDF typo/silence; flagged in sheet note
- Decision: lakh grouping via custom pattern [>=100000]##\,##\,##0;##,##0 — Reason: en_IN locale rejected by API

<!-- handoff:learnings:end -->
