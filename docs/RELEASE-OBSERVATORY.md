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
4. **Publish and verify.** Follow the existing [Pages workflow](DEPLOYMENT.md#github-pages). Every push to `main` triggers deployment, including documentation changes. Inspect the exact deployed revision. In a fresh browser, start [Reception](https://geeboh.github.io/LIMEN/) and follow changed routes on mobile and desktop. Check content, assets, and relevant controls under `/LIMEN/`. Compare the static Board with `data/activity-board.json`: stable IDs, authored order, kinds, correct attributions and dates, full text, and local destinations. Include a validated public SVG doodle annotation only as a child of its parent slip; exclude drafts, provenance, and internal editorial notes. Run `python3 tools/build_activity.py --check`; verify staged tree against `tools/pages-manifest.txt` and local links. Git-history changes without authored-data changes must not alter Board content. Report stale Board output or artifact-manifest failures separately.
5. **Learn from visitors.** During the next tranche, review feedback visitors choose to share. Record the affected release, route, expected behaviour and observed difficulty without personal data. Prioritise reproducible defects and keep enhancements in the backlog. Treat feedback as a usability lead. Keep participant research subject to the [consent protocol](SCIENTIFIC-GOVERNANCE.md#consent-and-privacy).

**Release receipt.** Return previous and deployed revisions, workflow links, public entry points, test results, authored Board and staged-artifact results, remaining limitations, and next actions. Distinguish local work, deployment, and verified public access. Record failed deployments or incomplete live checks explicitly. Keep lifecycle, physical-device, and human qualification separate. Use a handoff or pull-request receipt to avoid triggering another deployment solely to record the last one.

## Facility Activity Board

`data/activity-board.json` is the canonical authored source. `tools/build_activity.py` validates IDs, issuers, dates, text, local links, and nested annotation target IDs before rendering no-JavaScript `app/activity.html`. An SVG doodle annotation is a distinct validated child attached to a parent slip, rendered only inside that parent and removed with it; it is never a standalone logo or novelty item. Drafts, provenance, and internal editorial notes stay private.

Pages checks the rendered Board and local links, then copies only files listed in `tools/pages-manifest.txt` into a temporary staging directory. The source and staged trees must both have valid local links. Evidence and unlisted files are excluded; any referenced target missing from the manifest fails staging. The Board does not use Git history.
Inspection of `8c95129` found no visitor-facing kind filter in `app/activity.html` or `app/assets/activity.js`. This edition uses static kind anchors; every notice remains visible without JavaScript.

## Source of truth

- Experiments: `atlas/experiment-registry.json`, apparatus source, recorded settings and tests.
- Research Dispatches: `reports/observations/`.
- PR Notices: `reports/reassurance/`.
- Public HTML: `app/observations/` and `app/reassurance/`.
- Shared ledger: `CHANGELOG.md`.
- Publication requirements: `docs/INSTITUTIONAL-STYLE.md`, `docs/OFFICE-OF-PUBLIC-REASSURANCE.md`, `docs/SCIENTIFIC-GOVERNANCE.md`.

*The Department of Public Reassurance has objected to being listed as a “secondary sensory system”. Research would like to know if an objection can be measured in decibels.*
