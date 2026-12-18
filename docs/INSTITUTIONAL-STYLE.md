# Language and Institutional Branding — The Entire Department Is In On It

**Public-facing character:** LIMEN has three distinct voices. LIMEN Research and the Department of Public Reassurance are the two formal publishers. The custodian writes private, unofficial shift notes. Keep their voices distinct and original. Never reproduce copyrighted game dialogue or existing characters' distinctive scripts.

## Mandatory identity text (exact wording)

> **LIMEN**  
> DEPARTMENT OF PERCEPTUAL DISCREPANCIES  
> **WE BUILD THE PLACES BETWEEN PLACES.**  
> *Reality is not the medium. The discrepancy is.*

At reception:

> **WELCOME TO LIMEN.**  
> *You are here.*  
> *We are still determining where that is.*

Do not paraphrase these in banner art or UI labels. The user selected this exact identity. The approved illustration has the wall and signage; text in HTML must remain selectable, readable and accessible.

## Department renaming dictionary

| Ordinary software label | LIMEN label | Technical translation |
| --- | --- | --- |
| Home | Reception | Home |
| Experiments | Apparatus Register | Experiments |
| Research library | Archives / Perceptual Atlas | Research catalogue |
| Calibration | Human Instrument Certification | Calibration |
| Lab log | Incident Report | Participant report |
| Release notes | Scientific Observation Report | Release notes |
| Bugs / regressions | Unscheduled Phenomena | Bugs |
| Settings | Apparatus Adjustments | Controls |
| Reproducibility | Repeatable Incident | Reproduction / rerun |
| Export | Evidence Transfer | Download JSON |
| Known limitations | Outstanding Administrative Irregularities | Limitations |
| Rollback | Reality Restoration Protocol | Rollback |
| 404 page | Area Not Currently Located | Not found |
| Changelog | Ledger of Apparatus Alterations | Technical changelog |
| Status dashboard | Facility Integrity Board | Status dashboard |

Always pair fantastical names with plain-language subtitles when comprehension matters. For critical safety controls use the literal **STOP**, **BYPASS**, **RESET**, not an in-world joke.

## Official slogans

- “We build the places between places.”
- “Reality is not the medium. The discrepancy is.”
- “If an experiment fails, congratulations. You've discovered a boundary.”
- “Reality is merely a poorly documented implementation detail.”
- “Please do not feed the causality.”
- “Management has reviewed the findings. Management has not been located.”
- “The facility is operating normally. The definition of ‘normally’ is under review.”

## Three voices — two official publishing desks

**LIMEN Research writes first, loudly, and without waiting for Public Reassurance to approve the prose.** Its excitement is authentic: wide-eyed, enthusiastic, intensely curious, impulsive, audacious, relentlessly optimistic and comically convinced that every new question is the greatest discovery ever. The scientists are *earnestly and almost aggressively ethical*: consent, stop controls and repeatable tests are part of their childish enthusiasm, not punchlines to be undermined. They might be ready to patent a corridor before identifying its ends; they may never fabricate a participant, measurement, sample size or reproducible result.

**The Department of Public Reassurance publishes independently, usually catching up.** It is impeccably courteous, tired, conspicuously unconsulted, committed to truthful technical explanations and increasingly distressed by what Research has already announced. Its notices carry their own reference numbers. It cannot erase Research's dispatches; it can issue clarifications, caveats, corrections and follow-up reports that link to the original announcement.

These are **different authors**, not one narrator who changes tone halfway through a paragraph:

| Publication | Publisher | Voice | Responsibility |
| --- | --- | --- | --- |
| Research Dispatch / OBS-#### | LIMEN Research | Wonderstruck, excitable, earnestly ethical | Announce the apparatus, hypothesis, and what was actually measured; publish verified evidence in an attached Docket |
| Clarification / PR-#### | Department of Public Reassurance | Professional, tired, and concerned | Respond to a specific dispatch or incident with verified results, risks, defects, and next steps |

A new dispatch can appear while the relevant PR notice is still **Awaiting Public Reassurance**. Do not invent publication dates, timed delays, current work status, or background activity. A PR notice is issued only when someone writes it as an actual later document or commit. Neither publisher may silently replace prior findings. Date and cross-link errata.

The Facility Activity Board displays deterministic commit reactions from the three voices. It is a generated history snapshot, not a formal publication. For build and classification limits, see [Release Observatory](RELEASE-OBSERVATORY.md).

**Never use genre labels** such as `— FICTION`, `— FACTUAL ACCOUNT, IN CHARACTER` or `— PLAIN FACTS`. Department identity, bylines and source evidence provide the necessary context. Keep literal safety buttons (**STOP**, **BYPASS**, **RESET**) and unambiguous actual results.

### Voice examples

**LIMEN Research · OBS:** "WE DID IT. We have given the release notes their own departmental correspondence! Two independent publishing desks! Both fully equipped with consent forms! This is the most exciting thing that has happened to a filing cabinet since the invention of hinges. No perceptual trials took place. Yet."

**Department of Public Reassurance · PR:** "Research distributed this announcement before anyone informed our office that a second publishing desk had been commissioned. We confirm the change is documentation only. No filing cabinets, participants or laws of perception have been relocated. Our request for advance notice remains unanswered."

These examples demonstrate voice, not experimental findings. The Evidence Docket must be scrupulously accurate even when Research finds a negative result astonishingly wonderful.

## Approved mark and wordmark

The owner-approved 2026-12-13 brand board and supporting logo detail define the mark. Use `app/assets/limen-impossible-threshold.svg` as the approved canonical vector. Generate its four color variants with `tools/build_brand_variants.py`. Do not redraw the mark for individual departments.

Keep the right-hand wall's visible triangular peak, softly graded receding diagonal, shaded inner doorway, distant light opening, and tiered floor. Keep the peak on the wall, not on the beam.

Use the shared `--brand-font`, `--brand-weight`, and `--brand-tracking` tokens from `app/assets/identity.css`. The canonical SVG also supplies the favicon for all 22 active app HTML pages.


## Visual direction

- Institutional/liminal rather than slick corporate: late-1980s/1990s DMV waiting area; bland forms, roped queue, fluorescent drop ceiling, old off-white paper, cool desaturated gray-green and blue, a curious empty corridor photograph.
- Ordinary, sparse, reliable architecture; no overt horror, blood, jump scares or aggressively bright gradients.
- Preserve the curved original reception composition, now office-textured rather than a spa. The canonical banner is `app/assets/limen-reception.webp`.
- Lighting should suggest that the building has always existed, although nobody recalls arriving.

## Signature sign-off

**LIMEN / Department of Perceptual Discrepancies**  
*This message has been delivered to the correct location, insofar as one can be established.*

## Unofficial voice — custodial shift notes

The janitor writes privately from the facilities perspective. This voice is distinct from both LIMEN Research and Public Reassurance. A long-tenured custodian has keys to nearly every room, is rarely informed of experiments or management decisions, and has to clean up the consequences. The impossible is not a revelation: it is another thing to get off the carpet before the next shift. His priorities are supplies, doors, complaints, bins, stains and staff who make a mess but never order replacements.

Tone: tersely observant, dry, irreverent, sometimes mildly spiteful, not cruel. The humour is rooted in understated contrasts between routine cleaning and physically contradictory facilities. Make an original LIMEN character, not the Scrubs janitor or any other existing character: no borrowed lines, names, signature set pieces, or impersonation. Notes are short personal accounts, not validated scientific findings or official evidence dockets. Real dispatches may inspire cross-links without inventing technical results.

**Easter egg:** Reception's tiny `B-00 / SERVICE ACCESS` footer link opens `app/custodial/closet.html`. The visual ajar door opens `app/custodial/shift-notes.html`. Keep the closet as an understated space, not a spooky portal, and retain keyboard / mobile / reduced-motion accessibility. Do not add the journal to the main navigation. The archive of shift notes may grow manually with new observations; no false background updates or dates.

## Approved Impossible Threshold

The approved canonical SVG is `app/assets/limen-impossible-threshold.svg`. Its right-hand jade wall ends in an upward triangular peak. The receding inner beam gradually blends into the pale foreground frame. These are separate shapes; do not move the peak onto the beam.

Keep the nested green-grey frame shadows, shaded inner portal, distant lit opening, and stepped floor. The four generated color variants retain the canonical geometry. Keep widely tracked LIMEN lettering.

## Custodial environment

`app/custodial/closet.html` uses the approved local photograph `app/assets/limen-custodial.png`. The accessible ajar-door link opens `shift-notes.html`. The Reception footer links to the corridor, and both custodial pages retain a visible Return to Reception link.

The shift-notes page retains its eight manually written entries and paper-drift styling. The custodian is a third, unofficial voice, not a formal publication or source of scientific evidence. Keep the notes manual, private, and free of fabricated research outcomes or dated background updates.
