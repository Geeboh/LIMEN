# Activity Board reconstruction ledger

**Scope:** independent reconstruction of the Activity Board generated at verified base `8c95129d4ec3053f8550d8138c3f37d1b52edb3d`. This is an internal audit, not Board copy, a publication, or a claim about the candidate's current edition. Reconstruction completed 2026-12-23.

## Baseline and count

The baseline source is the exact `app/activity.html`, `app/assets/activity.js`, and `tools/build_activity.py` at the SHA above. The deployed `assets/activity-feed.js` was read from the Pages site built by [successful run 51236510452](https://github.com/Geeboh/LIMEN/actions/runs/51236510452), whose `headSha` is the same base SHA. Its 73 feed entries match `git rev-list --count 8c95129d4ec3053f8550d8138c3f37d1b52edb3d` (73). The builder emits one entry per commit reachable at that build revision, oldest-first topological order, including merge commits. It is a commit snapshot, not 73 visitor events.

The claim **73 / six / 42** is valid with this definition: 73 entries; six distinct ordered combinations of voice labels and exact reaction text; 42 entries use one repeated, generic Research / Public Reassurance / Janitor combination. The six combinations cover all entries:

| Combination | Entries | Original item positions |
| --- | ---: | --- |
| Generic Research question, three voices | 42 | 2–5, 7–9, 24–28, 33–39, 42–47, 50–52, 56, 58–60, 63–72 |
| Generic facility change, two voices | 17 | 1, 6, 10–12, 15–18, 20–22, 29, 40–41, 54, 57 |
| Generic facility change, three voices | 3 | 13–14, 19 |
| Generic broad facility change, three voices | 6 | 23, 30, 48–49, 61–62 |
| Four department pages linked from Reception | 4 | 31–32, 55, 73 |
| Department photographs and Reception mark | 1 | 53 |

The exact text vectors, not the displayed titles, define the six combinations. These counts do not mean six factual events or six unique publications. The feed's record links are derived from identifiers in commit text and changed paths when matching HTML exists. A repeated OBS/PR link therefore does **not** prove that commit published that record or that the underlying event happened again.

## Date and evidence rules

The feed has no dates. The base commit's committer timestamp is `2026-12-23T14:19:28+11:00`; it is a Git timestamp, not an event or publication date. This reconstruction date is 2026-12-23. Publication dates below are used only where an OBS/PR or release source states them. A commit recording a deployment is not itself deployment evidence. Deployment and public access claims cite the corresponding release record or workflow.

The first actual open/not-open sequence is clear: [OBS-0002](../reports/observations/OBS-0002.md) says repository source was published on 2026-12-12 but Pages was **not deployed**; [OBS-0003](../reports/observations/OBS-0003.md) records Pages enabled, run [48974958003](https://github.com/Geeboh/LIMEN/actions/runs/48974958003) successful, and the public URL returning HTTP 200. Later deployments are stated in [OBS-0009](../reports/observations/OBS-0009.md), [CHANGELOG.md](../CHANGELOG.md), and their linked workflow runs. The verified base deployment is run 51236510452 above.

The actual visitor route recorded for the custodial pages is Reception footer `B-00 / SERVICE ACCESS` → `app/custodial/closet.html` → `app/custodial/shift-notes.html` ([release record](../CHANGELOG.md), [Release Observatory](RELEASE-OBSERVATORY.md)). These are pages and navigation, not a verified physical corridor or visitor journey. The shift notes are unofficial personal writing, not Research or PR publication ([Release Observatory](RELEASE-OBSERVATORY.md)). No other visitor directions or visitor actions are asserted here.

## Item-by-item disposition

Item numbers follow the baseline feed order exactly. SHA prefixes identify the corresponding commits in the baseline history. “Retain” means retain the sourced historical fact, not the generated reaction prose. “Combine” folds adjacent implementation commits into the sourced event. “Rewrite” replaces a generated implication with the bounded record. “Supersede” means the commit is a record of an earlier release/status, not a new event. “Omit” means no visitor-facing or independently supported event is claimed.

| Items and source commit(s) | Disposition | Source and reason |
| --- | --- | --- |
| 1 — `8bf92f01` Initial commit | Omit | Generic generated facility notice over an initial repository commit. Retain only the Git fact that the repository began; do not call it a facility or visitor event. |
| 2–3 — `a5d6755c`, `470cdec5` | Retain, rewrite | [OBS-0001](../reports/observations/OBS-0001.md) and [OBS-0002](../reports/observations/OBS-0002.md) distinguish bootstrap package from repository commissioning. Both reports date 2026-12-12; OBS-0002 explicitly says Pages was not deployed. Neither reports human results. |
| 4–5 — `0350f994`, `048b55da` | Combine, supersede | Public Git subjects record editorial voice/heading revisions, not two new notices. Use the dated publication boundary and later two-desk account in [OBS-0003](../reports/observations/OBS-0003.md), [OBS-0004](../reports/observations/OBS-0004.md), and [Release Observatory](RELEASE-OBSERVATORY.md). |
| 6–7 — `4cbf542f`, `4b826e92` | Combine | Treat as establishing independent Research and Public Reassurance streams, not standalone research outcomes. [OBS-0004](../reports/observations/OBS-0004.md) confirms editorial expansion only, no perceptual test. |
| 8–9 — `5cee38a3`, `b9eb5661` | Retain separately | [OBS-0004](../reports/observations/OBS-0004.md) and [PR-0001](../reports/reassurance/PR-0001.md) are separate publications, both dated 2026-12-13. PR-0001 responds to OBS-0004; it is not a second authorial voice appended to that dispatch. |
| 10–12 — `535bb04d`, `d99b561f`, `545ee704` | Combine | Public Git history supports external-reference and public-boundary documentation changes. Do not inflate them into independent visitor discoveries; use the boundary stated in [Release Observatory](RELEASE-OBSERVATORY.md). |
| 13–17 — `c8297d76`, `87579f5e`, `36179a90`, `10880196`, `1dd59fb4` | Retain route, rewrite status | Treat as one custodial page/navigation feature. The sourced route is B-00 → closet → Shift Notes above. The notes are unofficial personal writing; this is not a formal publication or evidence of visitors using the route. |
| 18–22 — `3a5737b5`, `28ac29bb`, `21efcae7`, `8a0d9726`, `b1cfb36d` | Combine | Canonical-mark and visual-direction commits are design history. [OBS-0008](../reports/observations/OBS-0008.md) documents the approved mark and derived variants, and expressly disclaims a perceptual experiment or physical facility. |
| 23 — `0c751f63` | Omit | Git subject identifies an internal Cortex handoff. No public visitor event or scientific result is inferred from handoff work. |
| 24–28 — `4f673d48`, `ce9066ad`, `47e500ce`, `4bbce143`, `152827c9` | Combine, rewrite | Several commits and a merge span reception/atlas corrections and brand/mobile work. Use the separate bounded source and publication accounts in [OBS-0003](../reports/observations/OBS-0003.md), [OBS-0005](../reports/observations/OBS-0005.md), and [OBS-0008](../reports/observations/OBS-0008.md); do not treat repeated links as repeated publications. |
| 29–30 — `4b72b09d`, `dae74ac3` | Supersede | Commit subjects record a deployment/release-source account. Cite only a verified deployment receipt, such as [OBS-0003](../reports/observations/OBS-0003.md) or the later release records; do not turn either commit into a deployment event by itself. |
| 31–34 — `f1878d63`, `4c538dc0`, `991c1382`, `6ba6373a` | Retain, combine | One separate-page/navigation rollout and its evidence-path corrections. [OBS-0009](../reports/observations/OBS-0009.md) dates the dispatch 2026-12-13, names the four pages, and records Pages run [49089529669](https://github.com/Geeboh/LIMEN/actions/runs/49089529669). It reports no participant result. |
| 35–38 — `88b66bac`, `0eead38c`, `4fc863fd`, `e295682b` | Combine | Custodial layout/art and qualification follow-ups belong to the sourced custodial route/appearance, not four new visitor events. Use dated source in [OBS-0008](../reports/observations/OBS-0008.md) and [CHANGELOG.md](../CHANGELOG.md). |
| 39–47 — `0d70053a`, `8ac37e5e`, `298fe0b9`, `239a4622`, `241301db`, `40da5aab`, `9b507440`, `cad4cb79`, `7dac97bb` | Combine, rewrite | These are status corrections, source review, responsive/brand fixes, and record-link changes. Keep only claims supported by [OBS-0007](../reports/observations/OBS-0007.md), [OBS-0008](../reports/observations/OBS-0008.md), and [CHANGELOG.md](../CHANGELOG.md). No participant outcome is supported. |
| 48–54 — `fd362d34`, `63cc66c9`, `a9173dd0`, `2cfd9b68`, `60b6afac`, `e46ec9b4`, `7f16d898` | Combine, rewrite | Release notes, route corrections, and department imagery/design revisions are not separate new publications. Use [OBS-0009](../reports/observations/OBS-0009.md), [CHANGELOG.md](../CHANGELOG.md), and GitHub pull request [#2](https://github.com/Geeboh/LIMEN/pull/2) for the public rollout; keep design changes distinct from physical-room claims. |
| 55–58 — `af999cf8`, `016e12f4`, `5a83d70d`, `9e184437` | Retain release, combine correction | GitHub pull request [#2](https://github.com/Geeboh/LIMEN/pull/2) records department launch/selective reactions. Pull request [#3](https://github.com/Geeboh/LIMEN/pull/3) and [CHANGELOG.md](../CHANGELOG.md) record the in-character Board correction and deployment; the ledger reports 58 entries for that earlier build. Do not conflate that count with this 73-entry base. |
| 59–60 — `3743c25d`, `d6db2cfc` | Omit details; record evidence gap | These commits reference OBS-0010 and GitHub pull request [#4](https://github.com/Geeboh/LIMEN/pull/4). OBS-0010 files/evidence were not inspected, as required. No claim about its qualification, measurements, screenshots, or results is made here. Only public Git subjects and pull request merge identity are recorded. |
| 61–62 — `1e667a1b`, `9c5f1711` | Combine | GitHub pull request [#5](https://github.com/Geeboh/LIMEN/pull/5) and [Release Observatory](RELEASE-OBSERVATORY.md) distinguish site release from record/source revision. This is release-accounting history, not a second deployment or visitor event. |
| 63–64 — `c59d922a`, `0630349e` | Combine | Governance/evidence-boundary documentation. Retain as policy history only, sourced to [Scientific Governance](SCIENTIFIC-GOVERNANCE.md) and [Experiment Standard](EXPERIMENT-STANDARD.md); do not report research results. |
| 65 — `74fd9f45` | Retain, rewrite | [OBS-0011](../reports/observations/OBS-0011.md) was prepared 2026-12-21 and published 2026-12-23. Its source commit and publication date differ. It records software checks and explicitly no human observations. |
| 66 — `d68f834c` | Retain, rewrite | [OBS-0012](../reports/observations/OBS-0012.md) was prepared 2026-12-22 and published 2026-12-23. It identifies the source revision separately from its implementation commit, leaves M1 partial, and reports no participant results. |
| 67–68 — `d2b19500`, `9099cd51` | Retain, combine | [OBS-0013](../reports/observations/OBS-0013.md) was prepared and published 2026-12-23; it bounds four software primitives and claims no perceptual result. Pair the implementation/navigation commits with that report, not with an inferred visitor outcome. |
| 69–70 — `b39c168e`, `c3535ba8` | Omit as separate events | Public Git subjects identify a transition opt-in removal and navigation test. They may be cited as engineering history, not as visitor-reported behavior or independent publication. |
| 71 — `d70c0c2a` | Combine | The commit publishes dispatch metadata/source history. Treat it as part of the source/release record for OBS-0011 through OBS-0013, not another scientific event; see [CHANGELOG.md](../CHANGELOG.md). |
| 72 — `94fa2fe6` | Retain as process change | GitHub pull request [#6](https://github.com/Geeboh/LIMEN/pull/6) updates publication/live-verification practice. It is not itself a deployment or perceptual result. |
| 73 — `8c95129d` | Retain as site change | GitHub pull request [#7](https://github.com/Geeboh/LIMEN/pull/7) records Reception navigation/Visitor Guide changes. Pages run 51236510452 succeeded for this exact SHA. This proves the workflow/deployment result only, not visitor uptake or research outcomes. |

## Boundary from the candidate edition

This ledger describes the prior generated feed and its source evidence only. It does not supply wording, dates, events, or disposition decisions for a separately authored/current Board edition. Such copy must be reviewed against its own sources; generated reactions, repeated links, and commit timestamps are not evidence of visitors, publication, deployment, or perception.

## Evidence gaps

- The old feed omitted commit IDs, source paths, and dates from visitor-facing entries; mapping relies on its documented deterministic ordering and the baseline reachable-commit sequence.
- OBS-0010 content and evidence remain unreviewed. The two linked historical items are explicitly unresolved beyond public commit subjects and PR #4 metadata.
- A public release record establishes publication/deployment facts only as stated there. No device/human result, visitor response, or private record is inferred.
- No broad tests were run. The focused link/count consistency check was run after writing this ledger.
