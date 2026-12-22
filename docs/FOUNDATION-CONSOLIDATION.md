# LIMEN Foundation Consolidation Register

**Audience:** internal only  
**Checkpoint:** 2026-12-21  
**Canonical HEAD:** `9c5f17118d70ca95d661df7ec61b765e8f78c4c9`  
**Index:** clean at capture. This register is a point-in-time reconciliation, not a release or completion claim.

## Authority, evidence, and limits

Use this register as the current status summary for foundation review. Existing project sources remain in place; this register does not silently promote a planned roadmap milestone or historical report. Status terms mean: **complete**, **partial**, **missing**, **defective**, or **unverified**. A blocked dependency is stated separately.

Evidence inspected: `README.md`, `ROADMAP.md`, `PROJECT_STATE.md`, `CHANGELOG.md`, the charter, research, architecture, experiment, instrumentation, privacy and institutional-style standards, work prompts, experiment registry/gallery, current app pages, OBS-0010/OBS-0011 reports and public digests, shared kernel, and focused runtime tests. Protected OBS-0010 evidence content was not inspected; its 25 files remain in their prior untracked state and their SHA-256 values match the recorded baseline. No protected evidence path is linked here.
**Scope deviation (2026-12-21):** The final worker turn queried private recovery-manifest metadata despite the no-recovery instruction. No protected evidence contents were read and no protected files were written. Access stopped immediately; no further recovery access is authorized.

The visitor-guidance defect (“visitors lack guidance”) is an **owner-provided report in the current task**, retained as evidence of a product concern. It has not been independently reproduced in a browser. Historical OBS-0010 records UI/browser checks at an earlier revision; they do not qualify current kernel/app behavior, device output, or perception. OBS-0011 records the current implementation checkpoint, not scientific approval.

Repository sources disagree in maturity language: README describes immediate local access and demonstrations; ROADMAP still lists M1/M2 as planned; registry/gallery call AUD/BDY prototypes and VIS planned/COM absent; current code has a shared kernel but no current-browser qualification. This register reconciles those facts as **partial**, not complete.

## Checkpoint state

- Shared local module `app/experiments/apparatus-kernel.js` is included by PHONOMA and BDY. PHONOMA synthesis DSP remains inline and is not duplicated.
- Kernel provides deterministic seeded shuffle, versioned manifest validation, finite/peak/RMS/sample/channel signal diagnostics, and lifecycle state tracking. BDY uses the lifecycle and seeded order; both apparatuses use the manifest helper.
- Post-induction gates passed: `node --test tests/experiment-runtime.test.js` **11 passed**; `python3 tools/validate.py` **0 problems**; `python3 -m unittest discover -s tests -v` **47 passed**; kernel `node --check` and both diff checks **exit 0**.
- Browser smoke used an allowlisted scratch (19 files, 0 protected OBS-0010 copies) in managed headless Chromium 159. Standalone `file://` and loopback checks at 320×844, 390×844, 844×390 touch landscape, 768×1024, and 1280×900 showed no horizontal overflow; Reception/Experiments touch links, visible keyboard skip focus, help, PHONOMA no-autoplay/reset, and BDY Visual-only STOP were exercised. The loopback run had 106 requests, all to `127.0.0.1`, with 0 external, failed, console, or page errors. This is one headless browser smoke, not a supported-browser matrix or qualification.
- PX-T01 source methods remain blocked by commission access. No missing methods, samples, controls, limits, rights, or outcomes are inferred.
- All work remains unpublished and uncommitted. Index is clean; no stage or commit. One temporary Python server was bound to loopback and served only the 19-file reviewed scratch, with 0 protected files copied; it was stopped, tabs closed, and scratch removed. The owner’s unstaged `.gitignore` and `AGENTS.md` changes were untouched. PROJECT_STATE history/local content is preserved.

### Current worktree paths

Tracked paths currently modified:

- `.gitignore` — owner’s unstaged edit; untouched here.
- `AGENTS.md` — owner’s unstaged edit; untouched here.
- `CHANGELOG.md`
- `PROJECT_STATE.md`
- `app/experiments/boundary-lab.html`
- `app/experiments/phonoma-lab.html`
- `app/experiments.html`
- `app/index.html`
- `tests/test_foundations.py`
- `tools/validate.py`

Untracked, non-protected paths:

- `docs/FOUNDATION-CONSOLIDATION.md` (this register)
- `app/experiments/apparatus-kernel.js`
- `app/observations/OBS-0011.html`
- `reports/observations/OBS-0011.md`
- `tests/experiment-runtime.test.js`
- `app/induction.html`

Protected OBS-0010 material remains untracked: 18 files under `app/observations/evidence/OBS-0010/deployed-20261219/` and 7 files under `reports/observations/evidence/OBS-0010/` (including existing subdirectories). Path set and hashes match the pre-edit baseline; individual names and hashes are intentionally not reproduced here.

## Seven shortlist workstreams
FC identifiers below are internal register IDs for workstreams with no existing product ID. They do not create an apparatus or promote a roadmap milestone.
### 1. FC-001 — Institutional rollout
**Status: partial.** Identity, Reception, departmental routes, and independent publishers exist; current-browser/accessibility qualification is incomplete.
**Dependencies:** owner-approved identity and accessible signage; offline app structure; separate evidence and fiction tracks.
**Finite acceptance criteria:**
1. Local Reception and each department page preserve exact identity and keep research facts, safety, and STOP outside fictional copy.
2. Every facility and experiment link resolves locally from `file://`; no required service, network request, account, autoplay, or hidden data capture.
3. Declare the supported browser/OS matrix, record exact versions, and review keyboard/focus, accessibility labels, responsive sizes, reduced motion, and 200% zoom on every declared target.
**Evidence paths:** `README.md`, `ROADMAP.md`, `app/index.html`, `app/experiments.html`, `app/calibration.html`, `docs/CHARTER.md`, `docs/INSTITUTIONAL-STYLE.md`, `docs/ARCHITECTURE.md`, historical `reports/observations/OBS-0010.md`.
**Next action:** after foundation review, run the declared matrix against current source; do not reuse OBS-0010’s earlier viewport/route checks as current qualification.
### 2. FC-002 — Visitor Induction Programme
- **Status: partial; the guide and browser path work, but owner-reported visitor-comprehension defect remains unverified.** The owner reports that visitors lack guidance; preserve this user-provided evidence separately from browser layout/navigation checks. No first-time visitor study was conducted.
**Dependencies:** FC-001 navigation, plain-language safety and evidence limits, working AUD/BDY controls, and no default output or data capture.
**Finite acceptance criteria:**
1. A first-time visitor can find what LIMEN investigates, what is not claimed, which apparatus to choose, and how to return.
2. A first-visit walkthrough can locate headphones/comfortable-level guidance, units and tuning help, all controls, start, STOP, reset, bypass/conditions, response/skip, and local export/privacy.
3. Perform the walkthrough through local `file://` in each declared browser; verify no required network or account, no autoplay/recording, and no hidden STOP behind the in-world facade.
4. Record any failed or confusing task as a guidance defect; do not claim visitor comprehension from source review alone.
- **Evidence paths:** owner report in this request; `app/induction.html`, `app/index.html`, `app/experiments.html`, both apparatus pages, `app/calibration.html`, `README.md`, `docs/EXPERIMENT-GALLERY.md`, `docs/PRIVACY.md`, `tests/test_foundations.py`, `tools/validate.py`.
- **Next action:** run a first-time-reader walkthrough if authorized; complete the declared multi-browser/accessibility matrix. Do not treat headless layout/navigation checks as comprehension or perceptual evidence.
### 3. M1/M2 — Research and reproducibility
**Status: partial.** M1 source qualification remains incomplete; M2 has a local shared-kernel implementation slice but is not accepted as complete.
**Dependencies:** M1 depends on authorized primary-source access. M2 depends on stable stimulus/trial schemas, source-backed methods where scientific claims are made, explicit controls, and the FC-001 file/browser baseline.
**Finite acceptance criteria:**
- **M1:** check all P0 records against primary sources, recording operational definitions, methods, apparatus, samples, controls, limits, conflicts, rights/access, and uncertainty; meet the ROADMAP threshold of 20+ carefully reviewed candidates without promoting unsupported statuses.
- **M1 access/provenance snapshot (owner-supplied static-source review; no new library/API use):** `https://pubmed.ncbi.nlm.nih.gov/9637035/` returned SRC-001 abstract; `https://doi.org/10.1121/1.423059` returned Crossref metadata/abstract only. `https://pubmed.ncbi.nlm.nih.gov/14761661/` returned SRC-006 abstract; `https://doi.org/10.1016/j.cub.2004.01.029` returned Crossref metadata without abstract/full text. No full primary methods, sample details, or exact apparatus for these sources were obtained. Earlier full-text statuses/notes for SRC-002/003/019/020 are historical; no fresh review is claimed.
- **P0 records:** P-0001, P-0002, P-0003, and P-0033 remain abstract-only. P-0082 cites full-text SRC-020 plus abstract SRC-006; the abstract does not supply the missing methods details. `atlas/bibliography.json` has no `access_level` or `rights` fields for these sources; no atlas edit or source-status promotion is made here.
- **M2:** validate versioned stimulus/trial manifests and imports; reproduce seeded configurations; keep physical settings separate from reports; verify controls, export/import, version lock, diagnostics, errors, STOP/cancellation, and lifecycle. The current helper validates manifests for export; full import/schema/version-lock acceptance is not evidenced.
- Run the declared browser/file:// matrix after unit and runtime gates. Keep planned milestones planned until the associated evidence exists.
**Evidence paths:** `ROADMAP.md`, `docs/RESEARCH-ATLAS.md`, `docs/ARCHITECTURE.md`, `docs/EXPERIMENT-STANDARD.md`, `atlas/phenomena.json`, `atlas/bibliography.json`, `atlas/experiment.schema.json`, `app/experiments/apparatus-kernel.js`, both apparatus pages, `tests/experiment-runtime.test.js`, `reports/observations/OBS-0011.md`.
**Next action:** Continue dependency-ordered foundation work from this register; PX-T01 remains blocked by commission access. Obtain authorized methods before source promotion. Keep M1/M2 partial; only frozen PARALLAX implementation waits for owner review.
### 4. VIS-001 — Visual completion/contour laboratory
**Status: partial.** A local original educational adaptation now compares the aligned-inducer contour hypothesis, 180° rotated-inducer control, and explicit real-contour control. Registry uses only `SRC-019` and status `prototype_not_perceptually_validated`. No perceptual validation, fixed physical scale, timing qualification, screen-reader, human, or hardware evidence exists.
**Source basis and limits:** Bounded review opened the PLOS full text for `SRC-019` and inspected relevant Experiment 1 method details and the CC BY 4.0 license. Historical `full_text_checked` status was not newly promoted; no complete broader source review is claimed. Banica & Schwarzkopf (2016), PLOS ONE 11(8), e0161177: four 2.2° inducers in a 4.3° square; 17 analyzed in Experiment 1 and 2 excluded after failing real-contour visibility check; real-contour and 180° rotated-inducer controls; masked conditions repeated mask/stimulus/blank frames. The source target was triangular completion; LIMEN's square-like CSS stimulus differs and is not a replication. No figures/data reused; no masking/flicker; CSS pixels have no fixed visual angle and stimulus remains static.
**Dependencies:** Existing source ID `SRC-019`; static local rendering and explicit non-perceptual claims. Any human or physical qualification needs separate approval and evidence.
**Finite acceptance criteria:** Deliver standalone offline page with seeded shuffled order of the three conditions under the selected neutral or guided prompt, explicit Prepare/Start/STOP/Reset, responses including none/unclear/skip/confidence, and versioned local export with no automatic save. Test repeatable order, STOP/stale-response rejection, export schema, local routes, responsive layouts, keyboard/touch operation, and absence of external requests. Runtime tests passed; managed Chromium 159 checked file:// and allowlisted loopback at five viewport sizes, keyboard, simulated touch, STOP, and zero external requests/errors. Actual perception, human comprehension, screen-reader and physical viewing qualification remain unverified.
**Evidence paths:** `app/experiments/visual-lab.html`, `app/experiments/apparatus-kernel.js`, `app/experiments.html`, `app/index.html`, `atlas/experiment-registry.json`, `docs/EXPERIMENT-GALLERY.md`, `tests/experiment-runtime.test.js`, `tests/test_foundations.py`, `tools/validate.py`, `P-0035` / `SRC-019` in `atlas/`.
**Next action:** Keep VIS-001 partial and `prototype_not_perceptually_validated`. Retain the supplied source limits; pursue human/physical qualification only through a separately approved study, never by presenting this adaptation as a replication.
### 5. FC-003 — Functional Calibration
**Status: partial.** `app/calibration.html` now has a user-triggered software left/right/center tone check, STOP/Reset, visible AudioContext/destination diagnostics, and unsupported/error states. This checks requested software panning only; physical calibration and actual routing remain unverified.
**Dependencies:** declared target device and browser, measured channel route, calibrated meter/coupler, measurement method, units/uncertainty, and safety policy. Software diagnostics cannot satisfy these physical dependencies.
**Finite acceptance criteria:**
1. Offer explicit low-volume, short 440 Hz left/right tones and optional centered reference; no playback before user action, mic, recording, autosave, network, or SPL claim.
2. Show context/sample-rate/destination-channel/requested-pan diagnostics, immediate STOP and Reset, and visible unsupported Web Audio/stereo-panner or resume-error states. Test route values, deferred-resume cancellation, reset, and failures deterministically.
3. Keep physical calibration unverified until a device target and actual meter/coupler method measure both channels and their routing; record procedure, output, uncertainty, and versions before any calibrated-output claim.
**Evidence paths:** `app/calibration.html`, `app/experiments/phonoma-lab.html`, `app/experiments/boundary-lab.html`, `docs/INSTRUMENTATION.md`, `docs/SCIENTIFIC-GOVERNANCE.md`, `docs/EXPERIMENT-STANDARD.md`.
**Next action:** keep physical calibration unverified; obtain a declared device target, calibrated meter/coupler, and measurement method before any physical calibration claim.
### 6. AUD-001 / BDY-001 — Auditory and boundary apparatuses
**Status: partial for both IDs.** PHONOMA retains inline DSP, tuning, route comparisons, reset, response/save/export/clear; BDY offers manual and seeded four-condition trials, neutral/guided arms, report/confidence/skip, export/reset, and lifecycle/STOP. Managed headless Chromium (exact build not captured) smoke covered `file://` and allowlisted loopback at 320×844, 390×844, 844×390, 768×1024, and 1280×900, with keyboard/touch and no overflow or external requests. PHONOMA STOP now clears stale “Playing” status and restores controls; focused regression covers STOP/resume. Browser checks validate software UI flow only, not audible results, physical routing, or perception; no physical device was tested.
**Dependencies:** M1 source methods, M2 reproducibility, FC-001/FC-002 guidance, FC-003 calibration limits, and current-browser/device qualification.
**Finite acceptance criteria:**
- **AUD-001:** run numerical FFT/channel-isolation, deterministic-seed, finite/peak/RMS/sample/channel, and clipping checks for Huggins, paired edges, and complex Huggins. In each declared browser, exercise binaural, same-left, same-right, left-only, right-only, compare, stop/resume, hidden-page cancellation, reset, response and export. Verify slider labels/units/help, external EQ/mono/spatial-processing guidance, and no stale answer. Keep DSP changes separately qualified.
- **BDY-001:** test all four cue conditions and neutral/guided prompt arms; ensure aligned cues match and offset cues differ; test seeded order, none/unclear/confidence/skip, versioned manifest, STOP during pending resume and active stimulus, no stale answer, reset, and export. Implement and preregister actual forward/back trajectories plus the boundary statistic/hysteresis criterion required by `prompts/04-BOUNDARY-DIVISION.md`; the current prior-direction field is self-report, not a sweep.
- For both, record negative outcomes and exact browser/device versions. Do not infer a percept from UI parameters.
**Evidence paths:** `app/experiments/phonoma-lab.html`, `app/experiments/boundary-lab.html`, `app/experiments/apparatus-kernel.js`, `tests/experiment-runtime.test.js`, `prompts/05-PHONOMA-QUALIFICATION.md`, `prompts/04-BOUNDARY-DIVISION.md`, `docs/EXPERIMENT-GALLERY.md`, `docs/INSTRUMENTATION.md`, `docs/PRIVACY.md`, `app/calibration.html`.
**Next action:** keep both prototypes partial and add no feature scope absent a demonstrated defect. Physical output/routing and human perception remain unverified; qualify only after a declared device target and appropriate method exist.
### 7. COM-001 — Experience Composition / Absent Experience
**Status: missing.** Registry says `not_implemented`, with no entry; the gallery has no included file. Prompt 08 is a design brief, not a result.
**Dependencies:** M1-qualified mechanisms, M2 reproducible components, validated AUD/VIS/BDY primitives, consent/masking/safety review, and an inspectable composition model.
**Finite acceptance criteria:** define input components and proposed report separately; implement A, B, A+B and sham/relationship-scramble controls; support blind and prompted conditions, trial variation and component inspection; record physical input, subjective report, confidence/none/unclear, seed and versioned local export; check no hidden answer leakage and no network. Do not claim “absent from total stimulus” without information accounting and evidence.
**Evidence paths:** `atlas/experiment-registry.json`, `docs/EXPERIMENT-GALLERY.md`, `prompts/08-FORENSIC-ABSENCE.md`, `prompts/07-INTERACTION-PRIMITIVES.md`, `docs/EXPERIMENT-STANDARD.md`.
**Next action:** design and protocol review only; do not implement before dependencies are accepted.
## PARALLAX checkpoint and freeze — separate handoff, not a shortlist workstream
PARALLAX is paused until foundation consolidation is reviewed. Preserve IDs; no further code expansion is authorized here.
- **PX-T01 — unverified/blocked:** commissioned source methods are unavailable. Keep source review blocked; do not infer methods, samples, controls, limits, rights, or results. Evidence: `reports/observations/OBS-0011.md`, `prompts/01-ATLAS-EXPANSION.md`, `docs/RESEARCH-ATLAS.md`.
- **PX-T02 — partial:** local shared kernel is integrated; PHONOMA DSP remains inline. M2 import/schema/version-lock and browser acceptance are not complete.
- **PX-T03 — partial:** user-requested AUD/BDY controls/help/response improvements exist; current-browser matrix is unverified.
- **PX-T04 — partial:** stale-resume/STOP and no-stale-answer handling have focused Node coverage; real-browser cancellation and teardown remain unverified.
- **PX-T05 — partial/locally drafted:** The owner supplied an explicit T05 contract. `reports/observations/OBS-0011.md`, `app/observations/OBS-0011.html`, and `CHANGELOG.md` record the local checkpoint; these remain unpublished. Public-link and browser verification are unverified. Keep the draft local; verify links/browser behavior only when publication is authorized.
## Cross-workstream foundation gate
Declare supported browser/OS/version targets before qualification. On each target, verify local `file://` loading, no external requests/default output/data, keyboard/focus/accessibility, responsive layouts/200% zoom, all controls/help/tuning/safety, lifecycle/STOP, local export, and failures. Keep software tests separate from physical calibration and participant reports. Proceed with dependency-ordered foundation work; only PARALLAX remains paused, and PARALLAX resumes only after owner review accepts this register.
