# Project State — Administrative Ledger

- As of: **2026-12-13**
- Department: **LIMEN — Department of Perceptual Discrepancies**
- Current artifact: **bootstrap v0.1.0; local readiness remediation committed, not deployed**
- Repository: **https://github.com/Geeboh/LIMEN — local `main` began at `470cdec50df5cbc38bf0ac6ef00347c7adc8c951`; `origin/main` is `b9eb56610dba6047ecfbf7ff159ba0a7e1b3b7f6`**
- Programme phase: **M0 facility checks and local WebKit smoke passed; local integration with upstream `main` remains blocked by shared-workspace policy**
- Architecture decision: **HTML-first, offline-first, transparent experiment controls**

## Verified within this package

- 149 structured seed phenomena across 12 categories; 35 have at least one linked source.
- 20 bibliography records: 18 metadata/abstract-level reviews and 2 bounded full-text reviews. Six of eight P0 records remain abstract-checked; two have full-text review.
- Portal, PHONOMA legacy educational demonstration and Boundary Lab source files included. Neither experiment implementation changed in this work.
- `python3 tools/validate.py` passed with 0 problems; `python3 -m unittest discover -s tests -v` passed 9 tests; Node syntax check exited 0. Local Reception, atlas filter, keyboard focus, PHONOMA and Boundary Lab were inspected in OMP-managed headless WebKit.
- Latest public Pages workflow observed: run `49032852173` succeeded on remote SHA `b9eb56610dba6047ecfbf7ff159ba0a7e1b3b7f6`. The public URL loaded the older deployed build; these local changes are not deployed.
- The portal has no external runtime JavaScript, CSS, fonts, telemetry or upload service. The workflow deploys `app/` only.

## Not verified / not accomplished

- No human perception, hearing or illusion success measured. No participant data collected.
- Browser qualification is limited to OMP-managed headless WebKit on Linux; no Chromium/Firefox or physical audio-device qualification.
- Art provenance beyond the existing AI-generated project-illustration statement and PHONOMA legacy licensing remain unverified. Repository license is MIT.
- 114 seed entries remain without a linked source; no claim of exhaustive scientific coverage.
- No general-purpose inverse perceptual compiler or cognitive workload measurement implemented.
- Local `main` is behind `origin/main` by five commits. `git rebase origin/main` was blocked by shared-workspace policy. No workaround or push was attempted. Upstream OBS-0004 and PR-0001 remain preserved on `origin/main`.

## Immediately next

1. Integrate the local remediation with current `origin/main` in an authorized private worktree; preserve OBS-0004, PR-0001 and intervening commits.
2. Review the six abstract-level P0 records at full-text level and keep remaining source gaps in the review queue.
3. Review the minimal trial-record proposal; measure PHONOMA regression behavior before any experiment refactor, then qualify supported browsers and physical audio with consent and controls.

**Management status:** The public facility is reachable. The scientific claims remain unverified.
