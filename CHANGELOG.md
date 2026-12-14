# Ledger of Apparatus Alterations

*Maintained by the Department of Perceptual Discrepancies, with unsolicited assistance from the Department of Public Reassurance.*

## [Unreleased] — 2026-12-13

### LIMEN Research dispatch · OBS-0005 — The reception sign is legible
- Restored the approved WELCOME signage and made atlas full-text status visible and filterable.
- Added full-text source reviews for P-0035 and P-0082; six other P0 records remain at abstract-check status.
- Regenerated the atlas browser data and added source-link/status validation.
- Added a standalone digest and research report. PHONOMA and Boundary Lab implementation files were not changed in OBS-0005.

**Department of Public Reassurance:** Awaiting Public Reassurance.

### LIMEN Research dispatch · OBS-0006 — THE HEADING IS DISSOLVING. THE SIGN IS STILL HERE.
- Moved Reception presentation and filter behavior into local `app/assets/reception.css` and `app/assets/reception.js`; `atlas-seed.js` remains the separate data asset.
- Matched the opening wordmark font to the top-menu LIMEN brand. Added a static right-side fade with a solid fallback and no mask on narrow screens.
- Preserved in-flight Boundary Lab and report responsive CSS. Corrected the narrow-screen and landscape Reception composition after screenshot review.

**Department of Public Reassurance:** Awaiting Public Reassurance.

### LIMEN Research dispatch · OBS-0007 — Complex pitches, precise questions!
- Reviewed the full text of primary source SRC-002. Promoted SRC-002 and P-0004 to `full_text_checked` with the source's small-sample and stimulus-specific limits.
- Audited all eight P0 entries against six linked primary records. Five remain abstract-checked and in the full-text review queue; no other evidence status changed.
- Regenerated `app/assets/atlas-seed.js` from `atlas/phenomena.json`. No experiment code, stimulus or human data changed.

**Department of Public Reassurance:** Awaiting Public Reassurance.

### LIMEN Research dispatch · OBS-0008 — One canonical mark, four derived variants!
- Compared the existing mark with the owner-approved board and supporting logo detail. Refined the right-wall peak, receding diagonal blend and shaded depth while preserving doorway and floor opacity.
- Added one canonical role-tagged SVG and a deterministic builder for light monochrome, dark monochrome, utility and two-tone variants.
- Standardized the LIMEN wordmark through shared identity tokens. Integrated the upstream custodial pages without changing the janitor's notes or their paper-drift styling.
- The approved photoreal department and custodial scene assets were unavailable. No replacement artwork was generated; the corridor illustration remains provisional.

**Department of Public Reassurance:** Awaiting Public Reassurance.

**Research dispatch:** [OBS-0008](reports/observations/OBS-0008.md) and [brand digest](app/observations/OBS-0008.html).

### LIMEN Research dispatch · OBS-0009 — Four department doors, now in separate pages!
- Added separate offline-first Research, Experiments, Calibration, and Archives pages with shared responsive styles, keyboard skip links, and local navigation.
- Linked the scenes from Reception and updated their latest-dispatch routes. Kept the approved photograph, signage, External Reference / 00 route, and discreet B-00 footer path.
- Calibration copy records that the site represents no calibrated apparatus or calibration protocol. No experiment engine or scientific evidence status changed.
- `python3 tools/validate.py` passed with 0 problems; all 15 unit tests passed; all local JavaScript assets passed `node --check`.
- Chrome 157 headless rendered the four department scenes and OBS-0009 at 320×844 and 1280×900. Ten screenshots are stored under `app/observations/evidence/` and linked from the Evidence Docket. No interactive, real-device, audio, zoom, screen-reader, formal contrast, or measured-overflow tests were run.
- The initial OBS-0009 Pages deployment succeeded in [workflow 49088755971](https://github.com/Geeboh/LIMEN/actions/runs/49088755971). The evidence-path correction deployed in [workflow 49089529669](https://github.com/Geeboh/LIMEN/actions/runs/49089529669); the page and all ten screenshot URLs returned HTTP 200.

**Department of Public Reassurance:** Awaiting Public Reassurance.

**Research dispatch:** [OBS-0009](reports/observations/OBS-0009.md) and [browser digest](app/observations/OBS-0009.html).

### LIMEN Research rollout update (2026-12-14) — The approved custodial door is here!
- Replaced the provisional corridor illustration in `app/custodial/closet.html` with the owner-approved local photograph `app/assets/limen-custodial.png` (1672×941, SHA-256 `1ca0a5f15a599139e8b0fef0c60a42e91d45f51208ff75d599664a0b8cd7f23e`).
- The Reception footer still opens B-00. The corridor wordmark uses the shared identity font. One labeled, keyboard-accessible SVG link follows the visible door to the eight-entry shift-notes page.
- Headless Chromium rendered 320×844, 568×320, 768×1024, 812×375, 932×430, 1024×768 and 1280×900; 390×844 covered keyboard interaction. Final landscape captures show the door fully in frame. The full 13-size matrix and systematic overflow measurements remain unverified.
- The OBS-0008 digest also fits a 320px viewport. Shared report CSS wraps long code and link text; the qualification table stays in its own scroll region.
- Offline and reduced-motion checks passed. Keyboard navigation reached shift notes from Reception, and a hit test found the link inside the door polygon but not outside it. No external resources loaded.
- `python3 tools/validate.py` passed with 0 problems. `python3 -m unittest discover -s tests -v` passed all 15 tests.
- The shift-notes file remains byte-identical to its prior SHA-256. The eight entries and paper treatment were not edited.
- Renders: [320×844](app/observations/evidence/OBS-0008-custodial-320x844.jpg), [568×320](app/observations/evidence/OBS-0008-custodial-568x320.jpg), [768×1024](app/observations/evidence/OBS-0008-custodial-768x1024.jpg), [812×375](app/observations/evidence/OBS-0008-custodial-812x375.png), [932×430](app/observations/evidence/OBS-0008-custodial-932x430.webp), [1024×768](app/observations/evidence/OBS-0008-custodial-1024x768.png), [1280×900](app/observations/evidence/OBS-0008-custodial-1280x900.jpg).

**Department of Public Reassurance:** Awaiting Public Reassurance.

**Existing rollout evidence:** [OBS-0008 custodial scene qualification](reports/observations/OBS-0008.md#custodial-scene-rollout-evidence-2026-12-14).


### LIMEN Research rollout update (2026-12-14) — The welcome sign is visible at four widths!
- Updated `app/assets/reception.css` to keep the unchanged Reception photograph readable at 320 px and keep the LIMEN wordmark clear of the sign at wider sizes.
- Updated `app/assets/custodial.css` with scroll-driven paper movement bounded to -1 px and +1 px. Unsupported browsers retain a static layout; reduced-motion disables the effect.
- T17 headless Chromium checks passed at 320×844, 390×844, 768×1024 and 1280×900. The sign remained visible, the page had no horizontal overflow, and navigation and both Reception actions worked. Door pointer and keyboard checks passed.
- `python3 tools/validate.py` passed with 0 problems; all 15 unit tests passed; both local JavaScript assets passed `node --check`.
- Evidence: [OBS-0008 Research Docket](reports/observations/OBS-0008.md#responsive-presentation-follow-up-2026-12-14), [HTML digest](app/observations/OBS-0008.html#responsive-presentation-follow-up-2026-12-14). The six T17 screenshots are linked in both records.
- Physical-device, screen-reader, enlarged-text, audio and human-perception checks remain unverified.

**Department of Public Reassurance:** Awaiting Public Reassurance.

### OBS-0008 qualification register
- `python3 tools/build_brand_variants.py`: built four SVG variants. `python3 tools/validate.py`: passed with 0 problems. `python3 -m unittest discover -s tests -v`: passed 14 tests. Both local JavaScript assets passed `node --check`.
- Chrome 157 headless rendered Reception at 320×844, 360×800, 390×844, 430×932, 568×320, 768×1024, 932×430, 1024×768, 1280×900 and 1440×900. Selected screenshots are in `reports/observations/`.
- PHONOMA, Boundary Lab, OBS-0004, PR-0001, brand standards and custodial notes rendered at 320×844. No audio, touchscreen or orientation interaction was exercised.
- Follow-up: moved B-00 and shift-notes presentation into shared local `app/assets/custodial.css`, preserving the corridor art, eight journal entries, and paper-drift effect. A 320px screenshot exposed overlapping footer labels; the narrow layout now stacks the authorization notice above the location label.
- Headless Chromium rendered both custodial pages with 320×844 and 1280×900 screenshot requests. These are host-browser captures, not real-device or interactive mobile qualification; the separate layout probe reported a 500px CSS viewport for the 320px request.
- OMP browser startup failed because the Linux session has no X server / `$DISPLAY`. Playwright Fast planning stopped because this static repository has no `package.json`. Interactive browser checks remain unavailable.
- No real mobile browser, 200% zoom, formal contrast measurement, screen reader, or human perceptual outcomes were tested.
- Pages first published the release content at `4bbce14311c1deb86a5b67a30f82e712e66ef082` in [workflow 49084227170](https://github.com/Geeboh/LIMEN/actions/runs/49084227170). The publication-status update at `152827c9c142f10cb0756c2c02bf60191bb16978` deployed successfully in [workflow 49085188096](https://github.com/Geeboh/LIMEN/actions/runs/49085188096). Chrome 157 headless loaded Reception, PHONOMA, Boundary Lab, OBS-0008, PR-0001 and custodial notes at `https://geeboh.github.io/LIMEN/`.

## Earlier local qualification — OBS-0003
- The commissioning qualification report is dated 2026-12-13 and assesses revision `470cdec50df5cbc38bf0ac6ef00347c7adc8c951`. Its original deployment and browser evidence, source review, limitations, and no-human-data finding are preserved. The editorial placeholder that displaced it was removed; the app digest now summarizes the historical report.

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
