# Participant Data — Evidence Handling Policy

The current static site does not upload trials, request a microphone or load external trackers. The PHONOMA legacy demonstrator may use browser local storage for voluntary observations; it also supports JSON export. Browser local storage can be absent/unstable under file:// or privacy modes; never imply it is a backup.

For future features:

- Ask specific permission before recording voice, camera, bodily movement, eye motion or health-adjacent self-reports.
- Show a data inspection/download/delete control and retention policy.
- Separate participant identity from experiment samples whenever possible.
- Keep sensitive calibration profiles local by default; shared research must require informed opt-in and deidentification.
- Avoid storing hidden-answer targets in participant-facing exported stimulus files for blinded tests unless separately encrypted or released after a trial.
- Avoid cloud services and mandatory accounts for initial experiments.

**Departmental note:** Personal data is not an anomaly the Records Office is authorized to misplace.
