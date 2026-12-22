# Project State — Administrative Ledger

- As of: **2026-12-20**
- Current registry (2026-12-23): 4 entries (AUD-001, BDY-001, VIS-001, COM-001); no record was removed. OBS-0011's three-entry count is a historical 2026-12-21 checkpoint, not current state.
- Department: **LIMEN — Department of Perceptual Discrepancies**
- Current work: **PR #3 reconciled the bounded Activity Board, in-character copy and Reception card corrections into `main` at `9e1844378b877645638a5c59305c92f15db8a290`; hosted verification passed.**
- Product source release: **PR #3 reached `main` at `9e1844378b877645638a5c59305c92f15db8a290`; documentation-only PR #4 added the deployment record at `d6db2cfc3ab7ecde7929fd1213cd5fc448c8b5aa`. Pages run `50554918803` succeeded.**
- Programme phase: **Live smoke returned HTTP 200 for 14 HTML pages and four assets; 13 in-character pages contain no Evidence Docket or GitHub workflow references. The deployed 58-entry feed contains only titles, reactions and local records. Physical-device, screen-reader, real-pointer zoom, and actual 200% desktop-zoom checks remain unverified.**
- Follow-up correction is published. Approved Reception artwork is unchanged; automated tests verify its existing blob.
- Architecture decision: **HTML-first, offline-first, shared identity and report styles; Research and Public Reassurance remain independent publishers**

## Verified within this package

- 149 seed phenomena across 12 categories; 35 have at least one linked source.
- 20 bibliography records: 16 metadata/abstract-level reviews and 4 bounded full-text reviews. Four of eight P0 records remain abstract-checked; four have full-text review.
- Research Dispatches OBS-0001 through OBS-0009 and Public Reassurance PR-0001 remain separate. OBS-0008 and OBS-0009 have no PR responses; the Changelog says Awaiting Public Reassurance.
- Canonical LIMEN mark uses the approved reference. Four generated SVG variants retain geometry; the two-tone output keeps internal shading.
- Reception, Research, Experiments, Calibration, Archives, PHONOMA, Boundary Lab, observation pages, brand pages, Public Reassurance, and custodial pages exist. The local integration includes department scenes and a static Activity Board. The approved Reception and custodial images, eight custodial notes, and paper-drift presentation remain intact.
- Earlier `main` checks passed validation and 15 unit tests; those historical results do not verify current integration HEAD `ab470ac64e81ecc5c585b415611f8f3b7fb89b45`.
- The earlier 42-test integration run had one stale OBS-0008 Reception assertion failure, and the validator run had two link failures. After the route, OBS-0010 link, and escaped-`href` corrections, the 19 December post-edit checks passed validation, 44 tests, brand variants, JavaScript syntax, and `git diff --check`.
- The 32-link OBS-0010 digest smoke resolved all local links. A separate file/HTTP screenshot smoke loaded 32/32 targets at 320×844 and 1280×900 without broken links, resource failures, errors, external requests, or overflow.
- The earlier 320px OBS-0010 digest render measured 392px document width; plain-text Reception SHA-1 measured 374.25px inside a 284px paragraph. Wrapping only the hash in existing `<code>` styling fixed the overflow. Post-fix Chromium passed file and local `/LIMEN/` at 320×844 and 1280×900: viewport-matched widths, all 35 local links resolved per load, no errors, external requests, or overflow. Actual 200% desktop zoom remains unverified.
- Final current-source `/LIMEN/` qualification passed 64 screenshots across eight routes and eight viewports. All images matched requested dimensions, all 23 unique local targets returned HTTP 200, and no overflow, image, request, page, console, or external errors occurred. A first harness-only SVG `href` serialization failure was corrected without source changes before the full pass. Logs/results are under `reports/observations/evidence/OBS-0010/final-responsive-20261219/`; screenshots are under `app/observations/evidence/OBS-0010/final-responsive-20261219/`.
- The deployed Activity Board feed at `af999cf87af14f15a7f0a4eb89c5b2b05d6b5a39` contains 55 entries. Actual 200% desktop zoom, physical-device checks, and screen-reader checks remain unverified.
- The 16-case Activity Board matrix used eight viewports in file and local HTTP modes with a feed generated at HEAD `8881434`, containing 55 entries. e46 is major and 888 is scientific, both with Research, Public Reassurance, then Janitor reactions. Captures are under `app/observations/evidence/OBS-0010/activity-current/`.
- Reception blob `32f9864db4070ed01cad648744d171482b2fc89a` matched HEAD and worktree. All four department WebPs measured 2400×1350 and matched Reception tiles and page heroes.
- Chrome 157 headless rendered Reception at 10 viewport sizes from 320×844 through 1440×900. The four department scenes and OBS-0009 rendered at 320×844 and 1280×900. Those source-branch captures remain under `app/observations/evidence/`.
- Static source scans on the source integration branch found no remote scripts, stylesheets, images, iframes, or outbound API dependencies.
- Pages workflow [49498374053](https://github.com/Geeboh/LIMEN/actions/runs/49498374053) succeeded for the earlier `main` revision `2cfd9b6856dc0c81bb61b2c2851cee13eb98a`; Reception, both custodial pages, Research, and External Reference returned HTTP 200. This historical deployment does not verify the integration commit.

## Not verified / not accomplished

- No human perception, hearing or illusion success measured; no participant data collected.
- No real-device, headphone, stereo-routing, interruption, touch, screen-reader, 200% zoom or formal contrast qualification.
- The OMP headed browser could not start without X/`$DISPLAY`. Managed headless Chromium completed local layout and keyboard-route checks for the custodial pages. No real-device or assistive-technology tests were run.
- The repository has a root MIT license; a complete asset-specific rights inventory was not found.
- T17 headless Chromium checks passed at 320×844, 390×844, 768×1024, and 1280×900. The welcome sign remained visible, the page had no horizontal overflow, and Reception navigation and actions worked. Door pointer and keyboard checks passed. The source photograph was not changed.
- The owner-approved custodial photograph is integrated in the temporary branch. The eight shift notes and paper treatment remain intact. Real-device, screen-reader, 200% zoom, formal contrast, physical audio, and perceptual checks remain unverified.
- PR #2 merged source commit `ab470ac64e81ecc5c585b415611f8f3b7fb89b45` to `main` as `af999cf87af14f15a7f0a4eb89c5b2b05d6b5a39`. Validate run `50395264017` and Pages run `50395264153` passed. The live `/LIMEN/` smoke recorded 18 route loads, 410 local links, five decoded WebPs, an unchanged Reception blob `32f9864db4070ed01cad648744d171482b2fc89a`, and a 55-entry feed with the deployed event's three voices. The initial OAuth push lacked `workflow` scope; authorized device authentication then succeeded. Public Reassurance remains awaited. Physical-device, screen-reader, and actual 200% zoom checks remain unverified. Preserve the dirty log, status notes, `.runtime/`, unselected evidence, registration, canonical checkout, and recovery checkpoint. `omp worktree list --json` is empty and `omp worktree clear --dry-run` finds no orphaned worktrees, so no supported safe retirement path exists.

## Immediately next

- PR #3 merged and Pages deployment verified at `9e1844378b877645638a5c59305c92f15db8a290`. Remaining work is safe workspace retirement, not product integration.
- Retain the linked integration worktree, its uncommitted evidence and registration, and `/tmp/limen-recovery-XSU9OW`: the canonical checkout remains dirty, and `omp worktree list` reported no agent-managed entries. Do not synchronize or retire without recoverability and supported-workflow confirmation.
- **Management status:** OBS-0008 and OBS-0009 remain published and await independent Public Reassurance. PR #3 corrected the deployed site. Perceptual results, physical-device checks, assistive-technology checks, and actual 200% browser zoom remain unverified.
