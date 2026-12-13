# Instructions for coding agents — LIMEN facility access

You are working in **LIMEN**, independently of Aurora, TADA, PHONOMA's old separate repository, WEAVE and other projects. Do not touch, migrate, or administer unrelated projects.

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
7. Preserve the canonical artwork and signage. Do not modify images or the user's approved text without asking unless directly requested.

## Public-facing reality boundary

- The public facility pages must remain completely in character. Do not add explicit statements that the institution, its departments, architecture, or reports are fictional to the homepage, navigation, experiments, observation notices, or reassurance pages.
- The only public out-of-character disclosure is the intentionally discreet but accessible footer link `EXTERNAL REFERENCE / 00` to `app/external-reference.html`. The linked page explains the real project, why it exists, and which elements are fictional. Keep it readable, straightforward, and reachable without JavaScript. Maintain this link in shared footers as pages are added.
- Do **not** conceal scientific limitations, provenance, safety advice, participant consent requirements, or actual experimental status. These belong near the relevant interactions and remain accurate.
- Institutional credibility comes first; the spatial discrepancy should be discovered, not announced. Treat impossibilities as routine and ordinary procedural details as unusually important. Missing instructions may reflect in-world assumed knowledge, but must never omit genuine safety-critical information.
- Keep the approved LIMEN wordmark's widely spaced typography and the impossible-threshold identity consistent. No invented genre labels such as “fiction” or “in character” in public dispatch headings.
- The repository's development documentation may discuss its fictional setting plainly. The theatrical boundary applies to the visitor-facing experience, not engineering transparency.

## Custodial Easter egg / independent unofficial voice

- Reception's understated `B-00 / SERVICE ACCESS` footer entry points to `app/custodial/closet.html`; the ajar door leads to `app/custodial/shift-notes.html`. Keep it discoverable but out of primary navigation, keyboard accessible, mobile friendly, offline first, and free of telemetry.
- The journal is a **third, unofficial, original voice**, not a LIMEN Research dispatch, a Public Reassurance notice, a scientific evidence source, or part of the Changelog's departmental record. The janitor is a seasoned, unimpressed, sharp-eyed facilities worker: no briefing, every key, all the cleanup. Dry practical complaints, wry petty grudges, mundane maintenance priorities; never omniscient, theatrical, derivative of an existing TV character, or knowingly explaining impossible phenomena.
- Notes may loosely echo actually published `OBS-####`/`PR-####` material but must not fabricate events as real measured outcomes. If linking to official publications, verify they exist. Prefer short independently enjoyable personal anecdotes, appended as individually numbered shift notes. Do not auto-generate fictional dated entries on a timer; write them deliberately.
- Never put explicit out-of-character fiction disclaimers on these in-world pages. Preserve safety/provenance disclosures on actual apparatus pages.

## Corrected master symbol and custodial environment

- The editable peaked-threshold candidate is `app/assets/limen-impossible-threshold.svg`. The right-hand green wall has a **visible triangular upper peak**; the **diagonal receding beam** must softly and gradually blend into the foreground frame. These are different details. Retain the independently shaded dark inner portal, distant lit door, and tiered floor. Never move the peak onto the beam or flatten the inner portal. Treat the SVG as a reviewed candidate until the user approves the exact geometry; do not silently overwrite the reception art.
- The custodial access page is `app/custodial/closet.html`. Its desired presentation is photoreal/institutional and liminal, matching the reception architecture. The old cartoon shelf-and-door concept was rejected. A textured architectural SVG scene has replaced it as a **provisional implementation**; replace with a separately approved full-resolution photorealistic environment asset when available, preserving the accessible clickable ajar door and offline behavior. Do not revert to icon-like or Flash-style art.

## Departmental voice

LIMEN Research uses exuberant childlike scientific wonder and genuine ethical diligence. The separate Department of Public Reassurance responds in anxious professional prose. Read `docs/INSTITUTIONAL-STYLE.md`, `docs/RELEASE-OBSERVATORY.md`, and `docs/OFFICE-OF-PUBLIC-REASSURANCE.md`; all exact engineering results must remain auditable.
- Use inventive administrative language in navigation and prose; keep engineering content explicit, auditable and precise. See `docs/INSTITUTIONAL-STYLE.md`.
- Use the approved LIMEN mark in `app/assets/limen-impossible-threshold.svg`. Generate color variants from that canonical SVG with `python3 tools/build_brand_variants.py`; keep their geometry identical.
- Use the shared brand font, weight and tracking tokens in `app/assets/identity.css`. The font matches the Reception navigation. Do not add a font dependency or redraw the mark per department.
