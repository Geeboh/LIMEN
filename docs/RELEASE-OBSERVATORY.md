# Release Observatory — Scientific Observations as Release Notes

**Directive OBS-001.** Every user-facing release is a scientific-style **Observation Report** with deliberately overconfident fictional scientists and a **real factual section written by the Office of Public Reassurance**, whose increasingly desperate attempts at professional composure are part of LIMEN's signature voice.

Read [`OFFICE-OF-PUBLIC-REASSURANCE.md`](OFFICE-OF-PUBLIC-REASSURANCE.md) before writing any release. **The anxiety is fictional. The engineering evidence is not.**

## Two audiences, two layers, one source of truth

- **Institutional story:** The scientists' *Departmental Communiqué* (labelled **FICTION**). Funny, theatrical, not evidence.
- **Factual press release:** The PR officer's *Public Reassurance Statement* (labelled **FACTUAL ACCOUNT / IN CHARACTER**). Precise, strained, and candid about what's broken, missing or unverified. The humour is a commentary on actual facts, never a substitute for them.
- **Evidence Docket:** An unsentimental checklist and exact test records. Developers, scientists, auditors and automated tools should be able to find the result without parsing jokes.
- **Canonical change record:** `CHANGELOG.md` uses ordinary SemVer sections for reliable diffing. Its personality may appear in a sign-off, never instead of an exact code change.

## Release records

- `reports/observations/OBS-0001.md` is the bootstrap report; `OBS-0002.md` is the first commissioning incident. Future reports use sequential immutable IDs.
- `reports/observations/TEMPLATE.md` is the standard copy template.
- `app/observations/OBS-0001.html` and `OBS-0002.html` are browseable digests. Each shipped release needs a page accessible from Reception.
- `CHANGELOG.md` is the conventional technical ledger.
- `PROJECT_STATE.md` and roadmap milestones must reflect actual release readiness.
- When published, record the Git tag, commit SHA, packaged artifacts and SHA-256 hashes. No fabricated SHA or release link.

## Required sections in each report

1. **Header:** observation ID, date, version, release status, source revision and review state.
2. **Departmental Communiqué — FICTION:** outrageous scientific or institutional claim. No false citation, participant statement or invented metric.
3. **Statement from Public Reassurance — FACTUAL / IN CHARACTER:** truthful account of changes, verified behaviours, defects, and uncertainties, narrated by someone desperately trying to make the project appear normal.
4. **Evidence Docket — VERIFIED FACTS:** actual files changed, test commands, host/browser environment, PASS/FAIL/SKIP, measurements, source links, provenance and known limitations.
5. **Scientific observations:** only real trial results with protocol and N; otherwise **NONE — NO HUMAN DATA**.
6. **Unscheduled phenomena:** defects, failed controls, regressions and unverified claims, including impact and owner.
7. **Outstanding investigations:** specific next checks and decision gates.
8. **Release trace:** changelog parity, source and file hashes if known, rollback/restore path, reviewer, errata.
9. **PR sign-off:** an original in-character line that does not alter the factual status.

## Anti-fabrication rules

- A passing static check proves only what its assertions cover. It does **not** prove user experience, audio fidelity, physical timing or neurological effect.
- Browser automation verifies the executed scenarios, not subjective human perception. Use exact browser/version/headless/headed and scenario names.
- A source linked from an atlas record is not evidence that a composition was replicated. Distinguish metadata checks, full-text review, replicated signals and independent human observations.
- The offline release file, test command and sample size must be stated. Use **NOT TESTED**, **NOT DEPLOYED** and **NO PARTICIPANT RESULTS** when true.
- A PR officer may be confused, afraid of the scientists, or weary of management; the numbers may not be confused.
- Post-release corrections are errata with dates; never silently rewrite measured results or past releases.

## Release workflow

1. Read the actual diff and completed test logs; gather source SHA and artifact hashes.
2. Draft the Evidence Docket first, before writing jokes. Record negative and unverified results.
3. Write the scientist's fictional communiqué and the PR officer's factual explanation of that same record.
4. Compare every substantive sentence against evidence, then update the technical changelog.
5. Publish the browser-friendly observation digest and link from Reception.
6. Reject the release if the narrative and evidence contradict or if a claimed success is unsupported.

*Public Reassurance assures visitors that these procedures are routine. They were introduced after Research attempted to classify a 404 page as a successful teleportation.*
