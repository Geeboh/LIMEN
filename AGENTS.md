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
5. A release needs `reports/observations/OBS-xxxx.md` + `CHANGELOG.md`. Both speak in the same departmental voice with a clearly attributed interjection from the Department of Public Reassurance. Keep evidence, results and limitations exact; avoid theatrical genre labels in headings.
6. GitHub Pages must publish `app/` only, after repository-specific Pages configuration. Validate the built site at the deployed base path.
7. Preserve the canonical artwork and signage. Do not modify images or the user's approved text without asking unless directly requested.

## Departmental voice

Use inventive administrative language in navigation and prose; keep engineering content explicit, auditable and precise. See `docs/INSTITUTIONAL-STYLE.md`.
