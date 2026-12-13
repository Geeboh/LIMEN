# Architecture — Departmental Facilities Plan

**Prepared by the Office of Infrastructure Misplacement**  
*The facility is currently on the correct side of the wall.*

## Decisions

- **Browser first, offline first:** static HTML/CSS/JS, baseline works under `file://`, no required framework, bundler, server, telemetry or account.
- **One source of truth:** structured atlas JSON and bibliography checked by scripts and generated as plain JS for offline browsing.
- **Reception assets stay separated:** `app/index.html` owns structure, `app/assets/reception.css` presentation, `app/assets/reception.js` filtering behavior and `app/assets/atlas-seed.js` generated data. Each dependency is local for offline `file://` use; experiments remain independently launchable.
- **Experiments are independently launchable:** embedded JS/CSS and direct links. Future complex protocols may require HTTPS, documented as such.
- **Evidence is first class:** stimulus provenance, code version, seed, routing, measurement, controls, observer report and unknowns.
- **Research UX vs in-world facade:** never require navigating fiction to reach STOP, safety notes, data export or protocol facts.

## Proposed layers

```mermaid
flowchart TB
  A[Reception / Anchor World] --> B[Experiment Gallery]
  C[Atlas + Bibliography] --> B
  B --> D[Experiment Kernel]
  D --> E[Stimulus Generator]
  D --> F[Playback / Renderer]
  D --> G[Response Logger]
  E --> H[Signal Diagnostics]
  F --> I[Participant]
  I --> G
  G --> J[Local Trial Export]
  J --> K[Analysis + Review]
  K --> L[Scientific Observation Reports]
  M[Optional Calibration Profiles] --> D
```

## Experiment Kernel (future M2)

- Trial lifecycle: `idle → configured → ready → presenting → response → saved / cancelled`.
- Audio engine: explicit channel layout, gain staging, scheduled timestamps, no unintended crossfeed, fade start/stop, no stale timers; process large FFT synthesis off the UI thread where justified.
- Browser APIs: Web Audio `AudioBufferSourceNode` and gains for offline static demos. AudioWorklet for future live DSP only on **secure contexts** (localhost/HTTPS); never silently break file:// baseline.
- Renderer: requestAnimationFrame for visual UI only, not a sub-millisecond stimulus clock. Display refresh rate and possible aliasing must be reported.
- Output: metadata must capture requested parameters vs measured output, analysis versions and actual supported device limitations.
- Stimulus inspect: left alone, right alone, duplicated channel, same-channel controls, normal binaural pair, optional invert/delay route. *Do not use mono sum alone as control*—phase cancellation may create ordinary monaural spectral cues.
- Browser storage: optional and local, with explicit export/reset. Do not assume `localStorage` is available on file:// everywhere.
- Reproducibility: deterministic seeds, canonical configs, generated hashes and renderer versions; listening reports cannot be reproduced by seed alone.

## Shared contracts

- `atlas/phenomena.json` stable phenomenon IDs `P-####`, `evidence_status` separate from `demo_status`.
- `atlas/bibliography.json` verified source metadata and caveats.
- `atlas/experiment.schema.json` controls experiments without inventing scientific results.
- `atlas/experiment-registry.json` initial apparatus + status.
- `reports/observations/OBS-####.md` human-readable scientific notes, and `CHANGELOG.md` plain technical diffs.

## Proposed folder growth

```text
app/
  index.html
  assets/                    # stable branded assets, generated catalog JS
  experiments/               # standalone, independently launchable HTML
  kernel/                    # later: framework-free shared testable modules
atlas/
  phenomena.json
  bibliography.json
  experiment-registry.json
docs/                         # standards and architecture
prompts/                      # OMP operations
reports/observations/         # scientific release notes
tools/                         # validation and source sync
```

## Performance/instrumentation from day one

- Log lifecycle transitions, selected route, audio sample rate, channel count, generated buffer length, seed, load time, peak and RMS where available, device/capabilities, errors and teardown.
- Keep debug UI opt-in but one click away; preserve logs in exported reports.
- Do not block the UI generating large buffers; signal generation can use a Worker with explicit cancellation and fallback.
- Continuous processes require health checks, PID/port/termination management and visible error state.
- Validate output waveforms algorithmically; separately run actual browser/perceptual qualification.

## Security and hosting

No default network requests from the app. GitHub Pages publishes the static `app/` directory, not raw participant data. LAN hosting is possible with a normal HTTP server; never expose personal trial reports, open write endpoints or a control plane by default.

The Anchor World uses user-requested project art. An atmospheric representation of a fictional office must not be confused with measurement or an actual facility.
