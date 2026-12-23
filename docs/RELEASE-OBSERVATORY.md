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

Run this cycle at the end of each bounded tranche. Publish eligible work once prepublication checks pass and the owner's instructions permit it. For local-only work or a blocked release, hand off the exact candidate revision, what remains unpublished, the reason and the next action. Resume there when the restriction clears.

1. **Set the scope.** Identify the last verified public revision from the Pages run and release receipt. List the changes visitors should be able to find from Reception. Keep optional additions in the backlog. A blocked study may be deferred independently of other qualified work.
2. **Check the candidate.** Review the outgoing commits and the intended `app/` artifact for private material before any public push. Use a clean preview from reviewed files. Run the checks in [AGENTS.md](../AGENTS.md#build-contract), the runtime suite (`node --test tests/experiment-runtime.test.js`) for apparatus changes, and the applicable research, safety and lifecycle checks. Record the tested revision, conditions, results and gaps. Withhold any affected apparatus that fails its required checks.
3. **Prepare the release.** For research changes, finish the Evidence Docket and **OBS-####** digest. Check links from Reception, Research, Experiments and Archives as applicable. Keep preparation and publication dates distinct. Update the ledger and public project state without private notes. Keep **Awaiting Public Reassurance** until an independent **PR-####** notice exists. When issued, cross-check the notice against the dispatch and its evidence. Link the notice from Reception and the ledger. Preserve original dates and adverse findings. Recheck any changes to the candidate before publishing.
4. **Publish and verify.** Follow the existing [Pages workflow](DEPLOYMENT.md#github-pages). Every push to `main` triggers deployment, including documentation changes. Inspect the integrity and Pages results for the exact deployed revision. In a fresh browser, start at [Reception](https://geeboh.github.io/LIMEN/) and follow the changed routes on mobile and desktop. Check the new content, assets and relevant controls under `/LIMEN/`. Compare the rendered Activity Board with the generated feed and reachable commit count for that revision. Report any feed degradation separately.
5. **Learn from visitors.** During the next tranche, review feedback visitors choose to share. Record the affected release, route, expected behaviour and observed difficulty without personal data. Prioritise reproducible defects and keep enhancements in the backlog. Treat feedback as a usability lead. Keep participant research subject to the [consent protocol](SCIENTIFIC-GOVERNANCE.md#consent-and-privacy).

**Release receipt.** Return the previous and deployed revisions, workflow links, public entry points, test and feed results, remaining limitations and next actions in the handoff. Distinguish local work, deployment and verified public access. Record any failed deployment or incomplete live check explicitly. Keep lifecycle, physical-device and human qualification separate. Use the handoff or pull request for the receipt to avoid triggering another deployment solely to record the last one.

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
