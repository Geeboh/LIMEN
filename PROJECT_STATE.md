# Project State — Administrative Ledger

- As of: **2026-12-19**
- Department: **LIMEN — Department of Perceptual Discrepancies**
- Current work: **Local integration commit `8881434af1582142baed6908f09738f596fa307e` contains the department scenes, transitions, and Activity Board. Uncommitted work includes the OBS-0010 page/report, digest and evidence; reaction builder/rules; tests and validator changes; AGENTS and brand guidance; Changelog updates; and 16 current Activity Board screenshots.**
- Repository: **`origin/main` is `7f16d8989cdd2132991f9413444792fb908aaaf1`. The integration branch is one commit ahead and none behind. No deployment is recorded for the integration commit.**
- Programme phase: **Integration source checks and local qualification passed on 2026-12-19. GitHub workflow and deployment for this revision remain unverified.**
- Architecture decision: **HTML-first, offline-first, shared identity and report styles; Research and Public Reassurance remain independent publishers**

## Verified within this package

- 149 seed phenomena across 12 categories; 35 have at least one linked source.
- 20 bibliography records: 16 metadata/abstract-level reviews and 4 bounded full-text reviews. Four of eight P0 records remain abstract-checked; four have full-text review.
- Research Dispatches OBS-0001 through OBS-0009 and Public Reassurance PR-0001 remain separate. OBS-0008 and OBS-0009 have no PR responses; the Changelog says Awaiting Public Reassurance.
- Canonical LIMEN mark uses the approved reference. Four generated SVG variants retain geometry; the two-tone output keeps internal shading.
- Reception, Research, Experiments, Calibration, Archives, PHONOMA, Boundary Lab, observation pages, brand pages, Public Reassurance, and custodial pages exist. The local integration includes department scenes and a static Activity Board. The approved Reception and custodial images, eight custodial notes, and paper-drift presentation remain intact.
- Earlier `main` checks passed validation and 15 unit tests; those historical results do not verify HEAD `8881434`.
- The earlier 42-test integration run had one stale OBS-0008 Reception assertion failure, and the validator run had two link failures. After the route, OBS-0010 link, and escaped-`href` corrections, the 19 December post-edit checks passed validation, 44 tests, brand variants, JavaScript syntax, and `git diff --check`.
- The 32-link OBS-0010 digest smoke resolved all local links. A separate file/HTTP screenshot smoke loaded 32/32 targets at 320×844 and 1280×900 without broken links, resource failures, errors, external requests, or overflow.
- The earlier 320px OBS-0010 digest render measured 392px document width; plain-text Reception SHA-1 measured 374.25px inside a 284px paragraph. Wrapping only the hash in existing `<code>` styling fixed the overflow. Post-fix Chromium passed file and local `/LIMEN/` at 320×844 and 1280×900: viewport-matched widths, all 35 local links resolved per load, no errors, external requests, or overflow. Actual 200% desktop zoom remains unverified.
- Final current-source `/LIMEN/` qualification passed 64 screenshots across eight routes and eight viewports. All images matched requested dimensions, all 23 unique local targets returned HTTP 200, and no overflow, image, request, page, console, or external errors occurred. A first harness-only SVG `href` serialization failure was corrected without source changes before the full pass. Logs/results are under `reports/observations/evidence/OBS-0010/final-responsive-20261219/`; screenshots are under `app/observations/evidence/OBS-0010/final-responsive-20261219/`.
- The local Activity feed contained 55 entries; event-specific evidence is recorded in OBS-0010. Actual 200% desktop zoom, physical-device/screen-reader checks, GitHub workflow, and deployment remain unverified.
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
- HEAD `8881434af1582142baed6908f09738f596fa307e` is the local integration commit, one ahead of `origin/main`. Uncommitted source, records, and evidence remain. These checks cover local source and browser previews only. No GitHub workflow or hosted deployment is recorded for this revision.

## Immediately next

- Finish review of the uncommitted report, evidence, reaction builder, tests, validator, guidance, Changelog, brand guidance, and Activity screenshots. Run checks after the final record updates; the Pages workflow and deployment remain pending.
- Preserve the temporary worktree, recovery archives and unique local work until separately authorized canonical consolidation.
- Do not remove recovery evidence or worktrees as part of this release.
- **Management status:** OBS-0008 and OBS-0009 remain published. Correction commits `a9173dd01b796730f82e20e9519ac696ca167e1f` and `2cfd9b6856dc0c81bb61b2c2851cee13eb98a` remain on `main`; Pages workflows 49497380809 and 49498374053 succeeded for those revisions. OBS-0008 and OBS-0009 still await independent Public Reassurance. Scientific outcomes remain unverified. The current integration candidate is not published.
