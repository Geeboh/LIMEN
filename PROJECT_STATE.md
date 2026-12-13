# Project State — Administrative Ledger

- As of: **2026-12-13**
- Department: **LIMEN — Department of Perceptual Discrepancies**
- Current artifact: **integrated local release candidate; no new commit, push or deployment yet**
- Repository: **https://github.com/Geeboh/LIMEN — branch `integration/limen-rollout`; fetched `origin/main` base `0c751f63e0acfd192aa2f94b3c614c3924e8d5f5`; local `main` parent `ce9066ad7e3674c9b2538877cb650b561ac8d601`**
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
- Pages is enabled. The latest observed deployment before this integration succeeded at remote SHA `0c751f63e0acfd192aa2f94b3c614c3924e8d5f5`; the current local candidate is not deployed.

## Not verified / not accomplished

- No human perception, hearing or illusion success measured; no participant data collected.
- No real-device, headphone, stereo-routing, interruption, touch, screen-reader, 200% zoom or formal contrast qualification.
- The OMP browser daemon could not start without X/`$DISPLAY`. Playwright Fast planning stopped because this static repository has no `package.json`; interactive browser checks were unavailable.
- The 320 px Reception crop shows only part of the physical welcome sign. At 390 px the sign is readable. The approved photograph remains unchanged.
- No approved photoreal department or custodial scene asset exists in this checkout or fetched `origin/main`; the current corridor artwork remains provisional.
- 114 seed entries have no linked source; the atlas is not an exhaustive validated corpus.
- Local `main` was two commits ahead and 20 behind `origin/main`. No rebase, reset, force-push or history deletion was used. The integration merge is still pending its merge commit.

## Immediately next

1. Run the final checks after the last source and documentation edits.
2. Complete the merge and commit the release only after checks pass.
3. Re-fetch `origin/main`, push only if the target remains safe, and verify the resulting Pages run and deployed base path.
4. Continue M1 primary-source review; do not promote evidence without verified sources.
5. Qualify mobile audio on real iOS/Android devices and request approved photoreal corridor art before replacing the provisional asset.

**Management status:** The public facility remains reachable at its previously verified revision. The integrated candidate has not been published. Scientific outcomes remain unverified.
