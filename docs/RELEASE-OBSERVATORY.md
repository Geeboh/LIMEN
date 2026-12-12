# Release Observatory — Scientific Observations as Release Notes

**Directive OBS-001.** Every user-facing release is a scientific-style **Observation Report** with deliberately overconfident fictional scientists and a **real factual section written by the Office of Public Reassurance**, whose increasingly desperate attempts at professional composure are part of LIMEN's signature voice.

Read [`OFFICE-OF-PUBLIC-REASSURANCE.md`](OFFICE-OF-PUBLIC-REASSURANCE.md) before writing any release. **The anxiety is fictional. The engineering evidence is not.**

## One institutional voice, one source of truth

- **Departmental Communiqué:** Research's confident announcement, never a source of fabricated data.
- **Statement from the Department of Public Reassurance:** an identifiable intervention explaining genuine changes, qualifications, failures and uncertainties.
- **Evidence Docket:** exact files, test results, platform versions, methods, sample sizes and known limitations.
- **Ledger of Apparatus Alterations:** `CHANGELOG.md` uses the same institutional voice as the reports, normal version headings, real engineering changes and at least one unmistakably attributed **The Department of Public Reassurance interjects:** paragraph per release.

Do not append `— FICTION`, `— FACTUAL ACCOUNT, IN CHARACTER` or `— PLAIN FACTS` to section headings. Make evidence distinct through rigorous content, not awkward labels.

## Release records

- `reports/observations/OBS-0001.md` is the bootstrap report; `OBS-0002.md` is the first commissioning incident. Future reports use sequential immutable IDs.
- `reports/observations/TEMPLATE.md` is the standard copy template.
- `app/observations/OBS-0001.html` and `OBS-0002.html` are browseable digests. Each shipped release needs a page accessible from Reception.
- `CHANGELOG.md` is the departmental technical ledger, with factual changes and an attributed interruption from Public Reassurance.
- `PROJECT_STATE.md` and roadmap milestones must reflect actual release readiness.
- When published, record the Git tag, commit SHA, packaged artifacts and SHA-256 hashes. No fabricated SHA or release link.

## Required sections in each report

1. **Header:** observation ID, date, version, release status, source revision and review state.
2. **Departmental Communiqué:** confident institutional account; no invented measurement or citation.
3. **Statement from the Department of Public Reassurance:** true changes, verified behaviours, defects and uncertainties, in the spokesperson's own voice.
4. **Evidence Docket:** exact files, test commands, environments, PASS/FAIL/SKIP, measurements, sources and limitations.
5. **Scientific observations:** measured participant results and method/N, or **NONE — NO HUMAN DATA**.
6. **Unscheduled phenomena:** failed checks, regressions and unverified claims.
7. **Outstanding investigations:** bounded next actions.
8. **Release trace:** changelog parity, source and artifact hashes, rollback and errata.
9. **PR sign-off:** original line that doesn't misstate the evidence.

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
4. Compare every substantive sentence against evidence, then update the Changelog in the same official voice with an attributed Public Reassurance interjection.
5. Publish the browser-friendly observation digest and link from Reception.
6. Reject the release if the narrative and evidence contradict or if a claimed success is unsupported.

*Public Reassurance assures visitors that these procedures are routine. They were introduced after Research attempted to classify a 404 page as a successful teleportation.*
