# Changelog — Ledger of Apparatus Alterations

This is the technical release history, distinct from fictional scientific bulletins in `reports/observations/`.

## [Unreleased] — 2026-12-13

### Updated
- Requalified the deployed Pages site and local file entrypoints; recorded actual browser smoke results, source-review limits and current repository state in OBS-0003.
- Added an accessible Reception digest for OBS-0003. Updated the README, deployment guide, roadmap and project state with verified Pages status.
- No experiment implementation, trial schema, bibliography entry or atlas evidence status changed.

### Verification
- `python3 tools/validate.py`, `python3 -m unittest discover -s tests -v`, Node syntax checks and targeted headless WebKit smoke checks passed after the record was prepared.
- No participant data, perceptual outcome or physical audio measurement was collected. Chromium/Firefox and human/device listening remain unqualified.
- Pages run 48974958003 succeeded for assessed revision `470cdec50df5cbc38bf0ac6ef00347c7adc8c951`; no push or deployment of this local documentation change is claimed.

**Paired report:** [OBS-0003](reports/observations/OBS-0003.md) and [Reception digest](app/observations/OBS-0003.html).

## [0.1.0] — 2026-12-12 (bootstrap committed; Pages not yet deployed)

### Added
- Independent LIMEN project charter, standards and incremental roadmap.
- Offline-first reception portal with local project artwork and searchable atlas.
- PHONOMA HTML demonstrator copied as an unmodified legacy reference from earlier project work.
- Exploratory Boundary Division audiovisual cue interface with JSON response export.
- Machine-readable 149-item seed inventory; 18-entry source bibliography; source sync script.
- Scientific observation format, OMP prompts, CI definitions, validation tests and template documents.

### Qualified caveats
- No participant data or independently measured perceptual results.
- GitHub repository committed; site deployment not confirmed (Pages setup not enabled). No browser runtime certification.
- 115 candidate atlas items still require primary-source linkage.

**Paired report:** [OBS-0001](reports/observations/OBS-0001.md).

### Commissioning observation — 2026-12-12
- Published 52 starter files to `Geeboh/LIMEN` (`a5d6755cd734c8fa7b2d392741d43427bcc27ba2`).
- GitHub Actions integrity workflow passed; Pages workflow failed because the repository has not yet enabled Pages as a GitHub Actions deployment source.
- Browser navigation and audio playback are NOT QUALIFIED in the current test environment.
- Recorded this failure without altering the declared experimental outcomes. See [OBS-0002](reports/observations/OBS-0002.md).
