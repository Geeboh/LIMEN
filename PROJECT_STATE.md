# Project State — Administrative Ledger

- As of: **2026-12-13**
- Department: **LIMEN — Department of Perceptual Discrepancies**
- Current artifact: **OBS-0008 published to GitHub Pages; no release tag issued**
- Repository: **https://github.com/Geeboh/LIMEN — published `main` at `152827c9c142f10cb0756c2c02bf60191bb16978`; release content commit `4bbce14311c1deb86a5b67a30f82e712e66ef082`; local `integration/limen-rollout` matches `origin/main`; merge commit `47e500cea908cd92222a060cffba2bc272d0d429` preserves local `main` `ce9066ad7e3674c9b2538877cb650b561ac8d601` and fetched `origin/main` `0c751f63e0acfd192aa2f94b3c614c3924e8d5f5`**
- Programme phase: **T5 repository reconciliation and OBS-0008 release qualification**
- Architecture decision: **HTML-first, offline-first, shared identity and report styles; the departmental publication streams remain separate**

## Verified within this package

- 149 seed phenomena across 12 categories; 35 have at least one linked source.
- 20 bibliography records: 18 metadata/abstract-level reviews and 2 bounded full-text reviews. Six of eight P0 records remain abstract-checked; two have full-text review.
- Research Dispatches OBS-0001 through OBS-0008 and Public Reassurance PR-0001 remain separate. OBS-0008 has no PR response; the Changelog says Awaiting Public Reassurance.
- Canonical LIMEN mark uses the approved reference. Four generated SVG variants retain geometry; the two-tone output keeps internal shading.
- Reception, PHONOMA, Boundary Lab, observation pages, brand pages, Public Reassurance, and upstream custodial pages exist. The eight custodial notes and paper-drift presentation remain intact.
- `python3 tools/build_brand_variants.py` built four variants; `python3 tools/validate.py` passed with 0 problems; `python3 -m unittest discover -s tests -v` passed 14 tests; both local JavaScript syntax checks exited 0.
- Chrome 157 headless rendered Reception at 10 viewport sizes from 320×844 through 1440×900. Selected Reception, PHONOMA, Boundary Lab, OBS-0004, PR-0001, brand standards and custodial screenshots are retained in `reports/observations/`.
- Pages is enabled. The release deployed in workflow [49084227170](https://github.com/Geeboh/LIMEN/actions/runs/49084227170); publication-status commit `152827c9c142f10cb0756c2c02bf60191bb16978` deployed in workflow [49085188096](https://github.com/Geeboh/LIMEN/actions/runs/49085188096). Chrome 157 headless loaded the deployed Reception, experiments, OBS-0008, PR-0001 and custodial notes.

## Not verified / not accomplished

- No human perception, hearing or illusion success measured; no participant data collected.
- No real-device, headphone, stereo-routing, interruption, touch, screen-reader, 200% zoom or formal contrast qualification.
- The OMP browser daemon could not start without X/`$DISPLAY`. Playwright Fast planning stopped because this static repository has no `package.json`; interactive browser checks were unavailable.
- The 320 px Reception crop shows only part of the physical welcome sign. At 390 px the sign is readable. The approved photograph remains unchanged.
- No approved photoreal department or custodial scene asset exists in this checkout or fetched `origin/main`; the current corridor artwork remains provisional.
- 114 seed entries have no linked source; the atlas is not an exhaustive validated corpus.
- The original local `main` was two commits ahead and 20 behind `origin/main` at integration start. Merge commit `47e500c` preserves both histories. The resulting branch was pushed as a fast-forward to `main`; no rebase, reset, force-push or history deletion was used.

## Immediately next

1. Qualify PHONOMA audio, STOP, channel routing and interruption behavior on real iOS and Android devices.
2. Obtain owner-approved photoreal department and custodial artwork before replacing the provisional corridor illustration.
3. Continue M1 primary-source review; do not promote evidence without verified sources.

**Management status:** OBS-0008 is published at `https://geeboh.github.io/LIMEN/observations/OBS-0008.html`. Pages run 49084227170 succeeded. Scientific outcomes remain unverified.
