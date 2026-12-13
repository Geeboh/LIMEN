# Ledger of Apparatus Alterations

*Maintained by the Department of Perceptual Discrepancies, with unsolicited assistance from the Department of Public Reassurance.*

## [Unreleased] — The Explanatory Labels Have Been Reassigned (2026-12-13)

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

### LIMEN Research dispatch · OBS-0004 — WE'VE INVENTED ANOTHER DEPARTMENT!
- Research established independent OBS dispatches and separate numbered Public Reassurance correspondence, each with its own authorship and public reading room.
- The exact experimental evidence, release versions, tests, and negative findings remain inspectable.
- Read the [Research dispatch OBS-0004](reports/observations/OBS-0004.md).

**Department of Public Reassurance interjects — [PR-0001](reports/reassurance/PR-0001.md):** We have become aware of Research's proclamation that another department has been invented. We can confirm that separate publication records and linked browser pages have been commissioned. To be clear: software documentation has gained two distinct narrators. No additional humans, corridors or human perceptual effects have been created by this operation. Research is continuing to describe this as a major breakthrough. We do not currently have the authority to prevent them from using exclamation marks.

### Apparatus alterations
- Adopted one institutional voice for Observation Reports, report templates, release instructions, and the Changelog.
- Removed theatrical genre labels from report headings; the Evidence Docket retains real test results, limitations, and exact source references.
- Recorded later Pages recovery: [deployment run 48974958003 (attempt 2)](https://github.com/Geeboh/LIMEN/actions/runs/48974958003) succeeded, and the repository owner confirmed the public entrance was accessible.
- Issued [OBS-0003](reports/observations/OBS-0003.md), an editorial observation without new perceptual findings.

### Outstanding irregularities
- No new perceptual experiment, subjective response, or headphone playback has been qualified by this editorial change.
- CI and site-link checks for this new revision require post-commit verification.

**The Department of Public Reassurance interjects:** The explanatory labels have been retired at Research's request. We can confirm that the release notes still contain test outcomes, defect records and actual revisions. We are unable to confirm that management understands the difference.

## [0.1.0] — Reception Established (2026-12-12)

### Apparatus alterations
- Commissioned independent LIMEN charter, scientific governance, research standards and staged roadmap.
- Installed offline-first Reception with local artwork and searchable Perceptual Atlas.
- Preserved the PHONOMA educational HTML demonstrator and added the Boundary Division audiovisual cue interface.
- Catalogued 149 candidate phenomena with 18 bibliography records, with further primary-source reviews outstanding.
- Added OMP prompts, reports, CI definitions, validation tests and experiment templates.
- Published the initial 52 starter files as [`a5d6755`](https://github.com/Geeboh/LIMEN/commit/a5d6755cd734c8fa7b2d392741d43427bcc27ba2).

### Observations and irregularities
- Initial [Facility Integrity workflow passed](https://github.com/Geeboh/LIMEN/actions/runs/48974665202).
- The first [Pages workflow failed](https://github.com/Geeboh/LIMEN/actions/runs/48974665182) because Pages wasn't yet enabled; subsequent recovery is documented above.
- Browser audio and visual perception were not qualified in the original testing environment.
- No human perceptual results were measured. The atlas inventory is not an exhaustive validated corpus.

**The Department of Public Reassurance interjects:** The source facility was successfully installed. Its public entrance was briefly located in a settings menu. Research has requested that we classify this as a functional spatial anomaly. We have classified it as a deployment failure.

**Paired records:** [OBS-0001](reports/observations/OBS-0001.md) · [OBS-0002](reports/observations/OBS-0002.md).
