# Project State — Administrative Ledger

- As of: **2026-12-14**
- Department: **LIMEN — Department of Perceptual Discrepancies**
- Current artifact: **OBS-0009 is published. The owner-approved custodial photo and keyboard-accessible door target are locally validated on `integration/limen-rollout`; no deployment is claimed.**
- Repository: **https://github.com/Geeboh/LIMEN — integration branch `integration/limen-rollout` starts at `origin/main` commit `88b66bacfe891eea383904a34aa348231c237b32`; the current local rollout has not been published**
- Programme phase: **Four offline-first department scenes and OBS-0009 publication**
- Architecture decision: **HTML-first, offline-first, shared identity and report styles; the departmental publication streams remain separate**

## Verified within this package

- 149 seed phenomena across 12 categories; 35 have at least one linked source.
- 20 bibliography records: 17 metadata/abstract-level reviews and 3 bounded full-text reviews. Five of eight P0 records remain abstract-checked; three have full-text review.
- Research Dispatches OBS-0001 through OBS-0009 and Public Reassurance PR-0001 remain separate. OBS-0008 and OBS-0009 have no PR responses; the Changelog says Awaiting Public Reassurance.
- Canonical LIMEN mark uses the approved reference. Four generated SVG variants retain geometry; the two-tone output keeps internal shading.
- Reception, four department scenes, PHONOMA, Boundary Lab, observation pages, brand pages, Public Reassurance, and upstream custodial pages exist. The eight custodial notes and paper-drift presentation remain intact.
- `python3 tools/build_brand_variants.py` built four variants; `python3 tools/validate.py` passed with 0 problems; `python3 -m unittest discover -s tests -v` passed 15 tests; all local JavaScript syntax checks exited 0.
- Chrome 157 headless rendered Reception at 10 viewport sizes from 320×844 through 1440×900. The four scenes and OBS-0009 rendered at 320×844 and 1280×900; the ten images are published in `app/observations/evidence/` and linked from the docket. Reception captures remain in `reports/observations/`.
- Static source scans found no remote script, stylesheet, image, iframe or outbound API dependencies. External URLs are navigation links.
- Pages is enabled with workflow publishing. Latest run `49095518984` succeeded for `origin/main` at `88b66bacfe891eea383904a34aa348231c237b32`; Reception, OBS-0003 and OBS-0009 returned HTTP 200. The current three-commit integration branch is not deployed.

## Not verified / not accomplished

- No human perception, hearing or illusion success measured; no participant data collected.
- No real-device, headphone, stereo-routing, interruption, touch, screen-reader, 200% zoom or formal contrast qualification.
- The OMP headed browser could not start without X/`$DISPLAY`. Managed headless Chromium completed local layout and keyboard-route checks for the custodial pages. No real-device or assistive-technology tests were run.
- The repository has a root MIT license; a complete asset-specific rights inventory was not found.
- The 320 px Reception crop shows only part of the physical welcome sign. At 390 px the sign is readable. The approved photograph remains unchanged.
- No approved custodial photograph was available at OBS-0008 publication. The owner-approved asset is now integrated locally; this rollout is not yet published.
- The original local `main` was two commits ahead and 20 behind `origin/main` at integration start. Merge commit `47e500c` preserves both histories. The resulting branch was pushed as a fast-forward to `main`; no rebase, reset, force-push or history deletion was used.

## Immediately next

1. Review the five remaining abstract-checked P0 records at primary full text where accessible; preserve abstract-only status when full text is unavailable.
2. Complete the outstanding mobile, accessibility and experiment checks. Qualify PHONOMA audio on real iOS and Android devices before making playback claims.
3. Publish the three local commits only after final review; confirm the Pages run and deployed revision.

**Management status:** OBS-0008 and OBS-0009 remain live. OBS-0003's current digest is live and byte-identical to the local page. The approved custodial follow-up is committed locally and not deployed. Scientific outcomes remain unverified.
