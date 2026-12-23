# Instructions for coding agents — LIMEN facility access

You are working in **LIMEN**, independently of Aurora, TADA, PHONOMA's old separate repository, WEAVE and other projects. Do not touch, migrate, or administer unrelated projects.

## Project scope

- Before materially new work, delegation, handoff consumption, session restoration, or repository operations, verify that the requested work belongs to LIMEN.
- If a request explicitly targets another project, do not execute, inspect, delegate, or import its task state. Preserve the LIMEN task, return `PROJECT_SCOPE_MISMATCH`, and direct the owner to that project's own session. References to other projects as examples or comparisons do not authorize operations against them.
- Give each delegated worker the project identity, workspace, task boundaries, and authorized destinations. Workers that report a workspace mismatch must stop.
- Durable handoffs and compaction summaries preserve project identity, source revision, objective, recovery locations, and authorized next actions. Do not treat unrelated historical requests as active work.
- This is an instructional project boundary, not an operating-system sandbox.

## Temporary-file safety

- Use exclusively created temporary paths, preferably `mktemp` or Python `tempfile`. Remove only temporary files demonstrably created by the current operation.

## Non-negotiables

- Read `README.md`, `PROJECT_STATE.md`, `ROADMAP.md`, `docs/SCIENTIFIC-GOVERNANCE.md`, `docs/EXPERIMENT-STANDARD.md` before coding.
- Keep the website **offline-first**, directly usable by opening `app/index.html`; each experimental HTML deliverable should be independently openable (no CDN or server required), except documented secure-context-only advanced modules.
- Scientific truth is not fictional institutional copy. Every perceptual outcome is an observation to test. Do not fabricate participants, measurements, research citations, browser verification, success rates or releases.
- Code changes require focused tests, detailed logging/instrumentation and a human-readable observation note for release-level changes.
- Do not invent browser APIs, add tracking or record microphone by default, or introduce flashing/immersive locomotion without review.
- The readable research record is `atlas/phenomena.json`, backed by `atlas/bibliography.json`. Each entry needs a verified citation before `evidence_status` promotion. The seed inventory is not evidence of exhaustive coverage.
- Avoid large blind source reads; reuse verified assets; use focused symbol-aware reads where available; minimize token cost and unnecessary model escalation while preserving accuracy. Do not silently override existing project OMP model defaults.
- Never leave background tasks unmonitored. Report PID, port, logs, health checks, failures and teardown. Preserve failures and unknowns.

## Build contract

1. Observe existing state. Do not assume repo is empty or push history can be rewritten.
2. Break changes into small, testable tasks and keep `PROJECT_STATE.md` current.
3. Run `python3 tools/validate.py` and `python3 -m unittest discover -s tests -v`.
4. Check JavaScript parse (`node --check`) where Node is installed; perform real browser tests and note if unavailable.
5. LIMEN Research publishes independently authored, ecstatic and ethically rigorous `OBS-####` dispatches. The Department of Public Reassurance publishes its own later `PR-####` notices. These are distinct publication streams, NOT one author changing voice. The Changelog records exact changes and an attributed PR interjection only when PR actually publishes (otherwise `Awaiting Public Reassurance`). Preserve evidence and remove genre labels from headings.
6. GitHub Pages must publish `app/` only, after repository-specific Pages configuration. Validate the built site at the deployed base path.
7. `app/activity.html` is the static Activity Board. The Pages workflow builds its ignored feed with `tools/build_activity.py`; feed-generation failure must not block Pages deployment.
8. The feed contains one deterministic entry for each commit reachable from the build `HEAD`. Merge changes use the first-parent diff. The feed has no timestamps and records repository history, not research outcomes or deployment status.
9. Classification uses changed paths and commit text. Paired `LIMEN-Classification` and `LIMEN-Classification-Reason` trailers may request an override. Scientific paths or uncertain scientific content retain all three voices even when a trailer changes the category.
10. Show Research before Public Reassurance, with Janitor last when selected. Link only existing OBS and PR records. The generator reads Git metadata, not file contents; never copy personal Shift Notes into the feed.
11. Preserve the canonical artwork and signage. Do not modify images or the user's approved text without asking unless directly requested.

## Publication at the end of each tranche

Plan the [publication cycle](docs/RELEASE-OBSERVATORY.md#publication-workflow) when a tranche starts. Before moving on, publish eligible work within the approved scope and permissions, verify it from Reception on the live site and return the release receipt. If publication is withheld or blocked, identify the affected work, its last verified revision and the next action. Treat local work as unreleased until current checks and an actual Pages deployment are verified.

## Public-facing reality boundary

- The public facility pages must remain completely in character. Do not add explicit statements that the institution, its departments, architecture, or reports are fictional to the homepage, navigation, experiments, observation notices, or reassurance pages.
- The only public out-of-character disclosure is the intentionally discreet but accessible footer link `EXTERNAL REFERENCE / 00` to `app/external-reference.html`. The linked page explains the real project, why it exists, and which elements are fictional. Keep it readable, straightforward, and reachable without JavaScript. Maintain this link in shared footers as pages are added.
- Do **not** conceal scientific limitations, provenance, safety advice, participant consent requirements, or actual experimental status. These belong near the relevant interactions and remain accurate.
- Institutional credibility comes first; the spatial discrepancy should be discovered, not announced. Treat impossibilities as routine and ordinary procedural details as unusually important. Missing instructions may reflect in-world assumed knowledge, but must never omit genuine safety-critical information.
- Keep the approved LIMEN wordmark's widely spaced typography and the impossible-threshold identity consistent. No invented genre labels such as “fiction” or “in character” in public dispatch headings.
- The repository's development documentation may discuss its fictional setting plainly. The theatrical boundary applies to the visitor-facing experience, not engineering transparency.

## Custodial Easter egg / independent unofficial voice

- Reception's understated `B-00 / SERVICE ACCESS` footer entry points to `app/custodial/closet.html`; the ajar door leads to `app/custodial/shift-notes.html`. Keep both pages' visible Return to Reception links, keyboard access, mobile layout, offline behavior and no telemetry.
- LIMEN has three distinct voices: Research, Public Reassurance, and the custodian's private notes. Only Research Dispatches and Public Reassurance notices are formal publications. The eight numbered notes are manual, unofficial personal writing, not scientific evidence or Changelog entries. Preserve their paper-drift styling and do not generate dated notes.
- Never put explicit out-of-character fiction disclaimers on these in-world pages. Preserve safety/provenance disclosures on actual apparatus pages.

## Corrected master symbol and custodial environment

- The approved canonical mark is `app/assets/limen-impossible-threshold.svg`, derived from the owner-approved reference. Preserve the right-hand wall's visible triangular peak, the softly graded receding diagonal, shaded inner portal, distant lit door, and tiered floor. Generate the four geometry-identical color variants with `python3 tools/build_brand_variants.py`; do not redraw department marks.
- The custodial access page uses the approved local photograph `app/assets/limen-custodial.png`. Preserve the accessible ajar-door link to the eight shift notes. Do not replace the photo or alter the notes without direct authorization.

## Departmental voice

LIMEN Research uses exuberant childlike scientific wonder and genuine ethical diligence. The separate Department of Public Reassurance responds in anxious professional prose. Read `docs/INSTITUTIONAL-STYLE.md`, `docs/RELEASE-OBSERVATORY.md`, and `docs/OFFICE-OF-PUBLIC-REASSURANCE.md`; all exact engineering results must remain auditable.
- Use inventive administrative language in navigation and prose; keep engineering content explicit, auditable and precise. See `docs/INSTITUTIONAL-STYLE.md`.
- Use the approved LIMEN mark in `app/assets/limen-impossible-threshold.svg`. Generate color variants from that canonical SVG with `python3 tools/build_brand_variants.py`; keep their geometry identical.
- Use the shared brand font, weight and tracking tokens in `app/assets/identity.css`. The font matches the Reception navigation. Do not add a font dependency or redraw the mark per department.
