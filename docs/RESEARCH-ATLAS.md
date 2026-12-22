# Perceptual Atlas — Catalogue of Registered Discrepancies

**Records Office / Research Division / Index P**  
**Current version:** 0.1 (seed). **Coverage:** 149 candidate phenomena; **35** have an initially checked linked source; **114** are in the review queue.

## Why the atlas exists

There is no single accepted, exhaustive inventory of illusions, cognitive biases, hallucination-like misperceptions, perception–action conflicts, or neural inference effects. Many labels overlap, name different experiments on one mechanism, or describe disputed interpretations. Claiming to have catalogued every known phenomenon would be false. Our first deliverable is a **systematically expandable index with honest source status**.

The foundation must cover more than entertainment: auditory, visual, spatial, temporal, tactile, vestibular, speech, body ownership, action, attention, memory and decision processes; also apparently normal constructive processes such as grouping and completion.

## Organization

`atlas/phenomena.json` is the **canonical machine-readable index**. `atlas/bibliography.json` is the source registry. The portal's `app/assets/atlas-seed.js` is derived from the canonical JSON by `tools/sync_atlas.py` so file:// works offline. Never edit the JS index directly.

Every record has:

- Stable `P-####` ID, slug, descriptive name and domain.
- Proposed mechanism *hypothesis*, not a certified neural mechanism.
- Priority P0/P1/P2 for LIMEN's programme (not scientific significance).
- Evidence status and source IDs.
- Demo status, safety-review requirement and verification note.
- Future fields: stimuli, protocol variants, expected outcome, failures, access requirements, threshold/aftereffect character, risks, confounds, replicability, competing explanations, dates and tags.

### Evidence status progression

| Status | What it actually means |
| --- | --- |
| `review_queue` | Phenomenon/name is a lead; no primary study yet checked for this entry. |
| `abstract_checked` | The linked bibliographic record/abstract was consulted. Specific replication parameters may not be available. |
| `full_text_checked` | Relevant method/results/limitations independently read, coded and recorded. |
| `independently_replicated` | LIMEN has documented a controlled, reproducible outcome in an actual tested setup, with limitations. |
| `controversial` | Disputed, conflicting, or failing replications; never quietly hide this. |
| `not_supported` | Attempt did not support proposed effect under specified conditions. Preserve it. |

**Important:** `abstract_checked` does not mean the phenomenon is universally replicated or that the demo implements the original procedure. Evidence validity and implementation validity are separate.

### Candidate review queue

`atlas/bibliography.json` may hold a `candidate_review_queue` for screened leads. Each entry records a candidate ID, source URL, access level, methods/apparatus, sample, controls, limits, conflicting-evidence status and rights. Mark unavailable details explicitly as `unverified`, `not reviewed` or `not applicable`; do not infer them from an abstract.

`access` distinguishes metadata/abstract, full-text methods, and blocked or failed retrieval, including the route and error when known. Access does not grant reuse rights; state the source license only when verified and otherwise mark rights unverified. Queue entries are triage notes, not bibliography source allocations or evidence promotion. They do not change an atlas phenomenon's `evidence_status`.

## Research workflow (M1)

1. Discover term + original literature using PubMed, Crossref, Semantic Scholar, journal sites and trustworthy reviews.
2. Deduplicate synonyms, avoid making every popular image variant a new independent mechanism.
3. Confirm primary author/year/DOI, stimuli, apparatus, sample, comparison, effect size or descriptive outcomes, confounds, exclusions and limitations.
4. Add references to bibliography with stable IDs and direct URLs. **Do not invent DOI values.**
5. Record named phenomenon in atlas with source IDs; promote evidence status only at the relevant level.
6. Identify a feasible *browser experiment candidate*, or mark hardware/ethics limitations.
7. Review ethical, physiological, accessibility and misinterpretation risks before implementation.
8. Track uncertainty: small study, mixed findings, failed replication, theory disputed, unknown generalization.
9. Link to an observed LIMEN experiment only after the actual trials exist.

### Coverage checklist

- [ ] Auditory pitch and binaural interaction
- [ ] Speech and language organization
- [ ] Visual contrast, completion and depth
- [ ] Visual motion and multistability
- [ ] Audio–visual / visual–tactile binding
- [ ] Temporal order, synchrony, aftereffects
- [ ] Body ownership and self-location
- [ ] Touch, temperature, proprioception
- [ ] Vestibular and navigation cues
- [ ] Motor prediction and perturbed feedback
- [ ] Attention, unconscious filtering and awareness
- [ ] Memory/source confusions and associative interpretation
- [ ] Nonhuman and atypical sensory systems (future: separate evidence track)
- [ ] Accessibility and sensory differences
- [ ] Reliable null results and confounds

## Retrieval priorities and scientific caution

For the first phase, focus on source-checked PHONOMA phenomena, missing fundamental, phonemic restoration, audiovisual localization, speech-to-song, aftereffects, sensorimotor feedback and illusory contours. Expand the rest in batches of 10–15 reviewed entries. The existing 18 bibliography links are anchors, not sufficient evidence for all 149 candidates.

A subjective report can demonstrate the participant's experience, but not directly establish underlying neural activity. Any assertion that a recorded source contains *nothing* of an observed percept must be carefully defined: physical cues can encode relationships without a conventional representation of the complete object.

**Researcher advisory:** The atlas is not a list of weaknesses to exploit against people. It is a set of phenomena to study with informed, voluntary participation.
