# Changelog — Ledger of Apparatus Alterations

This is the technical release history, distinct from fictional scientific bulletins in `reports/observations/`.

## [Unreleased] — 2026-12-13

### LIMEN Research dispatch · OBS-0005 — The reception sign is legible
- Restored the approved WELCOME signage and made atlas full-text status visible and filterable.
- Added full-text source reviews for P-0035 and P-0082; six other P0 records remain at abstract-check status.
- Regenerated the atlas browser data and added source-link/status validation.
- Added a standalone digest and research report. PHONOMA and Boundary Lab implementation files were not changed.

**Department of Public Reassurance:** Awaiting response.

### Qualification register
- Local reception, keyboard focus, atlas filter, PHONOMA and Boundary Lab page loads were checked in OMP-managed headless WebKit.
- The live Pages site loaded, but it remains on the earlier build and does not include these local changes.
- `python3 tools/validate.py`: PASS, 0 problems. `python3 -m unittest discover -s tests -v`: PASS, 9 tests. `node --check app/assets/atlas-seed.js`: PASS.
- No participant data or perceptual outcomes were collected. Chromium, Firefox and physical audio remain unqualified.
- The latest Pages workflow observed was run `49032852173`, successful for remote main SHA `b9eb56610dba6047ecfbf7ff159ba0a7e1b3b7f6`. Local `main` is behind that remote; rebase was blocked by shared-workspace policy. No push or deployment is claimed.

**Research dispatch:** [OBS-0005](reports/observations/OBS-0005.md) and [Reception digest](app/observations/OBS-0005.html).

## Earlier local qualification — OBS-0003
- The previous local qualification and its recorded tests remain in [OBS-0003](reports/observations/OBS-0003.md). It does not include the current atlas source reviews or Reception signage fix.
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
