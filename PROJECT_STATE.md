# Project State — Administrative Ledger

- As of: **2026-12-13**
- Department: **LIMEN — Department of Perceptual Discrepancies**
- Current artifact: **bootstrap v0.1.0 (committed; Pages deployed)**
- Repository: **https://github.com/Geeboh/LIMEN — bootstrap committed to `main`**
- Programme phase: **M0 / repository commissioned, Pages deployed; independent browser/audio qualification pending**
- Architecture decision: **HTML-first, offline-first, transparent experiment controls**

## Verified within this package

- 149 structured seed phenomena across 12 categories.
- 18 bibliography records with source pages checked at metadata/abstract level; 34 phenomena initially linked to at least one of these references.
- Portal, PHONOMA legacy educational demonstration and Boundary Lab source files included.
- Static tests and file checks provided; they must be run after extraction.
- No external JS, CSS, font or image runtime dependency in the portal.

## Not verified / not accomplished

- No human perception, hearing or illusion success measured for these experiments.
- No live browser playback regression run in this package.
- Repository publication: initial `main` commit `a5d6755cd734c8fa7b2d392741d43427bcc27ba2` verified. Facility Integrity passed (run `48974665202`). The initial Pages run `48974665182` failed; after owner configuration, [run `48974958003`, attempt 2](https://github.com/Geeboh/LIMEN/actions/runs/48974958003) succeeded. The owner reported https://geeboh.github.io/LIMEN/ working. Device/headphone qualification remains outstanding.
- No claim of exhaustive scientific coverage; 115 seed entries still require primary source mapping.
- No general-purpose inverse perceptual compiler or cognitive workload measurement implemented.

## Immediately next

1. Verify extracted files and tests in the target environment.
2. Inspect public Pages navigation and assets on supported browsers; issue #1 is closed and Pages is deployed.
3. Perform M1 source-by-source atlas vetting, prioritizing P0/P1 and recording uncertainty.
4. Browser-test both apparatuses on supported devices and record exact outcomes; local headless Chromium was blocked by policy (`ERR_BLOCKED_BY_ADMINISTRATOR`), not qualified.
5. Approve and implement M2 experiment schema + persistent calibration with opt-in privacy.

**Management status:** The facility has been declared operational. The experimental claims have not.
