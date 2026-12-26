# CLAUDE.md

<!-- handoff:learnings:begin -->
## Session Learnings (auto-updated by handoff)

### Implicit Rules
- Rebuild all: bash scratchpad all.sh (~20 min, run in background); copies out/photo-posters into both docs folders
- Photo poster names: Kailash-Yatra-2027-[Helicopter-|NRI-]Photo-Poster-NN-Name.{jpg,pdf}, 1080x1350, rendered by engine rposter.js
- Final zips in scratchpad final/: Kailash-Manasa-Sarovar-2027-Final.zip (all incl no-price), Kailash-2027-Photo-Posters-30.zip
- Testimonial names never printed without written permission

### Key Decisions
- Decision: generic captions, no names — Reason: CLAUDE.md rule, testimonial names need written permission
- Decision: heli day pages use only Kailash/Mansarovar/parikrama own photos — Reason: June 2026 group travelled overland; Nepal/road shots would mislead on heli days
- Decision: low-res partner heli/flight screenshots (~400px) only as small framed tiles/polaroids — Reason: blurry when full-bleed
- Decision: make_photo_posters.py exposes write(posters,prefix); make_heli_posters.py and make_nri_posters.py import it and override module J (image path) and css — Reason: share TOP/BAR/STAMP/full() without duplicating
- Decision: photo posters built only in priced render run into out/photo-posters — Reason: building into out/no-price broke cp out/no-price/*.*
- Decision: NRI posters carry no prices/dates; claims sourced from guide (63 visa-free countries, no age limit for foreign passports, 5% GST no TCS, free orientation, heli ex LKO/KTM, overland ex KTM)

<!-- handoff:learnings:end -->
