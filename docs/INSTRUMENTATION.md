# Facility Diagnostics — Don't Discover Failures After the Timeout

The department has a strict policy against assuming processes are healthy because they have not yet complained.

## Required debug fields for each apparatus

- Timestamp and trial/run IDs, parameters and deterministic seeds.
- Start, stop, pause, cancellation, teardown and state transitions.
- AudioContext state, sample rate, destination channel count and requested software pan; never label these as actual routing, measured output or SPL.
- Visual refresh characteristics, frame drops, focus changes and precision limits if relevant.
- Record unexpected browser exceptions, unsupported APIs, memory/CPU warnings and permission failures.
- Explicitly distinguish **software passed tests** from **participant perceived effect**.
## FC-003 software route check

The calibration page plays a short 440 Hz sine only after a route button is pressed. Left/right/center values configure a software `StereoPannerNode`; they do not verify a physical speaker, headphone, channel path, calibrated output, or hearing safety. STOP invalidates any pending resume and silences an active source; Reset returns the UI to idle. If Web Audio or stereo panning is unsupported, fail visibly without fallback. The check has no microphone, recording, storage, or network behavior.

## Failed deployment or hanging process

If a long-running process is launched, capture PID, command line, port, log path, expected ready check, and the exact error/timeout state. Re-query actual readiness, do not wait for the full timeout if a process has already failed. Stop any temporary service when done.

## Test taxonomy

1. Static integrity: paths, valid JSON, no external service dependencies.
2. DSP numeric tests: signal spectra, interaural phase and amplitude, deterministic synthesis, clipping.
3. Browser lifecycle: real user-click start/stop/resume, disconnected device behavior, file://, HTTPS.
4. Perceptual protocol: blind targets, controls, participant judgments, confidence intervals.

Never conflate tests 1–3 with 4.
