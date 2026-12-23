# LIMEN Programme — Milestones and Acceptance Gates

The project is a research programme. The status **planned** must not be promoted to **demonstrated** without the associated test evidence.

| Milestone | Scope | Acceptance evidence | Status |
| --- | --- | --- | --- |
| **M0** | Bootstrap, manifesto, gallery, initial apparatus, source inventory, observation protocol | ZIP passes static validation; files can be inspected | **Package checks, local smoke and Pages deployment verified; human/device qualification pending** |
| **M1** | Atlas qualification | All P0 entries have checked primary sources, operational definitions and evidence limitations; 20+ carefully reviewed candidate entries | Planned |
| **M2** | Experiment kernel and reproducibility | Schema-validated stimuli/trials, seeded generations, controls, export/import and version lock; tests | Planned |
| **M3** | PHONOMA validation | Stereo device matrix, independent listening, phase/spectral tests, observed clarity vs mono; failures included | Planned |
| **M4** | Boundary instrumentation | Forward/back sweeps, hysteresis mapping, judgments and uncertainty; no claimed percept without data | Planned |
| **M5** | Listener calibration | Optional consented profile, calibrated response quality, retrials, privacy and portability | Planned |
| **M6** | Perceptual primitives registry | Independently addressable, composable mechanisms with requirements/conflict contracts | Planned |
| **M7** | Cross-modal gallery | Audio/visual cue linking with synchrony accuracy and sensible physical controls | Planned |
| **M8** | Inverse perceptual search | Sample-efficient candidate optimizer with held-out trials and anti-leakage controls | Planned |
| **M9** | Experience composer | Versioned state trajectories, interaction primitives, ablations and replay; no unsupported efficacy claims | Planned |
| **M10** | Spatial/VR explorer | Optional WebXR, guardian boundaries, collision-free seated baseline, motion sickness review | Planned |
| **M11** | Future domains | Haptic, vestibular and embodiment concepts only after ethics, apparatus and safety qualification | Planned |

## Roadmap sequence

**First three gates only:** M0 → M1 → M2. Build honest foundations before claiming the ability to construct absent experiences. The PHONOMA educational prototype exists now, but its code and perceptual behavior still need requalification within LIMEN.

## Work-package IDs

- **T1** setup and static web release; **T1-S1** repo structure, **T1-S2** offline open, **T1-S3** Pages, **T1-S4** telemetry/privacy audit.
- **T2** research catalogue; **T2-S1** deduplicate taxonomy, **T2-S2** check primary sources, **T2-S3** categorize mechanisms, **T2-S4** design experiment candidates.
- **T3** experiment registry; **T3-S1** formal schema, **T3-S2** deterministic controls, **T3-S3** browser diagnostics, **T3-S4** reproducibility reports.
- **T4** auditory qualification; **T4-S1** stereo routing, **T4-S2** frequency-domain tests, **T4-S3** blind listener protocol, **T4-S4** recovery and teardown tests.
- **T5** perceptual boundary study; **T5-S1** staged cue mismatch, **T5-S2** interpretation reports, **T5-S3** forward/back hysteresis, **T5-S4** exploratory data visualization.
- **T6** release observatory; **T6-S1** report templates, **T6-S2** evidence linking, **T6-S3** changelog parity, **T6-S4** published gallery indexing.

## Success metrics

- **Technical:** deterministic rendering, sensible latency logs, no broken paths, reproducible parameters, immediate STOP/bypass, no network dependence for baseline.
- **Scientific:** source-checked phenomenon coverage; blinded recognition vs controls; intra-listener reliability; between-condition difference with uncertainty; rate of negative findings recorded.
- **Creative:** independent visitor can open a local page and understand what can/cannot be concluded; user-defined perceptual journeys are inspectable; artwork contributes mood without prejudicing measured conditions.
- **Cost:** zero required paid services; avoid unnecessary runtime frameworks and heavyweight dependencies.

## Definition of done for any milestone

- Implementation + test and diagnostic evidence.
- Limitations explicitly stated.
- Updated atlas records and experiment registry where affected.
- Observation Report and technical changelog.
- No silent modification of previously published trial methods or data.
At tranche boundaries, review the applicable [publication cycle](docs/RELEASE-OBSERVATORY.md#publication-workflow) and carry authorized deferred work forward. No OBS, PR, pair, placeholder, or public reaction is automatically due; silence is valid.

## PARALLAX Tranche 03 (PX-T03) — HOLD

**HOLD — partial, not qualified; no resumption authorized.** Keep the current-browser matrix unverified. Do not expand, qualify, publish, or claim completion. This hold authorizes no further Tranche 03 work. See [Editorial Continuity](docs/EDITORIAL-CONTINUITY.md) and the [PARALLAX checkpoint](docs/FOUNDATION-CONSOLIDATION.md).
