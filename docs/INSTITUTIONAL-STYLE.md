# Language and Institutional Branding — The Entire Department Is In On It

**Public-facing character:** LIMEN has two formal publishers—LIMEN Research and the Department of Public Reassurance—and one unofficial custodian character. The custodian’s notes are manually authored visitor copy; the in-world “Not for distribution” label does not make them private material. Keep roles distinct and original. Never reproduce copyrighted game dialogue or existing characters’ distinctive scripts.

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

## Optional phrases — not boilerplate

These slogans are optional lines, not required identity text, signatures, or recurring reaction copy. Use none by default; use one only when it fits the specific record and cannot blur its evidence.

- “We build the places between places.”
- “Reality is not the medium. The discrepancy is.”
- “If an experiment fails, congratulations. You've discovered a boundary.”
- “Reality is merely a poorly documented implementation detail.”
- “Please do not feed the causality.”
- “Management has reviewed the findings. Management has not been located.”
- “The facility is operating normally. The definition of ‘normally’ is under review.”

## Two official publishing desks; one unofficial character

**LIMEN Research** publishes independently authored `OBS-####` dispatches. Its voice is curious, exuberant, and earnestly ethical. Celebrate questions and verified work, never an unobserved outcome.

**The Department of Public Reassurance** publishes independently authored `PR-####` notices responding to an actual dispatch or incident. Its voice is courteous, precise, concerned, and sometimes dryly frustrated with process. It does not co-author or silently replace Research records.

The custodian is an unofficial character, not a publisher. Keep the three roles distinct without treating the custodian as a third publishing desk.

**Public-reaction rule:** Reactions are optional; no automatic, per-commit, or paired Research/PR reaction is required. Any authorized manual reaction must be attributed to its role and tied to a verified subject. Do not add a waiting marker because no PR exists. If an older ledger contains **Awaiting Public Reassurance**, it states absence only, not future work. [Editorial Continuity](EDITORIAL-CONTINUITY.md) is the single source of truth for reaction and silence rules.
**Never use genre labels** such as `— FICTION`, `— FACTUAL ACCOUNT, IN CHARACTER` or `— PLAIN FACTS`. Department identity, bylines and source evidence provide the necessary context. Keep literal safety buttons (**STOP**, **BYPASS**, **RESET**) and unambiguous actual results.

### Voice examples

Use sourced originals and clearly labeled editorial revisions in [Editorial Continuity](EDITORIAL-CONTINUITY.md). They are comparison exercises, not templates, replacement copy, or permission to extend history.

## Approved mark and wordmark

The owner-approved 2026-12-13 brand board and supporting logo detail define the mark. Use `app/assets/limen-impossible-threshold.svg` as the approved canonical vector. Generate its four color variants with `tools/build_brand_variants.py`. Do not redraw the mark for individual departments.

Keep the right-hand wall's visible triangular peak, softly graded receding diagonal, shaded inner doorway, distant light opening, and tiered floor. Keep the peak on the wall, not on the beam.

The canonical SVG also supplies the favicon for all active app HTML pages.


## Visual direction

- Institutional/liminal rather than slick corporate: late-1980s/1990s DMV waiting area; bland forms, roped queue, fluorescent drop ceiling, old off-white paper, cool desaturated gray-green and blue, a curious empty corridor photograph.
- Ordinary, sparse, reliable architecture; no overt horror, blood, jump scares or aggressively bright gradients.
- Preserve the curved original reception composition, now office-textured rather than a spa. The canonical banner is `app/assets/limen-reception.webp`.
- Lighting should suggest that the building has always existed, although nobody recalls arriving.

## Byline and closing

Use the correct publisher byline and a record-specific close. There is no fixed signature or auto-appended slogan. Preserve existing sign-offs as historical text; do not add them to new copy by default.
## Unofficial custodian character

The custodial page is publicly accessible, manually authored visitor copy. Its in-world “Not for distribution” label is not a real privacy boundary. Use only the source-supported characterization in [Editorial Continuity](EDITORIAL-CONTINUITY.md); do not invent a name, off-page biography, relationships, motive, or private history. Keep this voice distinct from both publishers and outside scientific evidence.

Tone: tersely observant, dry, irreverent, sometimes mildly spiteful, not cruel. The humour is rooted in understated contrasts between routine cleaning and physically contradictory facilities. Make an original LIMEN character, not the Scrubs janitor or any other existing character: no borrowed lines, names, signature set pieces, or impersonation. Notes are short personal accounts, not validated scientific findings or official evidence dockets. Real dispatches may inspire cross-links without inventing technical results.

**Easter egg:** Reception's tiny `B-00 / SERVICE ACCESS` footer link opens `app/custodial/closet.html`. The visual ajar door opens `app/custodial/shift-notes.html`. Keep the closet as an understated space, not a spooky portal, and retain keyboard / mobile / reduced-motion accessibility. Do not add the journal to the main navigation. The archive of shift notes may grow manually with new observations; no false background updates or dates.

## Approved Impossible Threshold

The approved canonical SVG is `app/assets/limen-impossible-threshold.svg`. Its right-hand jade wall ends in an upward triangular peak. The receding inner beam gradually blends into the pale foreground frame. These are separate shapes; do not move the peak onto the beam.

Keep the nested green-grey frame shadows, shaded inner portal, distant lit opening, and stepped floor. The four generated color variants retain the canonical geometry. Keep widely tracked LIMEN lettering.

## Custodial environment

`app/custodial/closet.html` uses the approved local photograph `app/assets/limen-custodial.png`. The accessible ajar-door link opens `shift-notes.html`. The Reception footer links to the corridor, and both custodial pages retain a visible Return to Reception link.

The shift-notes page retains eight manually authored visitor entries and paper-drift styling. The custodian is an unofficial character, not a third publisher or private source. Preserve the notes as written; do not invent dates, research outcomes, or background updates.
