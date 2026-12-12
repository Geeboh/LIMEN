# Project State — Administrative Ledger

- As of: **2026-12-13**
- Department: **LIMEN — Department of Perceptual Discrepancies**
- Current artifact: **bootstrap v0.1.0; Pages enabled and deployed**
- Repository: **https://github.com/Geeboh/LIMEN — `main` at assessed revision `470cdec50df5cbc38bf0ac6ef00347c7adc8c951`**
- Programme phase: **M0 package checks and headless WebKit smoke passed; human and device qualification pending**
- Architecture decision: **HTML-first, offline-first, transparent experiment controls**

## Verified within this package

- 149 structured seed phenomena across 12 categories.
- 18 bibliography records with source pages checked at metadata/abstract level; 34 phenomena initially linked to at least one of these references.
- Portal, PHONOMA legacy educational demonstration and Boundary Lab source files included.
- `python3 tools/validate.py`, the Python unit tests, inline JavaScript parsing, and requested local browser smoke checks pass; see OBS-0003 for exact results and limits.
- Portal runtime uses local assets; no external runtime JavaScript, CSS, fonts, telemetry or upload service was observed.

## Not verified / not accomplished

- No human perception, hearing or illusion success measured for these experiments.
- Browser qualification is limited to OMP-managed headless WebKit on Linux; no Chromium/Firefox, physical audio device or headphone listening qualification.
- GitHub Pages is enabled. Deployment run `48974958003` succeeded for `470cdec50df5cbc38bf0ac6ef00347c7adc8c951`; the published URL returned HTTP 200. The earlier failed run `48974665182` remains in OBS-0002.
- No claim of exhaustive scientific coverage; 115 seed entries remain without linked sources. Eight P0 entries remain abstract-checked at most; P-0035 lacks a linked source, and full methods were not reviewed.
- No general-purpose inverse perceptual compiler or cognitive workload measurement implemented.

## Immediately next

1. Review P0 primary-source methods and operational definitions; source P-0035 before changing its status.
2. Qualify local and hosted behavior in supported Chromium and Firefox, then test physical audio hardware without claiming human outcomes.
3. Review the minimal M2 trial-record proposal before changing either experiment's capture format.

**Management status:** Pages is open. The experimental claims remain unverified.
