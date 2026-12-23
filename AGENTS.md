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
5. Research and Public Reassurance are independent publication desks, not a required pair. An OBS does not compel a PR, a response, or a reaction; silence is valid. Use `docs/EDITORIAL-CONTINUITY.md` as the single source of truth for institutional roles and narrative boundaries. Preserve evidence and remove genre labels from publication headings.
6. GitHub Pages must publish `app/` only, after repository-specific Pages configuration. Validate the built site at the deployed base path.
7. The Activity Board has one authored source at `data/activity-board.json`. It renders to static `app/activity.html`; visitors can read notices without JavaScript. Keep drafts, provenance, and editorial annotations out of the public projection.
8. Formal notices must identify existing issued records and correct publishers. A doodle annotation is a distinct, validated child attached to its parent sheet; render it only inside that parent, remove it with that parent, and never present it as a standalone logo or novelty item. Keep internal editorial notes and provenance out of visitor copy. Do not generate commit reactions or invent formal notices.
9. Pages validates the rendered board and local links, then stages only `tools/pages-manifest.txt` files. Reject symlink escapes and broken links in source or staged output. Upload only the verified staging directory; never publish Git history or unlisted assets.
10. Preserve canonical artwork and signage. Do not modify images or user's approved text without asking unless directly requested.
11. The Activity Board is not a public build log. Never expose commit/build identifiers, workflow runs, test results, timestamps, or other public build metadata to visitors.

## Tranche-boundary decision

At a tranche boundary, assess authorized work and actual release readiness. Publication, PR response, and public reaction are never automatic or compulsory. If release is authorized, follow the applicable checks; do not expose internal build metadata to visitors. Keep unreleased work distinct from a verified public release.

## Public-facing reality boundary

- Visitors encounter LIMEN’s institutional world, but no narrator or staff voice may overrule a visitor’s experience or resolve a discrepancy for them. Research, Public Reassurance, and the custodian have independent, limited concerns; do not force agreement.
- `EXTERNAL REFERENCE / 00` is the sole deliberate break from the project’s institutional story. Keep all other visitor copy in-world without hiding real facts.
- Safety, consent, scientific limits, provenance, and actual test status must remain plain, direct, accurate, and adjacent to the relevant interaction. Never render them as euphemism or theatrical dialogue.
- State real results and uncertainty explicitly. Do not add fiction labels to publication headings.
- Development documentation may discuss the fictional setting plainly; this boundary governs visitor-facing experience.

## Custodial Easter egg / independent unofficial voice

- Reception's understated `B-00 / SERVICE ACCESS` footer entry points to `app/custodial/closet.html`; the ajar door leads to `app/custodial/shift-notes.html`. Keep both pages' visible Return to Reception links, keyboard access, mobile layout, offline behavior and no telemetry.
- LIMEN has three distinct voices: Research, Public Reassurance, and the custodian's private notes. Only Research Dispatches and Public Reassurance notices are formal publications. The eight numbered notes are manual, unofficial personal writing, not scientific evidence or Changelog entries. Preserve their paper-drift styling and do not generate dated notes.
- LIMEN has two formal publishers and one unofficial custodian character—not three publishers. The eight numbered shift notes are manually authored visitor copy. Their in-world “Not for distribution” label does not make them private evidence. Preserve existing entries; do not invent dates or research outcomes.
- Keep `EXTERNAL REFERENCE / 00` as the sole project break. Safety and scientific disclosures remain plain on relevant apparatus pages.
## Corrected master symbol and custodial environment

- The approved canonical mark is `app/assets/limen-impossible-threshold.svg`, derived from the owner-approved reference. Preserve the right-hand wall's visible triangular peak, the softly graded receding diagonal, shaded inner portal, distant lit door, and tiered floor. Generate the four geometry-identical color variants with `python3 tools/build_brand_variants.py`; do not redraw department marks.
- The custodial access page uses the approved local photograph `app/assets/limen-custodial.png`. Preserve the accessible ajar-door link to the eight shift notes. Do not replace the photo or alter the notes without direct authorization.

## Departmental voice

Follow `docs/EDITORIAL-CONTINUITY.md` as the single source for roles, evidence boundaries, authorized ordinary characterization, silence, and the PX-T03 hold. Research remains evidence-bound; Public Reassurance remains an independent factual publisher; the custodian remains unofficial. The Activity Board is not a reaction feed.
- Use administrative language for atmosphere only; keep engineering, safety, and evidence content explicit, auditable, and precise.
- Use the approved LIMEN mark in `app/assets/limen-impossible-threshold.svg`. Generate color variants from that canonical SVG with `python3 tools/build_brand_variants.py`; keep their geometry identical.
- Use the shared brand font, weight and tracking tokens in `app/assets/identity.css`. The font matches the Reception navigation. Do not add a font dependency or redraw the mark per department.
