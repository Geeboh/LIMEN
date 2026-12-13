# Project State — Administrative Ledger

- As of: **2026-12-14**
- Department: **LIMEN — Department of Perceptual Discrepancies**
- Current artifact: **OBS-0009 is published. The integration branch now includes the owner-approved custodial photograph, door-only keyboard link, and responsive evidence; final validation, commit, and publication remain.**
- Repository: **https://github.com/Geeboh/LIMEN — integration branch `integration/limen-rollout` starts at `origin/main` commit `88b66bacfe891eea383904a34aa348231c237b32`; the current local rollout has not been published**
- Programme phase: **Four offline-first department scenes and OBS-0009 publication**
- Architecture decision: **HTML-first, offline-first, shared identity and report styles; the departmental publication streams remain separate**

## Verified within this package

- 149 seed phenomena across 12 categories; 35 have at least one linked source.
- 20 bibliography records: 18 metadata/abstract-level reviews and 2 bounded full-text reviews. Six of eight P0 records remain abstract-checked; two have full-text review.
- Research Dispatches OBS-0001 through OBS-0009 and Public Reassurance PR-0001 remain separate. OBS-0008 and OBS-0009 have no PR responses; the Changelog says Awaiting Public Reassurance.
- Canonical LIMEN mark uses the approved reference. Four generated SVG variants retain geometry; the two-tone output keeps internal shading.
- Reception, four department scenes, PHONOMA, Boundary Lab, observation pages, brand pages, Public Reassurance, and upstream custodial pages exist. The eight custodial notes and paper-drift presentation remain intact.
- `python3 tools/build_brand_variants.py` built four variants; `python3 tools/validate.py` passed with 0 problems; `python3 -m unittest discover -s tests -v` passed 15 tests; all local JavaScript syntax checks exited 0.
- Chrome 157 headless rendered Reception at 10 viewport sizes from 320×844 through 1440×900. The four scenes and OBS-0009 rendered at 320×844 and 1280×900; the ten images are published in `app/observations/evidence/` and linked from the docket. Reception captures remain in `reports/observations/`.
- Pages is enabled. The published base revision `6ba6373ad6081169b139b989999f7df0246ccd91` passed Pages workflow `49089821750`. OBS-0009 and its ten Evidence Docket images returned HTTP 200 after workflow `49089529669`. The OBS-0003 restoration and custodial layout follow-up are not yet deployed.

## Not verified / not accomplished

- No human perception, hearing or illusion success measured; no participant data collected.
- No real-device, headphone, stereo-routing, interruption, touch, screen-reader, 200% zoom or formal contrast qualification.
- The OMP headed browser could not start without X/`$DISPLAY`. Managed headless Chromium completed local layout and keyboard-route checks for the custodial pages. No real-device or assistive-technology tests were run.
- The 320 px Reception crop shows only part of the physical welcome sign. At 390 px the sign is readable. The approved photograph remains unchanged.
- No approved custodial photograph was available at OBS-0008 publication. The owner-approved asset is now integrated locally; this rollout is not yet published.
- The original local `main` was two commits ahead and 20 behind `origin/main` at integration start. Merge commit `47e500c` preserves both histories. The resulting branch was pushed as a fast-forward to `main`; no rebase, reset, force-push or history deletion was used.

## Immediately next

1. Qualify PHONOMA audio, STOP, channel routing and interruption behavior on real iOS and Android devices.
2. Commit the verified custodial rollout. Check target history and Pages before publication.
3. Continue M1 primary-source review; do not promote evidence without verified sources.

**Management status:** OBS-0008 remains live at `https://geeboh.github.io/LIMEN/observations/OBS-0008.html`. OBS-0009 is live at `https://geeboh.github.io/LIMEN/observations/OBS-0009.html`; all ten Evidence Docket images returned HTTP 200 after workflow 49089529669. OBS-0003's current restored record awaits its own validation and deployment. Scientific outcomes remain unverified.
