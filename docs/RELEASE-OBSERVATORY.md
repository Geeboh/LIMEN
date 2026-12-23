# Release Observatory — Two Independent Publishing Desks

**Directive OBS-002 — Research does not ask permission to be excited. Public Reassurance does not ask permission to be concerned.**

LIMEN has three distinct voices but two formal publication streams. LIMEN Research and the Department of Public Reassurance issue official records. The custodian’s manually authored shift notes are public, unofficial visitor copy, not a formal publication or private evidence. The Activity Board is an authored notice wall, not a reaction feed. Keep research claims evidence-bound; never invent participants, measurements, or findings.

## Publication A — LIMEN Research Dispatches

`reports/observations/OBS-####.md` and `app/observations/OBS-####.html`.

Research is incandescent with curiosity, impulsively enthusiastic and *very, very ethical*. The researchers announce what they've built, what they hope to discover, and why they cannot contain their excitement. They do **not** claim a hypothesis has been proved by an unrun test. Every release dispatch includes a machine-checkable Evidence Docket with exact changes, commands, PASS/FAIL/SKIP, known issues, unknowns and source revision.

Research can publish after technical/research/safety gates pass **without waiting for Public Reassurance's editorial response**. When data are missing, Research can excitedly announce the question—not the invented result.

## Publication B — Department of Public Reassurance Notices

`reports/reassurance/PR-####.md` and `app/reassurance/PR-####.html`.

Public Reassurance learns what Research has already told the public and issues a separate, independently signed, increasingly strained response. It links the original OBS record, explains what is technically verified, records adverse findings and requests that Research cease using the term “mostly unbounded” in grant applications.

PR is **not** a second heading by the same author. It may publish independently when a specific matter warrants a separate record. Do not invent dates, delays, current status, or background activity. An absent PR is silence, not a task or waiting state; retain any historical wording only as unchanged record text.

When already-published evidence needs correction, use a dated PR notice and linked OBS erratum; preserve the historical original.

## The shared Ledger — CHANGELOG.md

Keep normal version numbers and factual engineering, test, deployment, limitation, and publication-link details. Do not add an in-character Public Reassurance interjection or attributed reaction to the Changelog.

When no PR has been issued, leave the ledger silent; do not add an “Awaiting response” marker or imply future work. Preserve prior factual history.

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
3. **Prepare release.** For Research changes, finish the Evidence Docket and `OBS-####` digest. Check applicable facility links. Keep preparation and publication dates distinct. Update the ledger and public state without private notes. `PR-####` is independent and optional, published only for an actual matter; when issued, cross-check it against the source and link it separately. Without PR, leave the ledger silent. Preserve original dates and adverse findings. Recheck candidate changes before publishing.
4. **Publish and verify.** Follow the existing [Pages workflow](DEPLOYMENT.md#github-pages). Every push to `main` triggers deployment, including documentation changes. Inspect the exact deployed revision. In a fresh browser, start [Reception](https://geeboh.github.io/LIMEN/) and follow changed routes on mobile and desktop. Check content, assets, and relevant controls under `/LIMEN/`. Compare the static Board with `data/activity-board.json`: stable IDs, authored order, kinds, correct attributions and dates, full text, and local destinations. Include a validated public SVG doodle annotation only as a child of its parent slip; exclude drafts, provenance, and internal editorial notes. Run `python3 tools/build_activity.py --check`; verify staged tree against `tools/pages-manifest.txt` and local links. Git-history changes without authored-data changes must not alter Board content. Report stale Board output or artifact-manifest failures separately.
5. **Learn from visitors.** During the next tranche, review feedback visitors choose to share. Record the affected release, route, expected behaviour and observed difficulty without personal data. Prioritise reproducible defects and keep enhancements in the backlog. Treat feedback as a usability lead. Keep participant research subject to the [consent protocol](SCIENTIFIC-GOVERNANCE.md#consent-and-privacy).

**Release receipt.** Return previous and deployed revisions, workflow links, public entry points, test results, authored Board and staged-artifact results, remaining limitations, and next actions. Distinguish local work, deployment, and verified public access. Record failed deployments or incomplete live checks explicitly. Keep lifecycle, physical-device, and human qualification separate. Use a handoff or pull-request receipt to avoid triggering another deployment solely to record the last one.

## Facility Activity Board

`data/activity-board.json` is the canonical authored source. Edit an existing notice there, run `python3 tools/build_activity.py`, and preserve placement and artwork unless a separately accepted design change requires otherwise. `tools/build_activity.py` validates IDs, issuers, dates, text, local links, images, and child annotations before rendering no-JavaScript `app/activity.html`. Eight authored papers appear on the physical wall; OBS-0013 and PR-0001 remain compact linked catalogue entries. Doodles and torn tabs stay attached to their parent paper. Drafts, provenance, and editorial annotations stay out of visitor output.

Pages checks the rendered Board and local links, then copies only files listed in `tools/pages-manifest.txt` into a temporary staging directory. The source and staged trees must both have valid local links. Evidence and unlisted files are excluded; any referenced target missing from the manifest fails staging. The Board does not use Git history.
The Board has an authored spatial order and progressive close-reading, comparison, and large-print controls. Every paper and link remains readable without JavaScript. It is not a reaction feed or build log.

## Source of truth

- Experiments: `atlas/experiment-registry.json`, apparatus source, recorded settings and tests.
- Research Dispatches: `reports/observations/`.
- PR Notices: `reports/reassurance/`.
- Public HTML: `app/observations/` and `app/reassurance/`.
- Shared ledger: `CHANGELOG.md`.
- Publication requirements: `docs/INSTITUTIONAL-STYLE.md`, `docs/OFFICE-OF-PUBLIC-REASSURANCE.md`, `docs/SCIENTIFIC-GOVERNANCE.md`.

