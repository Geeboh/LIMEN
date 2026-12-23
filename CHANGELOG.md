# Ledger of Apparatus Alterations

This is the shared technical version history. Research Dispatches and Public Reassurance notices remain separate publications and link to their own records.


## [Unreleased]

### PER-07/08 · Reception and authored Activity Board (2026-12-24)
- Replaced Reception’s package/build/deployment commentary with visitor-facing offline/no-tracking wording; retained science, safety, and existing published links/statuses. Removed the repository-material sentence from the PR-0001 HTML digest only; the Markdown source and historical record remain unchanged.
- Updated the existing OBS-0013 and PR-0001 Board excerpts to distinguish Research’s P-0008 methods priority from Public Reassurance’s advance-notice concern. The authored source remains `data/activity-board.json`; `app/activity.html` was regenerated. The 52-file `tools/pages-manifest.txt` allowlist and its local links validated.
- Verification: validator passed 0 problems; Python suite ran 54 tests with 1 skipped and no failures; Node passed 34 tests; navigation, both diff checks, and Activity Board check passed. Board check validated 52 Pages files and local links.
- No OBS/PR, experiment, participant result, device/perceptual qualification, or production publication is claimed. Merge and the post-merge Pages workflow remain pending.

### Facility navigation and Visitor Guide (2026-12-23)

- Visitors reported different menus between departments and a missing Visitor Guide banner. All nine pages with facility navigation now use Reception’s mark, department line, seven links and link order. The mark returns to Reception and Observations opens the publishing desks.
- The Visitor Guide opens with its own local orientation hall image and selectable introduction. The approved motto appears in the footer.
- The validator checks static copies against Reception. The browser test compares the rendered headers and banner placement at seven viewport sizes when Chrome is available. This change concerns wayfinding only.

### T02 · Versioned primitive contracts (2026-12-23)
- Added optional versioned `primitive_contracts` to the existing experiment registry. AUD-001 covers P-0005; VIS-001 covers P-0035, P-0042, and P-0063. Physical stimulus and subjective outcomes remain separate in contracts and exports.
- Added a deterministic one-second H3–H8 harmonic comparison to PHONOMA. The F0-present reference adds only F0 and digitally RMS-matches both conditions. VIS-001 now offers static same-gray surround and Necker-cube orientation adaptations alongside existing P-0035 controls.
- Added source records SRC-021–SRC-023. P-0005 remains `abstract_checked`; P-0042 and P-0063 remain `review_queue`. P-0008 remains blocked on inaccessible methods. No evidence promotion, participant result, calibrated output, or source-asset reuse is claimed.
- Managed Playwright/Chromium checked standalone `file://` and allowlisted `/LIMEN/`. VIS-001 P-0035/P-0042/P-0063 neutral runs kept opaque labels and source details hidden; Guided revealed them. Keyboard/touch Start, STOP, and Reset worked at 320×640, 390×844, and 844×390 with no overflow, page/console errors, or off-origin requests. Final P-0005 file/preview smoke at 320×640 and 1280×900 kept A/B mappings hidden, blocked export after response one, and exported complete two-condition JSON after response two; no errors or off-origin requests. UI behavior only; no device/acoustic output or perception verified.
- **LIMEN Research:** OBS-0011, OBS-0012, and OBS-0013 are published on 2026-12-23. Their source baselines and limits remain explicit; no listener result is claimed.
- **Public Reassurance:** Awaiting Public Reassurance; no PR notice is issued. The dispatches establish no perceptual effect or calibrated physical output.
- **Janitor:** Three records. No PR. Keep STOP clear.
- Research publication date: 2026-12-23. Pages deployment is not claimed until its workflow succeeds.
### FC-003 · Functional Calibration (2026-12-22)
- Added an explicit, user-triggered left/right/center 440 Hz software route check to `app/calibration.html`, with low-device-volume guidance, STOP/Reset, visible AudioContext and destination diagnostics, and clear unsupported/error states.
- STOP invalidates a pending resume and silences the active oscillator. No microphone, recording, autosave, or network. Software pan/destination values do not demonstrate physical routing, measured output, SPL, calibrated output, or hearing safety; physical calibration remains unverified.
- **LIMEN Research:** Excited to offer visitors a clear route check before interpreting audio. No device measurement or participant result was collected.
- **Public Reassurance:** Browser audio settings do not verify physical channel routing, calibration, output level, or hearing safety.
- **Janitor:** Check the plug at both ends before blaming left.
- Validation: validator reported 0 problems; full unittest passed 48; runtime suite passed 16; kernel and extracted page script syntax checks and both diff checks passed. Headless Chromium 159 checked `file://` and allowlisted loopback at five viewports, keyboard and touch STOP, and zero external requests/errors. No physical measurement/calibration result is claimed; no stage, commit, or publication.
### AUD-001 / BDY-001 · Foundation verification (2026-12-22)
- Rechecked existing apparatus controls in managed headless Chromium on `file://` and an allowlisted loopback copy at 320×844, 390×844, 844×390, 768×1024, and 1280×900. Both pages had no horizontal overflow or external requests.
- PHONOMA: no autoplay; binaural/same-left/same-right/left-only/right-only routes; compare and reference; STOP/resume/reset; labels/help; local response, export download, and clear. Fixed the observed STOP defect: it silenced playback but left stale “Playing” status and Stop enabled. STOP now resets the visible progress/status and permits replay.
- BDY: manual and seeded neutral/guided trials; all four cue conditions; none/unclear/skip/confidence; aligned/offset guard; active STOP and stale-response rejection; reset, export download, and clear. Keyboard/touch controls worked.
- **LIMEN Research:** Glad the route and response controls can be checked before any claims are made. No participant result was collected.
- **Public Reassurance:** Browser checks validate UI flow only; they do not establish physical sound routing, audibility, or perceptual effects.
- **Janitor:** Keep the plugs labelled; the speaker does not read the screen.
- Verification: `python3 tools/validate.py` exited 0; full unittest passed 48; runtime tests passed 16; kernel and extracted PHONOMA/BDY/calibration scripts passed `node --check`; both diff checks passed. No stage, commit, or publication.
### VIS-001 · Visual Completion Lab (2026-12-21)
- Added `app/experiments/visual-lab.html`, linked from Reception and Experiments. Seeded shuffle presents aligned-inducer contour hypothesis, 180° rotated-inducer control, and real-contour control under a selected neutral or guided prompt. Explicit Start/STOP/Reset, none/unclear/skip/confidence responses, and versioned user-triggered JSON export; no auto-save, masking, or flicker.
- Added registry entry using only `SRC-019`, with `prototype_not_perceptually_validated`. Page states the owner-supplied source limits, CSS-pixel/timing limits, and that this is not a replication; no figures or data reused.
- **LIMEN Research:** Excited that a first-time visitor can compare the three conditions without a hidden start. No participant result was collected.
- **Public Reassurance:** Headless browser checks confirm route and controls, not visitor comprehension, perception, accessibility, or physical qualification.
- **Janitor:** Wipe fingerprints from the screen; smudges are not a control condition.
- Managed Chromium 159 checked standalone `file://` and allowlisted loopback at 320×844, 390×844, 844×390, 768×1024, and 1280×900; keyboard, simulated touch, STOP, and zero external requests/errors. No human, screen-reader, or physical-display result is claimed.
- Validation: `python3 tools/validate.py` exited 0; full unittest passed 48; runtime suite passed 13; kernel and inline-JS syntax checks and both diff checks exited 0. No staged changes or publication.


### Optional offline Visitor Induction (2026-12-21)
- Added `app/induction.html`, linked from Reception and Experiments. The optional static guide is hosted in-world by Public Reassurance, supplies Research facts and a short Janitor equipment note, and covers a no-audio first trial, safe audio setup, controls, reports, recovery, local data, export, and delete.
- Added touch-sized Reception guide navigation and accessible inline PHONOMA/BDY control help. Headless browser review covered file:// and loopback layouts/navigation; no hardware, screen-reader, human, or SPL qualification is claimed. Work remains unpublished and uncommitted.
### LIMEN Research dispatch · OBS-0012 — A record with its limits in view (2026-12-22)
- Added the unpublished PX-T05 Research docket and in-world digest. This dispatch record does not represent the full PX-T01–04 implementation. Wider changes include `atlas/bibliography.json`, `atlas/phenomena.json`, generated `app/assets/atlas-seed.js`, `app/experiments/phonoma-lab.html`, and `tests/experiment-runtime.test.js`. Existing kernel and Boundary candidates were reused for qualification, not edited by this dispatch update.
- **PASS:** `python3 tools/validate.py` status 0; `python3 -m unittest discover -s tests -v` 48; `node --test tests/experiment-runtime.test.js` 18; kernel `node --check`; two PHONOMA and one Boundary inline scripts parsed.
- **PASS:** Headless Chromium file:// and allowlisted loopback checked both apparatuses at 320×720, 390×844, 844×390, 768×1024, and 1280×800. No overflow or page errors; help, keyboard, touch, STOP, and Reset passed. Focused capture: 43 requests (PHONOMA 14/17; Boundary 6/6), zero off-origin.
- **PASS:** Private-temp activity smoke: 62 snapshot/visitor entries, 35 scientific, three-voice order, bounded fields, and existing record links. Synthetic PX-T02/PX-T03/AUD-001/PX-T04/BDY-001 entries each had all three voices; no feed commit generated.
- **PASS:** All 25 protected OBS-0010 hashes matched; `AGENTS.md` and `.gitignore` unchanged.
- **SKIP:** `git diff --check`, `git diff --cached --check`, and separate `rev-list` count not run.
- **Resolved initial failures:** two runtime-test fixture mistakes, initial public source-revision rejection, and browser harness API/predicate errors were corrected before final passes.
- M1 remains partial. Some primary methods, sample details, controls, conflicts, and rights remain unverified. No participant results; hardware/physical routing/SPL, human listening, and actual 200% zoom remain unverified. No staging, commit, deployment, or publication.
- **LIMEN Research:** EIGHTEEN runtime tests and five viewports! Interfaces pass; the atlas still has unanswered source questions.
- **Public Reassurance (checkpoint reaction, not a PR notice):** These checks establish interface behavior, not participant outcomes, physical audio qualification, or complete source review.
- **Janitor:** Forty-three requests. Still not a hearing test.
- **Reassurance status:** Awaiting Public Reassurance; no independent PR publication.
[Research draft]: reports/observations/OBS-0012.md · [In-world digest draft]: app/observations/OBS-0012.html



### LIMEN Research dispatch · OBS-0012 follow-up checkpoint (2026-12-22)
- **Research — PARTIAL:** Source routes and findings, unchanged identifiers/counts, blocked methods, and unresolved rights are recorded in the OBS-0012 docket. No evidence promotion; M1 remains partial.
- **Engineering/software — PASS:** validator status 0; Python suite 48; runtime suite 28; kernel check and three inline scripts passed. Headless Chromium passed 20 cases across both apparatuses, `file://` and `/LIMEN/`, and five viewports; no overflow, page errors, or off-origin requests. PHONOMA neutral/guided tags and help checked.
- **Safety measurements — MEASURED, LIMITED:** static 25×25 Boundary cue, max 350 ms, at least 1000 ms cooldown, one presentation per activation, no animation; luminance 0.280383/0.036334, ratio 3.8268:1, 625 changed pixels (0.27127% of 320×720). Compare with WCAG 2.3.1/2.3.3 only; no full-conformity claim.
- **Physical/human — PENDING:** actual browser page-hidden event, hardware/device, physical routing/SPL, 200% zoom, and human outcomes remain untested. Synthetic page-hidden runtime test passed.
- **Publication — PENDING:** candidate/unpublished; Awaiting Public Reassurance. No staging, commit, deployment, or publication. Git diff/status commands skipped under host policy.
- **LIMEN Research:** TWENTY CASES AND A STOP CONTROL! Interface checks are not perceptual evidence; M1 still needs source work.
- **Public Reassurance (checkpoint reaction, not a PR notice):** Static-cue and contrast measurements do not establish full WCAG conformity or hearing safety.
- **Janitor:** The dots went quiet. Keep the tape measure handy.
- Owner guide: `docs/PARALLAX-OWNER-QUALIFICATION.md`; detailed route record: `reports/observations/OBS-0012.md`.

### LIMEN Research dispatch · OBS-0011 — the ledger keeps its bounds (2026-12-21)
- Added unpublished Research report and in-world app digest. Apparatus version `0.2.0`; source revision remains `9c5f17118d70ca95d661df7ec61b765e8f78c4c9`.
- Added the local shared native script `app/experiments/apparatus-kernel.js`, used by both PHONOMA and BDY. It provides seeded deterministic shuffle, versioned manifest validation, finite/peak/RMS/sample/channel diagnostics, and lifecycle state tracking. Existing PHONOMA DSP remains inline and is not duplicated.
- **LIMEN Research:** We are pleased a visitor can find a cautious first path before pressing Play. No participant result was collected.
- **Public Reassurance:** Headless checks confirm layout and navigation, not visitor comprehension or physical qualification.
- **Janitor:** Check L/R labels before plugging in; a percentage slider still is not a sound meter.
- Updated `app/experiments/phonoma-lab.html` with shorter stimulus/comparison timing, reset, categorized responses, stop invalidation, and versioned local export. Updated `app/experiments/boundary-lab.html` with an eight-arm seeded schedule, aligned/offset guard, STOP and response handling, and manifest-based export. Updated `tests/experiment-runtime.test.js` for kernel edge cases and experiment lifecycle/response coverage. No atlas or generated feed changed.
- Post-kernel/post-doc checks passed: `python3 tools/validate.py` — 0 problems; `python3 -m unittest discover -s tests -v` — 46 passed; `node --test tests/experiment-runtime.test.js` — 11 passed; `git diff --check` and `git diff --cached --check` — exit 0.
- M2 remains incomplete. Browser/file://, hardware, and human qualification were not tested. PX-T01 remains blocked by unavailable source evidence. All work is unpublished and uncommitted; no participant results or scientific approval are claimed.
- Next action: browser/file:// review if available; resume only after foundation consolidation review.
**Department Public Reassurance:** Awaiting Public Reassurance.
[Research draft]: reports/observations/OBS-0011.md · [In-world digest draft]: app/observations/OBS-0011.html

### Reception and Activity Board correction (2026-12-20)
- Removed Evidence Docket and GitHub workflow details from in-character pages; External Reference / 00 remains the sole public technical reference.
- The Activity Board now displays bounded titles, department-specific reactions, and existing local OBS/PR links instead of commit metadata, file paths, or external workflow URLs.
- Department tiles use full-area links with centered department names; the Reception title overlay no longer obscures the approved photograph. The artwork itself is unchanged.
- PR #3 merged as `9e1844378b877645638a5c59305c92f15db8a290`; integrity run `50554402898` and Pages run `50554402904` succeeded. A live smoke returned HTTP 200 for 14 HTML routes and four assets; the deployed 58-entry Activity Board exposes titles, reactions, and local records only.
### LIMEN Research dispatch · OBS-0010 — The four doors now know when to glow!
- Recorded 128 browser route×viewport×transport cases, contrast values of 11.39:1, 12.70:1, and 13.40:1, and large-text contrast of 4.23:1 against the 3:1 threshold.
- The same-origin fade measured 180 ms; reduced-motion fallback was instant. Page-scale emulation does not verify 200% desktop browser zoom.
- No participants, perceptual measurements, or new imagery. Existing artwork is pre-existing upstream material. Deployment remains pending.
- The earlier 42-test run had one stale OBS-0008 Reception assertion failure; its validator run had two link failures. After the route, OBS-0010 link, and escaped-`href` fixes, the 19 December post-edit run passed validation, 44 tests, brand variants, JavaScript syntax, and `git diff --check`.
- A 32-link OBS-0010 digest smoke resolved all local links. A separate file/HTTP smoke loaded 32/32 screenshot targets at 320×844 and 1280×900 without broken links, resource failures, errors, external requests, or overflow.
- The earlier 320px digest render measured 392px document width because the plain-text Reception SHA-1 measured 374.25px in a 284px paragraph. Wrapping the hash in existing `<code>` styling fixed it. Post-fix Chromium passed file and local `/LIMEN/` at 320×844 and 1280×900: viewport-matched document width, all 35 local links resolved per load, no errors, external requests, or overflow. Actual 200% desktop zoom remains unverified.
- The 16-case Activity Board matrix used a feed built at HEAD `8881434af1582142baed6908f09738f596fa307e` with 55 entries. e46 is major; 888 is scientific. Both list Research, Public Reassurance, then Janitor. See the [Activity Board screenshots](app/observations/evidence/OBS-0010/activity-current/).
- Reception retains blob `32f9864db4070ed01cad648744d171482b2fc89a`. All four department WebPs are 2400×1350 and match their Reception tiles and page heroes.
- Final responsive qualification on current source passed 64 route×viewport cases across eight routes and eight requested viewports at local `/LIMEN/`. All screenshots matched viewport dimensions; all 23 unique local targets returned HTTP 200, with no overflow, image, request, page, console, or external errors. The first failure was a harness-only SVG `href` serialization issue; corrected without source changes before all 64 passed. Results and logs are in `reports/observations/evidence/OBS-0010/final-responsive-20261219/`; screenshots are in `app/observations/evidence/OBS-0010/final-responsive-20261219/`.
- The deployed main commit is `af999cf87af14f15a7f0a4eb89c5b2b05d6b5a39`, merged from PR [#2](https://github.com/Geeboh/LIMEN/pull/2) whose source head was `ab470ac64e81ecc5c585b415611f8f3b7fb89b45`. Validate run [50395264017](https://github.com/Geeboh/LIMEN/actions/runs/50395264017) and Pages run [50395264153](https://github.com/Geeboh/LIMEN/actions/runs/50395264153) succeeded; the live URL is [https://geeboh.github.io/LIMEN/](https://geeboh.github.io/LIMEN/).
- Hosted Chromium smoke passed 18 route loads across nine routes and two viewport sizes. All 410 local links resolved; five WebPs loaded and decoded; the Reception blob remained `32f9864db4070ed01cad648744d171482b2fc89a`. The deployed Activity feed has 55 entries; `af999` uses Research, Public Reassurance, then Janitor. The feed-generation workflow step completed and built all entries.
- The initial HTTPS push was rejected because the OAuth credential lacked `workflow` scope. Authorized device authentication then succeeded. Public Reassurance remains awaiting response. File-only view-transition opt-in messages were recorded as notes; hosted routes had no page or console errors. Physical-device, screen-reader, and actual 200% desktop-zoom checks remain unverified.

**Department of Public Reassurance:** Awaiting response.

**Research dispatch:** [OBS-0010](reports/observations/OBS-0010.md) and [browser digest](app/observations/OBS-0010.html).

### LIMEN Research rollout correction (2026-12-15) — Reception routes restored
- Added visible relative Return to Reception links to the custodial corridor and Shift Notes. The service-door route and eight notes remain intact.
- Removed explicit fiction disclosures from the Reception Research introduction and footer, and from the standalone Research page. Evidence limitations and External Reference / 00 remain.
- `python3 tools/validate.py` passed with 0 problems. The focused foundation tests passed all 16 tests, the full suite passed all 17 tests, and all local JavaScript assets passed `node --check`.
- Managed Chromium screenshots confirmed the approved Reception welcome sign and both return links at 320, 390, 768, and 1280 px. Local-file and HTTP-preview links reached `index.html#reception`; pointer and keyboard door access, eight notes, and reduced-motion paper styling passed. Pages workflow [49497380809](https://github.com/Geeboh/LIMEN/actions/runs/49497380809) deployed correction commit `a9173dd01b796730f82e20e9519ac696ca167e1f`; follow-up workflow [49498374053](https://github.com/Geeboh/LIMEN/actions/runs/49498374053) deployed the visible Shift Notes link. Live `/LIMEN/`, custodial links, and Research/External Reference routes returned HTTP 200.
- Four standalone department images and their responsive placement and crossfades remain unimplemented. See the dated handoff in [OBS-0009](reports/observations/OBS-0009.md).


### LIMEN Research dispatch · OBS-0005 — The reception sign is legible
- Restored the approved WELCOME signage and made atlas full-text status visible and filterable.
- Added full-text source reviews for P-0035 and P-0082; six other P0 records remain at abstract-check status.
- Regenerated the atlas browser data and added source-link/status validation.
- Added a standalone digest and research report. PHONOMA and Boundary Lab implementation files were not changed in OBS-0005.

**Department of Public Reassurance:** Awaiting Public Reassurance.

### LIMEN Research dispatch · OBS-0006 — THE HEADING IS DISSOLVING. THE SIGN IS STILL HERE.
- Moved Reception presentation and filter behavior into local `app/assets/reception.css` and `app/assets/reception.js`; `atlas-seed.js` remains separate generated data.
- Matched the opening wordmark font to the top-menu LIMEN brand. Added a static right-side fade with a solid fallback and disabled the mask on narrow screens.
- Preserved the in-flight Boundary Lab and report-responsive CSS. Corrected the narrow-screen and landscape Reception composition after screenshot review.
- The initial validator run found the linked but missing OBS-0006 digest. The initial unit-test run found a stray indented assertion. Both failures were corrected and remain recorded in OBS-0006.

**Department of Public Reassurance:** Awaiting Public Reassurance.

**Research dispatch:** [OBS-0006](reports/observations/OBS-0006.md) and [Reception digest](app/observations/OBS-0006.html).

### LIMEN Research dispatch · OBS-0007 — Complex pitches, precise questions!
- Reviewed the full text of primary source SRC-002. Promoted SRC-002 and P-0004 to `full_text_checked` with the source's small-sample and stimulus-specific limits.
- Audited all eight P0 entries against six linked primary records. Five remain abstract-checked and in the full-text review queue; no other evidence status changed.
- Later P0 follow-up reviewed the published full text for SRC-003 and updated P-0028 to `full_text_checked`. Four other P0 entries that cite SRC-001 remain abstract-checked because no full text was found in the sources checked.
- Regenerated `app/assets/atlas-seed.js` from `atlas/phenomena.json`. No experiment code, stimulus, or human data changed.

**Department of Public Reassurance:** Awaiting Public Reassurance.

**Research dispatch:** [OBS-0007](reports/observations/OBS-0007.md) and [P0 review digest](app/observations/OBS-0007.html).

### LIMEN Research dispatch · OBS-0008 — One canonical mark, four derived variants!
- Compared the existing mark with the owner-approved board and supporting logo detail. Refined the right-wall peak, receding diagonal blend, and shaded depth while preserving doorway and floor opacity.
- Added one canonical role-tagged SVG and a deterministic builder for light monochrome, dark monochrome, utility, and two-tone variants.
- Standardized the LIMEN wordmark through shared identity tokens. Integrated the upstream custodial pages without changing the janitor's notes or their paper-drift styling.
- The approved photoreal department and custodial art was unavailable at OBS-0008 publication. No replacement artwork was generated. Later custodial rollout details follow below.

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

### LIMEN Research integration qualification · OBS-0008
- Reconciled the preserved canonical-worktree patch with the seven rollout commits in the authorized temporary branch. Local commits record the reviewed P0 source update and reconciliation evidence. `/code/LIMEN` remains unchanged; the branch is unpublished, with no push or deployment.
- The initial combined test run caught an incorrect OBS-0003 conflict resolution. Restored its 13 December commissioning digest and shared stylesheet. The final repository validator reported 0 problems, all 15 unit tests passed, brand variants matched, JavaScript syntax checks passed, and `git diff --check` passed.
- Managed headless Chromium checked Reception at 13 viewports from 320×844 through 1440×900 with no horizontal overflow. Navigation and both hero actions worked; B-00, pointer and keyboard door access, all eight Shift Notes, and reduced motion passed. Publication pages and Public Reassurance had no overflow at 320×844.
- Four integrated-state screenshots and the full qualification record are linked in [OBS-0008](reports/observations/OBS-0008.md#integration-reconciliation-qualification-2026-12-14).
- Physical devices, screen readers, 200% text, formal contrast, experiment audio, and human-perception outcomes remain unverified.

### LIMEN Research rollout correction · OBS-0008
- Restored the owner-approved triangular right-wall peak and soft diagonal blend in the canonical SVG. Added paint-role metadata for the existing offline variant generator.
- Preserved the approved doorway shading, opacity, floor geometry and palette. Regenerated all four variants from the canonical source.
- This correction records design implementation only. No perceptual outcome or human data was added.
- `python3 tools/build_brand_variants.py --check` passed; the focused brand variant test passed. A 53-node comparison confirmed that only paint-role metadata differs from the recovered approved SVG. Chrome 157 rendered the canonical mark at 512×512.
- Final qualification passed: `python3 tools/validate.py` reported 0 problems, all 15 unit tests passed, and brand, atlas, JavaScript syntax and whitespace checks passed.
- Stored the render under `app/observations/evidence/OBS-0008-mark-reconciled-512x512.png`, inside the published `app/` tree.
- Published release commit `7dac97bbe1544710377ff7024e25056fa5841699` to `main`. Pages workflow [49460906862](https://github.com/Geeboh/LIMEN/actions/runs/49460906862) succeeded. The live Reception, OBS-0008, brand standards and canonical SVG returned HTTP 200.
- No Public Reassurance notice was created. The two departments remain separate; physical-device, screen-reader, enlarged-text, formal contrast, headphone and human-perceptual qualifications remain outstanding.

**Department of Public Reassurance:** Awaiting Public Reassurance.

### Initial OBS-0008 qualification register
- `python3 tools/build_brand_variants.py`: built four SVG variants. `python3 tools/validate.py`: passed with 0 problems. `python3 -m unittest discover -s tests -v`: passed 14 tests. Both local JavaScript assets passed `node --check`.
- Chrome 157 headless rendered Reception at 320×844, 360×800, 390×844, 430×932, 568×320, 768×1024, 932×430, 1024×768, 1280×900 and 1440×900. Selected screenshots are in `reports/observations/`.
- PHONOMA, Boundary Lab, OBS-0004, PR-0001, brand standards and custodial notes rendered at 320×844. No audio, touchscreen or orientation interaction was exercised.
- At the initial follow-up, moved B-00 and Shift Notes presentation into shared local `app/assets/custodial.css`, preserving the then-provisional corridor art, eight journal entries, and paper-drift effect. A 320px screenshot exposed overlapping footer labels; the narrow layout now stacks the authorization notice above the location label. The later approved photo replacement is recorded above.
- Headless Chromium rendered both custodial pages with 320×844 and 1280×900 screenshot requests. These are host-browser captures, not real-device or interactive mobile qualification; the separate layout probe reported a 500px CSS viewport for the 320px request.
- The initial OMP headed-browser launch failed because the Linux session had no X server / `$DISPLAY`. Playwright Fast planning stopped because this static repository had no `package.json`. Interactive checks were unavailable at that stage; the later managed headless Chromium qualification is recorded above.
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
- Adopted separate LIMEN Research and Public Reassurance publications. Their records retain distinct authorship and exact technical evidence.
- Removed explanatory genre labels from report headings while retaining test results, limitations, and source references.
- Restored the OBS-0003 digest to match its historical 13 December commissioning report. No new perceptual results were added.
- Recorded the later Pages recovery: [deployment run 48974958003](https://github.com/Geeboh/LIMEN/actions/runs/48974958003) succeeded, and the repository owner confirmed that the public entrance was accessible.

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
- The first [Pages workflow failed](https://github.com/Geeboh/LIMEN/actions/runs/48974665182) because Pages was not yet enabled; subsequent recovery is documented above.
- Browser audio and visual perception were not qualified in the original testing environment.
- No human perceptual results were measured. The atlas inventory is not an exhaustive validated corpus.

**The Department of Public Reassurance interjects:** The source facility was successfully installed. Its public entrance was briefly located in a settings menu. Research has requested that we classify this as a functional spatial anomaly. We have classified it as a deployment failure.

**Paired records:** [OBS-0001](reports/observations/OBS-0001.md) · [OBS-0002](reports/observations/OBS-0002.md).
