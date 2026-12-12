# Experiment Standard — Objective/Subjective Evidence Firewall

**Protocol requirement EXP-001** — A proposed experience is not an observation, and an observation is not automatically evidence for the proposed mechanism.

## Study record must include

- `experiment_id`, version, scientific title, fictional in-world title, author, evidence state.
- Hypothesis, competing explanations, original study/source IDs, exact inclusion/exclusion conditions.
- Generator / model version, seed, sample rate, audio channels, display refresh where relevant, exact settings, output measurement methods.
- Consent, risk, controls, participant instructions, trial order, masking and cue randomization.
- Predeclared measures (recognition accuracy, response time, confidence, stability, apparent position, or user-defined sensation) and confidence/uncertainty handling.
- Results separated into **physical signals**, **participant reports**, **derived analysis**, **limitations**.
- Negative outcomes and apparatus failures retained, with provenance and timestamps.

## Mandatory control families (when applicable)

| Control | Answers |
| --- | --- |
| Left-only / right-only / duplicated ear | Does the intended stimulus depend on true interaural differences? |
| Same sound, normal vs altered contextual instructions | Does suggestion/prompting shift the report? |
| A, B, C and pairwise ablations | Is a claimed emergent experience actually due to a combination? |
| Reversed order / ascending vs descending sweep | Is there hysteresis/history dependence? |
| Familiar vs previously unseen target words | Is the listener recognizing new information or repeating an answer they learned? |
| Sham or randomized neutral trials | How frequent are false positives or spontaneous associations? |
| Physical parameter measurement / rendering capture | Was the purported stimulus actually generated? |

## Response collection guidance

Provide “none”, “unclear”, “other” and free text. Distinguish an experience of voice-like sound from accurate recognition of a target word. Separate guided entertainment from blind validation. Obtain permission before saving anything sensitive. Always log presentation condition independent of answers.

## Example observed-result wording

- **Allowed:** “For seed 1234 and these calibrated stereo headphones, three reports described a faint pitched noise under the binaural route; no report occurred in the same-channel control.”
- **Not allowed:** “We induced a phantom voice” unless voice identity was defined, recorded and the method supported it.
- **Allowed failure:** “No distinguishable auditory object reported by this listener; signal FFT showed phase relation matched generator specification.”
- **Unverified proposal:** “A spatial cue could influence grouping; not yet tested.”

## Scientific release gate

Before an Observation Report says “confirmed,” require the actual protocol, control data, linked raw outputs or reproducible exports, and clear limits on generalization. Internal PR tests are **apparatus verification**, never perceptual replication.
