# LIMEN — Cortex Brand Rollout and Institutional Reaction

**Handoff approved for implementation planning, 13 December 2026.** Work only in `Geeboh/LIMEN`. This handoff is NOT evidence that a site-wide rollout has happened.

## Initial read and work safety
Read `AGENTS.md`, `PROJECT_STATE.md`, `README.md`, `ROADMAP.md`, `docs/INSTITUTIONAL-STYLE.md`, `docs/RELEASE-OBSERVATORY.md`, and `docs/OFFICE-OF-PUBLIC-REASSURANCE.md`. Inspect the current worktree and concurrent running tasks first. Do not stomp in-progress work; sequence small safe commits, retain existing experimental behavior, and run existing validation/tests. Preserve scientifically honest evidence and user safety. Do not change other projects.

## What was approved
The owner's approved visual reference is the most recent *brand standards board* showing the impossible corridor/threshold with a peak on the **top of the right-hand green wall**, a **very subtle, slow tonal blend along the diagonal receding beam into the near pale frame**, and the original layered green-grey interior corridor shading. Preserve the distant lit door and floor-depth steps. **Two-tone signage still keeps the original depth/shading.** A limited palette is not permission to flatten the effect.

The owner explicitly approved this design; some existing repository wording still says "visual acceptance pending" and needs updating. However the editable SVG `app/assets/limen-impossible-threshold.svg` was assembled as a candidate and has not been verified pixel-identical to the approved design image. Compare and refine it. Avoid inventing another shape, independently redrawing miniatures, or treating an image-generation mockup as an exact master source.

Core principles, binding for every part of LIMEN:
> Institutional credibility. One impossible detail. The unease comes from discovering the discrepancy, not being told about it.
> LIMEN never presents the impossible as extraordinary. It presents the ordinary as requiring extensive procedural oversight.

Real safety warnings, consent and scientific evidence remain explicit and accurate; omitted *in-world* instructions may be a joke about scientist assumptions but never endanger visitors.

## Build targets, in order
1. Establish the final editable vector master, full-color/light/dark/shaded-two-tone variants, brand palette and typographic tokens. Keep the bold, widely tracked LIMEN wordmark. Use the same asset in every department logo, favicon, nav, mark and signage. Record a transparent fidelity comparison and necessary small-size optical adjustments.
2. Refresh `app/brand-standards.html` to show the **approved** master and its true usage variants rather than unapproved candidate language. Retain the exact user-approved primary text and slogans.
3. Update the reception **selectively**: preserve the original reception room image, furniture, lighting, signage, welcome sign, geometry and text. Change only obsolete branding. Do not substitute a visually reimagined room. Prevent heading overlays obscuring the desk's illuminated welcome sign on mobile and desktop.
4. Develop individual website-ready, responsive facility section images for Research, Experiments, Calibration and Archives, consistent with the original reception. Earlier composed concept boards are mood references, NOT finished separable assets. Use restrained crossfades on scroll or navigation jumps, not scroll-jacking; reduced-motion fallback, no flashing; lazy-load lower scenes; ensure adequate contrast, semantic anchors, and keyboard usability. Preserve offline-first operation.
5. Keep `EXTERNAL REFERENCE / 00` a discreet footer link to the plain-language reality-based page; main facility pages stay in character. Keep scientific/safety caveats adjacent to actual experiments.
6. **Custodial Easter egg:** `B-00 / SERVICE ACCESS` -> `app/custodial/closet.html` -> clickable slightly ajar door -> `app/custodial/shift-notes.html`. The user LOVES the existing shift-note content, original dry janitor voice and delightfully slight skew/drift effect as one scrolls; do not rewrite the blog or remove its character. The old cartoonish 90s Flash-like closet is REJECTED; the current detailed SVG service corridor is an interim attempt, not the final approved art. Make the access environment photorealistic, grounded, architectural, atmospherically consistent with Reception. Accessible clickable door, mobile, no glitches/cheap animations. Preserve Easter egg discoverability without primary nav placement.
7. Update `docs/INSTITUTIONAL-STYLE.md`, `AGENTS.md`, relevant docs, status and tests with the approved canon so future runs inherit it.

### Department scene references available in the repository

The original source boards for build target 4 are now available under [`docs/branding/references/department-scenes/`](../docs/branding/references/department-scenes/README.md):

- [`reception-and-section-banners.png`](../docs/branding/references/department-scenes/reception-and-section-banners.png) — original **LIMEN Reception and Section Banners.png**.
- [`lobby-and-department-banners.png`](../docs/branding/references/department-scenes/lobby-and-department-banners.png) — original **LIMEN Lobby and Department Banners.png**.

Both are unchanged 1672 × 941 composite concept boards. Use them as visual references for the four separate responsive department scenes; preserve the canonical logo and approved Reception/custodial assets. Reference availability is not evidence that the department images or transitions have been implemented.

## The required institutional response: SCIENTISTS HAVE SOMETHING TO SAY
The branding rollout merits a fresh numbered `OBS-####` **LIMEN Research Dispatch**, with matching Markdown under `reports/observations/` and HTML under `app/observations/`. Follow `docs/RELEASE-OBSERVATORY.md` and determine the next number from actual files: do not assume OBS-0005 or create a duplicate. The Research scientists are uncontainably delighted by the standardized entrance geometry, formally approved icon, document markings and systematic signs. They believe all doors should adopt a reproducible geometric standard; they have not considered the possibility that the entrances now lead somewhere they weren't previously connected to. They are wondrous, playfully confident, **and rigorously ethical and factual about what software/art changed**.

Suggested original announcement spark (adapt freely):
> WE'VE STANDARDISED THE ENTRANCE! After extensive review, Research can confirm that the new insignia depicts a doorway. Whether it is also an exit is being referred to the relevant discipline. We have not yet established which discipline that is. THE APPLICATIONS ARE MAGNIFICENT.

A **separate Department of Public Reassurance** notice `PR-####` may respond *after* the Research Dispatch has actually been published; it should be a distinct author and document, not an alternating voice in OBS, and should not imply it has already responded before a notice exists. It can object to the geometric standard's implied architectural promises and the fact that a signage update apparently requires remeasuring entire corridors. If there is no separate PR notice yet, the shared Changelog records `Awaiting Public Reassurance`, not a fictional completed response.

**The janitor gets stuck with the mess, as usual.** After the rollout, consider ONE short appended personal shift note—never overwrite the eight existing ones—in which he has to peel the old logos off every door, collect adhesive residue, replace bins of sign backing, pick up discarded vinyl and figure out which service cupboards have moved because someone standardized the entrances. He's not impressed by brand research; all he sees is twice as many signs and nobody approving a new scraper blade. He must remain an independent, unofficial voice and does not narrate the scientific publication or claim fabricated real events. Suggested original line:
> They changed every door sign in the building. Same doors, they said. Took me two hours to find the mop cupboard. Found the old mop cupboard right where I left it, but it now belongs to Calibration. Nobody authorized another mop.

These are fictional institutional voices, not evidence of real architecture or scientific effects. The verifiable Evidence Docket lists exact changes, test commands, results, commit IDs, and explicit unverified items. No fabricated evidence, timestamps, browser results or deployments.

## Delivery and checks
Run `python3 tools/validate.py` and `python3 -m unittest discover -s tests -v`; add focused markup/link/asset tests. Test actual browser rendering if available, report when it isn't. Verify viewport scaling, accessibility, source paths, image sizes, motion reduction, and GitHub Pages base path. Retain auditability and clear rollback. Provide a concise change inventory, links to committed files and actual verified outcomes.

**Rollout is complete only when the logo fidelity, reception preservation, departmental images, custodial replacement, tests and a truthful published OBS are checked; do not label the whole rollout done early.**
