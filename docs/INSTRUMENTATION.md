# Facility Diagnostics — Don't Discover Failures After the Timeout

The department has a strict policy against assuming processes are healthy because they have not yet complained.

## Required debug fields for each apparatus

- Timestamp and trial/run IDs, parameters and deterministic seeds.
- Start, stop, pause, cancellation, teardown and state transitions.
- Audio context state, sample rate, actual channel routing, digital gain, peak/RMS and source duration.
- Visual refresh characteristics, frame drops, focus changes and precision limits if relevant.
- Record unexpected browser exceptions, unsupported APIs, memory/CPU warnings and permission failures.
- Explicitly distinguish **software passed tests** from **participant perceived effect**.

## Failed deployment or hanging process

If a long-running process is launched, capture PID, command line, port, log path, expected ready check, and the exact error/timeout state. Re-query actual readiness, do not wait for the full timeout if a process has already failed. Stop any temporary service when done.

## Test taxonomy

1. Static integrity: paths, valid JSON, no external service dependencies.
2. DSP numeric tests: signal spectra, interaural phase and amplitude, deterministic synthesis, clipping.
3. Browser lifecycle: real user-click start/stop/resume, disconnected device behavior, file://, HTTPS.
4. Perceptual protocol: blind targets, controls, participant judgments, confidence intervals.

Never conflate tests 1–3 with 4.
