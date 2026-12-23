# Visitor Route Audit — PER-04 / PER-07

Internal source inventory of the 28 shipped `app/**/*.html` routes. Local destination names below come from the current `href` attributes; this is not a browser link-resolution test. No visitor copy is reproduced here. The personal-notes route is named for inventory completeness, but its contents are intentionally not described.

## Reception and facility pages

The facility navigation links to Research (`research.html`), Experiments (`experiments.html`), Archives (`archives.html`), Observations (`index.html#observations`), Visitor Guide (`induction.html`), Calibration (`calibration.html`), and Activity Board (`activity.html`). Department routes mark their selected navigation item. This shared navigation is not present on the standalone audio/boundary demonstrations or the record pages.
There is no common footer. Current footer destinations are route-specific: Reception links to Brand Standards, External Reference / 00, OBS-0010, OBS-0009, B-00, and Activity Board; Research links to Reception and Archives; Experiments links to Reception and Archives; Archives links to Reception, Research, Activity Board, and External Reference / 00; Calibration links to Reception and Archives; Activity Board links to Reception and External Reference / 00; Brand Standards links to Reception and External Reference / 00; Visitor Guide links to Research. External Reference has a plain-language footer without a link.

| Route | Current destinations and route behavior |
| --- | --- |
| `index.html` | Reception tiles lead to `research.html`, `experiments.html`, `calibration.html`, and `archives.html`. Hero links point to `#experiments` and `#atlas`; main links lead to `experiments/phonoma-lab.html`, `experiments/boundary-lab.html`, `experiments/visual-lab.html`, and `induction.html`. Record cards reach OBS-0001–0007 and PR-0001; recent links reach OBS-0011–0013. Footer links to `brand-standards.html`, `external-reference.html`, OBS-0010, OBS-0009, `custodial/closet.html` (B-00), and `activity.html`. Atlas search/filter/results need local scripts; no-results copy is “No phenomenon has been registered under that description.” Reception navigation uses `#observations`. |
| `research.html` | Links to all three apparatus pages, Calibration, Activity Board, OBS-0011–0013, Archives, and External Reference / 00. Static overview; no download control. |
| `experiments.html` | Links to Visitor Guide, all three apparatus pages, OBS-0009–0013, Archives, Activity Board, and External Reference / 00. Safety copy remains on-page; no download control. |
| `archives.html` | Links individually to `observations/OBS-0001.html` through `OBS-0013.html` and `reassurance/PR-0001.html`; footer links to Reception, Research, Activity Board, and External Reference / 00. |
| `induction.html` | Static, script-free guide; opens silently and has no response-saving or download control. First-trial path links to `experiments/boundary-lab.html`; optional audio links to `experiments/phonoma-lab.html`; return links lead to Reception, Experiments, and Calibration. It retains consent, skip/stop, response export/delete, audio, and calibration limitations. |
| `calibration.html` | Starts in an idle, audio-off state. Its explicit stereo route controls, STOP, Reset, and live status/diagnostics are script-driven; no result certifies physical output or hearing safety. Links lead to Experiments, Research, OBS-0010, OBS-0009, Reception, and Archives. No download control. |
| `activity.html` | Physical eight-paper authored corkboard with the two earlier issued records in a separate linked collection; stable direct record destinations remain. Static notice text remains in generated HTML; optional JavaScript adds close reading, reversible VIS-001 grey comparison, and selected/all large-print views. Focused Board tests pass; final responsive, interaction, accessibility, and deployment checks remain pending. |
| `brand-standards.html` | Static identity reference with facility navigation; no page download control. |
| `external-reference.html` | External disclosure page. Header and body return to Reception; body also links to Research, Archives, and the public LIMEN repository on GitHub. |

## Apparatus pages

All three are local/offline pages. These are interface states from source markup and help copy, not verified hardware behavior.

| Route | Default, help, and empty state | Data/download and destinations |
| --- | --- | --- |
| `experiments/phonoma-lab.html` | Starts ready; responses are unavailable until listening. Help and prompts allow no sound, noise only, no difference, unclear, and skip. STOP, Escape, and page hiding stop playback. `<noscript>` says to download the file and use a current desktop browser; it contains no apparatus download link. | Explicitly saved PHONOMA responses may use browser-local storage when available; Export downloads `Phonoma_Observations.json`; Clear observations removes the local list. No shared facility navigation or in-page Reception link; source citations link out to their cited references. |
| `experiments/boundary-lab.html` | Starts in manual-trial, idle state with 0 recorded observations. Prepare creates an order but does not play; report/skip controls start disabled. Help explains STOP discards the current answer; Reset retains recorded responses; Clear local session clears in-tab results. No `<noscript>` fallback. | Export downloads `limen-boundary-observations-v2.json`; no microphone, tracking, upload, or automatic response save is stated on-page. No shared facility navigation; research citations link externally. |
| `experiments/visual-lab.html` | Starts idle with no stimulus shown or recorded. Prepare, Start, STOP, Reset, response choices, and live status control the trials; the trial begins hidden. Help explains that STOP hides/cancels and Reset clears the run and unsaved responses. No `<noscript>` fallback. | Responses stay in memory until export or reset; Export is disabled until a response exists and downloads `limen-vis-001.json`. Header navigation leads to the seven facility destinations above; page links return to Experiments and Reception. |

## Research and reassurance record pages

Each route remains a static record, not an interactive apparatus. Each has a direct Return to Reception link. No record page offers an app-generated download. All thirteen routes are listed individually:

| Route | Disposition and additional current destinations |
| --- | --- |
| `observations/OBS-0001.html` | Retain shipped record; Reception return. |
| `observations/OBS-0002.html` | Retain shipped record; Reception and External Reference / 00. |
| `observations/OBS-0003.html` | Retain shipped record; Reception and External Reference / 00. |
| `observations/OBS-0004.html` | Retain shipped record; Reception and External Reference / 00. |
| `observations/OBS-0005.html` | Retain shipped record; Reception and External Reference / 00. |
| `observations/OBS-0006.html` | Retain shipped record; Reception and External Reference / 00. |
| `observations/OBS-0007.html` | Retain shipped record; Reception, External Reference / 00, and cited external research sources. |
| `observations/OBS-0008.html` | Retain shipped record; Reception return. |
| `observations/OBS-0009.html` | Retain shipped record; Reception return. |
| `observations/OBS-0010.html` | Retain shipped record; Reception return. |
| `observations/OBS-0011.html` | Retain shipped record; Reception return. |
| `observations/OBS-0012.html` | Retain shipped record; Reception return. |
| `observations/OBS-0013.html` | Retain shipped record; Reception return. |
| `reassurance/PR-0001.html` | Retain the separate Public Reassurance record; links to Reception and OBS-0004. HTML-only editorial disposition: remove the sentence pointing visitors to repository material; keep the Markdown source report and existing record unchanged. |

## B-00 service routes

| Route | Disposition and destinations |
| --- | --- |
| `custodial/closet.html` | Retain the existing B-00 service-access experience. Its keyboard-focusable door link points to `shift-notes.html`; the visible return link points to `index.html#reception`. |
| `custodial/shift-notes.html` | Retain within the existing B-00 experience. Its contents are intentionally not reproduced or summarized here; the route test asserts eight entries and links back to the service corridor and Reception. |

This audit records current source destinations and visible states only. It does not claim browser, assistive-technology, physical-device, or file-download verification.
