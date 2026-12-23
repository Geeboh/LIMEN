# Release Observatory — Two Independent Publishing Desks

**Directive OBS-002 — Research does not ask permission to be excited. Public Reassurance does not ask permission to be concerned.**

LIMEN has three distinct voices but only two formal publication streams. LIMEN Research and the Department of Public Reassurance publish official records. The custodian's manually written shift notes are private and unofficial. The Activity Board may display reactions in all three voices; it is not a publication. Keep research results tied to evidence and do not invent participants, measurements, or findings.

## Publication A — LIMEN Research Dispatches

`reports/observations/OBS-####.md` and `app/observations/OBS-####.html`.

Research is incandescent with curiosity, impulsively enthusiastic and *very, very ethical*. The researchers announce what they've built, what they hope to discover, and why they cannot contain their excitement. They do **not** claim a hypothesis has been proved by an unrun test. Every release dispatch includes a machine-checkable Evidence Docket with exact changes, commands, PASS/FAIL/SKIP, known issues, unknowns and source revision.

Research can publish after technical/research/safety gates pass **without waiting for Public Reassurance's editorial response**. When data are missing, Research can excitedly announce the question—not the invented result.

## Publication B — Department of Public Reassurance Notices

`reports/reassurance/PR-####.md` and `app/reassurance/PR-####.html`.

Public Reassurance learns what Research has already told the public and issues a separate, independently signed, increasingly strained response. It links the original OBS record, explains what is technically verified, records adverse findings and requests that Research cease using the term “mostly unbounded” in grant applications.

PR is **not** a second heading written by the same fictional author. Its response may appear in a later commit. Do not invent a publication date, timed delay, current work status or a promise of background activity. Until issued, label the record **Awaiting Public Reassurance**.

When already-published evidence needs correction, use a dated PR notice and linked OBS erratum; preserve the historical original.

## The shared Ledger — CHANGELOG.md

Keep normal version numbers and real details about code, test outcomes, deployment and limitations. Phrase the release heading and descriptions as LIMEN's jubilant apparatus announcements. A **clearly identified Public Reassurance interjection** appears below the corresponding release when published, linking the separate `PR-####` notice. The interjection reads like a department trying to repair a statement issued before it was consulted—not the scientists becoming sober halfway through a sentence.

When PR has not published, record **Department of Public Reassurance: Awaiting response**. Later add the actual notice with an attributed intervention without removing the prior factual history.

## Non-negotiable evidence gates

- Test logs and file identities are not theatrical material. Do not invent a sample size, study, version, link, safety assessment, commit, or passed test.
- A passing CI run proves only what CI tested. No human perceptual effect is established without actual protocol and participant results.
- Use **NOT TESTED**, **NOT DEPLOYED**, and **NO PARTICIPANT RESULTS** where applicable.
- Static Pages has no installer. Clean local-archive first use was checked; hosted first use and repeat refresh remain **NOT TESTED**. Upgrade preserving browser responses, an injected failed Pages upgrade with verified prior-site rollback, and removing a local copy/bookmark while retaining browser and exported responses also remain **NOT TESTED**. Do not mark ready until applicable native lifecycle evidence is recorded; no production failure will be injected.
- Protect informed participation, privacy, stop/bypass, and participant comfort.
- Keep the artistically fictional department's speeches separate from measured evidence by attribution and actual methods, not `— FICTION`/`— FACTUAL ACCOUNT`/`— PLAIN FACTS` suffixes.
- Do not replace an unsuccessful perceptual experiment with a successful joke.
- Do not rewrite historical findings to make a later recovery look like an original success.

## Publication workflow

1. Inspect the actual diff and completed CI logs, gather exact source hashes and experiment conditions.
2. Draft/verify the Evidence Docket and complete the applicable technical, research and safety gates.
3. Publish an independently authored, highly excitable **OBS-#### Research Dispatch** and its browser digest; link from Reception and update `CHANGELOG.md` with precise changes. Mark PR as awaiting response if not yet issued.
4. When a distinct PR account has been written, publish a **PR-#### Public Reassurance Notice** and browser digest, linking OBS and the actual evidence. Link the PR notice from Reception and the Changelog.
5. Cross-check both accounts against one evidence record. Update the ledger and project state; preserve negative findings and the original dates.
6. Verify site paths and browser behavior for newly added pages. An automated run does not qualify subjective experience.

## Facility Activity Board

`app/activity.html` displays a deterministic snapshot built by `tools/build_activity.py` during the Pages workflow. The workflow builds the feed in the checkout before uploading `app/`; it does not commit the generated feed. The snapshot includes one entry for each commit reachable from the build's `HEAD`, ordered in oldest-first topological order. It is not a live event stream.

The feed shows commit data and reactions, not proof of research, test outcomes, or deployment. It emits no invented timestamps. It links an OBS or PR record only when the matching HTML record exists in the built site.

Scientific paths force Research, Public Reassurance, and janitor reactions, including when a commit footer overrides the classification. Research appears before Public Reassurance. The janitor's shift notes are not generated by this process and remain manual.

The snapshot only describes history reachable from the revision used for that build. It does not include unreachable commits, guarantee a successful Pages deployment, or establish a scientific result. The workflow allows the Activity Board generation step to fail without stopping Pages deployment, so a deployed site may lack a generated feed.

## Source of truth

- Experiments: `atlas/experiment-registry.json`, apparatus source, recorded settings and tests.
- Research Dispatches: `reports/observations/`.
- PR Notices: `reports/reassurance/`.
- Public HTML: `app/observations/` and `app/reassurance/`.
- Shared ledger: `CHANGELOG.md`.
- Publication requirements: `docs/INSTITUTIONAL-STYLE.md`, `docs/OFFICE-OF-PUBLIC-REASSURANCE.md`, `docs/SCIENTIFIC-GOVERNANCE.md`.

*The Department of Public Reassurance has objected to being listed as a “secondary sensory system”. Research would like to know if an objection can be measured in decibels.*
