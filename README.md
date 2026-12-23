# LIMEN

**DEPARTMENT OF PERCEPTUAL DISCREPANCIES**  
**WE BUILD THE PLACES BETWEEN PLACES.**  
*Reality is not the medium. The discrepancy is.*

![LIMEN reception — an empty institutional waiting room](app/assets/limen-reception.webp)

> **WELCOME TO LIMEN.** You are here. We are still determining where that is.

## Departmental orientation

LIMEN is an **open, browser-first research and creative laboratory** for studying and composing with the gaps among physical stimuli, expectations, inferred objects, conscious perception, and actions. It does **not** claim to create arbitrary experiences on demand: that is the ambition to investigate, with measurements and controls.

The facility and its departments are fictional. LIMEN Research and the Department of Public Reassurance are separate formal publishers. The custodian's private shift notes provide a third, unofficial voice; they are not a formal publication or scientific evidence. All claims about research and test results must remain factual.

### Enter the facility now

**Zero install:** open [`app/index.html`](app/index.html) in a modern browser. Reception works without a network connection.
Read the optional [Visitor Induction](app/induction.html) for a no-audio first trial, apparatus limits, controls, and safe-use guidance.

The three available apparatuses are:
- **PHONOMA / Auditory Fabrication** — Huggins pitch, paired-edge vowel patterns, complex harmonics, and the P-0005 one-second H3–H8/F0 comparison.
- **Boundary Division / Cue Disagreement** — an exploratory audio/visual cue interface with local response logging and JSON export; not a validated ventriloquism protocol.
- **Visual Completion Lab · VIS-001** — static contour, same-gray surround, and cube-orientation comparisons; educational adaptations, not validated effects.
Explore [Calibration](app/calibration.html), [Research](app/research.html), [Archives](app/archives.html), the [Activity Board](app/activity.html), and [External Reference / 00](app/external-reference.html).
Recent Research records: [OBS-0011 · Published; historical three-entry baseline](app/observations/OBS-0011.html), [OBS-0012 · Published](app/observations/OBS-0012.html), and [OBS-0013 · Published](app/observations/OBS-0013.html).

For a local web server, from the repository root: `python3 -m http.server 8765 --directory app --bind 127.0.0.1`, then visit `http://127.0.0.1:8765`. LAN use is optional; read [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) before binding to a LAN interface.

### What is in this bootstrap?

| Facility component | Where | Status |
| --- | --- | --- |
| Founding charter, philosophical boundary | [`docs/CHARTER.md`](docs/CHARTER.md) | Draft v0.1 |
| Comprehensive initial discovery inventory | [`atlas/phenomena.json`](atlas/phenomena.json) | **149** seeded entries; not exhaustive |
| Traceable starting bibliography | [`atlas/bibliography.json`](atlas/bibliography.json) | 23 sources; 16 metadata or abstract checks and 7 bounded full-text checks |
| Source-level evidence rules | [`docs/RESEARCH-ATLAS.md`](docs/RESEARCH-ATLAS.md) | Defined; ongoing review required |
| Reproducible experimental contract | [`docs/EXPERIMENT-STANDARD.md`](docs/EXPERIMENT-STANDARD.md) | Draft standard |
| Browser reception and initial demonstrations | [`app/`](app/) | Local and hosted headless WebKit smoke passed; physical listening not qualified |
| Programme and gated milestones | [`ROADMAP.md`](ROADMAP.md) | Planned |
| Research Dispatches and Public Reassurance notices | [`reports/observations/`](reports/observations/), [`reports/reassurance/`](reports/reassurance/), [`CHANGELOG.md`](CHANGELOG.md) | Two separate formal publication streams; the custodian's manually written shift notes remain unofficial |
| Facility Activity Board | [`app/activity.html`](app/activity.html), `tools/build_activity.py` | Generated during the Pages build from reachable Git history; no generated feed commit and no claimed research results |
| Local validation and Pages workflows | [`tools/`](tools/), [`.github/workflows/`](.github/workflows/) | Pages publishes `app/`; the Activity Board is a build-time snapshot |

## Core research distinction

1. **Stimulus:** samples, pixels, timings, physical apparatus, code. Recordable.
2. **Interpretation:** what the participant says they experienced. Measured by reports and behavior; not directly read from the app.
3. **Discrepancy:** the relationship between 1 and 2, not a hidden third waveform.
4. **Evidence:** what controlled comparisons support, with failure and uncertainty retained.

**We do not represent an interesting illusion as proof of brainwave entrainment, communication, hallucination, self-location change, or any other outcome beyond the specific observations actually collected.**

## How this project is arranged

- **The Anchor World:** an unsettling, quietly bureaucratic *somewhere* that frames experiments without masquerading as evidence.
- **PHONOMA:** first working auditory instrument; later a specialty division of LIMEN.
- **Boundary Division:** investigate fusion, ambiguity, collapse, hysteresis, rebound and aftereffects.
- **Perceptual Atlas:** structured catalogue of candidate phenomena and their primary research.
- **Perceptual Compiler (future):** searches for stimuli that make a target percept more likely for a particular calibrated listener.
- **Experience Composer (future):** combines tested primitives and interaction operators while preserving honest evidence labels.

The Activity Board lists commits reachable from the Pages build's `HEAD`. It is a build-time snapshot, not live activity, and includes no timestamps or claims about deployment, tests, or research outcomes. See [Release Observatory](docs/RELEASE-OBSERVATORY.md) for its limits.

### Initial release and commissioning

[`reports/observations/OBS-0001.md`](reports/observations/OBS-0001.md) is written as a departmental Observation Report. [`CHANGELOG.md`](CHANGELOG.md) tracks the actual modifications. LIMEN Research publishes exuberant and earnestly ethical [Research Dispatches](reports/observations/). The **separate** [Department of Public Reassurance](reports/reassurance/) issues corrective correspondence after discovering what Research has already announced; see [PR-0001](reports/reassurance/PR-0001.md) in response to [OBS-0004](reports/observations/OBS-0004.md). The shared [Changelog](CHANGELOG.md) retains technical truth and cross-references both departments. These are different authors, not a single narrator changing tone.

## Build and validate

Requires only Python 3.10+ for development checks (no Python needed to open the HTML):

```sh
python3 tools/validate.py
python3 -m unittest discover -s tests -v
```

The site has no CDN, telemetry or upload service. Neither demonstration requests microphone or camera access. PHONOMA stores a response locally only after a user selects one; it offers export and clear controls but has no separate consent prompt. Boundary Lab keeps entries in tab memory until export. Do not use these controls for participant research without an approved consent protocol.

## Start with OMP

The commissioned repository is **[Geeboh/LIMEN](https://github.com/Geeboh/LIMEN)**. Clone or extract this kit into that repository, then paste [`prompts/00-OMP-KICKOFF.md`](prompts/00-OMP-KICKOFF.md) into a new project-scoped OMP session. The kickoff prompt instructs OMP to assess/validate before changing anything and not to touch other projects.

**Repository status:** The starter kit was committed to [Geeboh/LIMEN](https://github.com/Geeboh/LIMEN) at [`a5d6755`](https://github.com/Geeboh/LIMEN/commit/a5d6755cd734c8fa7b2d392741d43427bcc27ba2). OBS-0009 was published on `main` at [`6ba6373`](https://github.com/Geeboh/LIMEN/commit/6ba6373ad6081169b139b989999f7df0246ccd91); Pages workflow [49095518984](https://github.com/Geeboh/LIMEN/actions/runs/49095518984) succeeded for `origin/main` at `88b66bacfe891eea383904a34aa348231c237b32`. Those are historical publication facts. The current integration snapshot is not a release or deployment record. No human perceptual result is claimed.

---

> **Internal memo:** Reality remains the primary unverified external dependency. Management considers this an infrastructure issue.
