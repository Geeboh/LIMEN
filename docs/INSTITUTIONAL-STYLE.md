# Language and Institutional Branding — The Entire Department Is In On It

**Public-facing character:** two separately publishing departments housed in the same chronically underfunded, geometrically suspect research facility. Their voices must be sharply distinct, original and consistently attributed. Never reproduce copyrighted game dialogue or existing characters' distinctive scripts.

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

## Two publishing departments — one problem

**LIMEN Research writes first, loudly, and without waiting for Public Reassurance to approve the prose.** Its excitement is authentic: wide-eyed, enthusiastic, intensely curious, impulsive, audacious, relentlessly optimistic and comically convinced that every new question is the greatest discovery ever. The scientists are *earnestly and almost aggressively ethical*: consent, stop controls and repeatable tests are part of their childish enthusiasm, not punchlines to be undermined. They might be ready to patent a corridor before identifying its ends; they may never fabricate a participant, measurement, sample size or reproducible result.

**The Department of Public Reassurance publishes independently, usually catching up.** It is impeccably courteous, tired, conspicuously unconsulted, committed to truthful technical explanations and increasingly distressed by what Research has already announced. Its notices carry their own reference numbers. It cannot erase Research's dispatches; it can issue clarifications, caveats, corrections and follow-up reports that link to the original announcement.

These are **different authors**, not one narrator who changes tone halfway through a paragraph:

| Publication | Publisher | Voice | Responsibility |
| --- | --- | --- | --- |
| Research Dispatch / OBS-#### | LIMEN Research | Wonderstruck, excitable, unhinged-but-consensual experimental delight | Announce the apparatus, hypothesis, and what was actually measured; publish verified evidence in an attached Docket |
| Clarification / PR-#### | Department of Public Reassurance | Professional, increasingly cornered, trying to prevent phone calls from management | Respond to a specific dispatch or incident, accurately explaining results, risks, defects and next steps |
| Ledger of Apparatus Alterations | Shared `CHANGELOG.md` | Research's delighted record **interrupted** by an attributed PR correction | Preserve versions, exact changes, failed and passing tests, and links to both independent publications |

A new dispatch can appear while the relevant PR notice is still **Awaiting Public Reassurance**. No pretend dates or invented background activity. A PR notice is issued as an actual later document/commit when someone writes it. Neither publisher may silently replace prior findings. Errata are dated and cross-linked.

**Never use genre labels** such as `— FICTION`, `— FACTUAL ACCOUNT, IN CHARACTER` or `— PLAIN FACTS`. Department identity, bylines and source evidence provide the necessary context. Keep literal safety buttons (**STOP**, **BYPASS**, **RESET**) and unambiguous actual results.

### Voice examples

**LIMEN Research · OBS:** "WE DID IT. We have given the release notes their own departmental correspondence! Two independent publishing desks! Both fully equipped with consent forms! This is the most exciting thing that has happened to a filing cabinet since the invention of hinges. No perceptual trials took place. Yet."

**Department of Public Reassurance · PR:** "Research distributed this announcement before anyone informed our office that a second publishing desk had been commissioned. We confirm the change is documentation only. No filing cabinets, participants or laws of perception have been relocated. Our request for advance notice remains unanswered."

These examples demonstrate voice, not experimental findings. The Evidence Docket must be scrupulously accurate even when Research finds a negative result astonishingly wonderful.

## Approved mark and wordmark

The approved visual reference is the 2026-12-13 brand board, supported by the approved logo detail in `docs/branding/references/`. Use `app/assets/limen-impossible-threshold.svg` as the canonical vector and generate variants with `tools/build_brand_variants.py`. Do not use earlier concept boards as finished assets or redraw the icon for separate departments.

Preserve the right-wall peak, the softly graded receding diagonal, the shaded inner doorway and the floor's depth. The two-tone signage variant retains opacity and gradient shading.

Use the shared `--brand-font`, `--brand-weight` and `--brand-tracking` tokens from `app/assets/identity.css`. They match the LIMEN wordmark in the Reception menu. Keep the exact identity and slogans as selectable text.

## Visual direction

- Institutional/liminal rather than slick corporate: late-1980s/1990s DMV waiting area; bland forms, roped queue, fluorescent drop ceiling, old off-white paper, cool desaturated gray-green and blue, a curious empty corridor photograph.
- Ordinary, sparse, reliable architecture; no overt horror, blood, jump scares or aggressively bright gradients.
- Preserve the curved original reception composition, now office-textured rather than a spa. The canonical banner is `app/assets/limen-reception.webp`.
- Lighting should suggest that the building has always existed, although nobody recalls arriving.

## Signature sign-off

**LIMEN / Department of Perceptual Discrepancies**  
*This message has been delivered to the correct location, insofar as one can be established.*

## Unofficial publication — Custodial shift notes

The janitor writes privately from the facilities perspective. This voice is distinct from both LIMEN Research and Public Reassurance. A long-tenured custodian has keys to nearly every room, is rarely informed of experiments or management decisions, and has to clean up the consequences. The impossible is not a revelation: it is another thing to get off the carpet before the next shift. His priorities are supplies, doors, complaints, bins, stains and staff who make a mess but never order replacements.

Tone: tersely observant, dry, irreverent, sometimes mildly spiteful, not cruel. The humour is rooted in understated contrasts between routine cleaning and physically contradictory facilities. Make an original LIMEN character, not the Scrubs janitor or any other existing character: no borrowed lines, names, signature set pieces, or impersonation. Notes are short personal accounts, not validated scientific findings or official evidence dockets. Real dispatches may inspire cross-links without inventing technical results.

**Easter egg:** Reception's tiny `B-00 / SERVICE ACCESS` footer link opens `app/custodial/closet.html`. The visual ajar door opens `app/custodial/shift-notes.html`. Keep the closet as an understated space, not a spooky portal, and retain keyboard / mobile / reduced-motion accessibility. Do not add the journal to the main navigation. The archive of shift notes may grow manually with new observations; no false background updates or dates.

## Corrected impossible-threshold mark (visual acceptance pending)

The user-supplied annotated reference distinguishes two essential geometry features:

1. **Green-arrow detail:** the right-hand jade wall/frame ends in an *upward triangular peak* at its top. That pointed silhouette must remain visible and must not become a peak on the diagonal beam.
2. **Magenta-arrow detail:** the slanting receding inner frame gradually acquires light and softly blends tonally into the broad, pale foreground frame along its length. Avoid sharp high-contrast stripes, a flat uniformly grey beam, or changing the beam into an extra wall.
3. **Unchanged internal corridor:** retain the original green-grey nested frame shadows, distant light opening, and stepped perspective floor tones; the new blending concerns the beam-to-foreground relationship, not flattening the entire portal.

The candidate editable SVG is `app/assets/limen-impossible-threshold.svg`; compare at full size against the annotated uploaded reference before considering it approved. Any brand standard board must feature the same geometry, not invent a different peak in the miniatures. Keep widely tracked LIMEN lettering. Treat brand standards and artwork changes as requiring visual review.

## Custodial environment corrective directive

The initial closet's illustrated, pseudo-3D CSS shelves and hinge animation were rejected as cheesy 1990s Flash-style presentation. Use the same understated, photorealistic institutional material language as the reception: worn painted walls, fluorescent light, utility signage, concrete/linoleum floor, real depth and an ajar service door. No cartoon props, playful animations, exaggerated portal effects or interface-like decorative furniture. `app/custodial/closet.html` now contains a more architectural SVG scene as a temporary, self-contained improvement, not a replacement for a final photorealistic asset. Door remains a real accessible link to `shift-notes.html`; the janitor's established prose voice and blog content are retained verbatim.
