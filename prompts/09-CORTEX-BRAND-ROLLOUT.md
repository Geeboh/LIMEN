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

## Conditional editorial response — not a publication order

This handoff is not evidence that rollout happened and does not by itself authorize code changes or publication. If a separately authorized rollout produces verified changes, Research may prepare an OBS record from the actual diff, evidence, tests run, and limitations. Do not invent an event, result, date, or next record ID. Follow `docs/RELEASE-OBSERVATORY.md` and `docs/EDITORIAL-CONTINUITY.md`.

**Staff rehearsal — editorial exercise only, not history or visitor copy:** the former “standardised entrance” spark may be used only to discuss voice. Never present it as an announcement or evidence that a rollout occurred.

A separate PR may respond after an actual OBS publication, in its own record and voice. It is not automatic. **Awaiting Public Reassurance** means no PR record exists; it does not promise delayed work. Keep the facts and limits complete in any actual Evidence Docket.

The custodial notes are an existing visitor artifact of eight manually authored entries. Do not append or rewrite a note as part of this rollout. Their in-world “Not for distribution” wording does not make them private source material. Any future note requires separate authorization and must not invent research outcomes or dates.

**PARALLAX Tranche 03 (PX-T03) remains on hold.** This brand handoff cannot reopen, expand, qualify, or publish it. Do not create an OBS, PR, or activity item to narrate the hold.

## Delivery and checks
Run `python3 tools/validate.py` and `python3 -m unittest discover -s tests -v`; add focused markup/link/asset tests. Test actual browser rendering if available, report when it isn't. Verify viewport scaling, accessibility, source paths, image sizes, motion reduction, and GitHub Pages base path. Retain auditability and clear rollback. Provide a concise change inventory, links to committed files and actual verified outcomes.

**Rollout completion depends on actual design and qualification criteria, not publication.** Verify logo fidelity, reception preservation, departmental assets, custodial replacement, tests, and limitations. A published OBS is not a completion gate; if a separately authorized OBS exists, verify its accuracy. Do not claim publication without actual release evidence.
