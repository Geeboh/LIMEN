# PHONOMA — Binaural Voice Lab

**Working project name · 12 December 2026 · Initial experimental prototype**

## Purpose

PHONOMA explores vocal experiences whose recognizable qualities emerge from the relationship between two ear signals. Its immediate focus is phantom pitches, identifiable vowel qualities and their eventual development into syllables and words.

This is an independent spin-off from Aurora. Aurora supplied the initial discussion and inspiration; PHONOMA has its own scope, experiments and milestones. Any later integration is optional. General spatial effects, brainwave entrainment and strobe visualization are outside this project's current focus.

The central question is practical: **can a listener recognize a vocal pattern from the correct binaural pair when neither individual channel supports that recognition?** Voice-like character, vowel identification, word recognition and naturalness are separate outcomes.

## First deliverable

`Phonoma_Lab.html` is a self-contained local browser experiment with three stimulus families:

- **Huggins pitch:** a narrow interaural phase transition within related noise signals, intended to reveal a faint pitched quality.
- **Binaural vowel explorer:** two narrow 180° phase transitions positioned at candidate vowel-formant frequencies.
- **Complex Huggins pitch:** phase transitions at harmonics 2–5 of a nominal 200 Hz fundamental: 400, 600, 800 and 1000 Hz. The default transition width is ±3% around each centre. There is no phase transition marking the fundamental itself.

Listening controls compare the intended stereo pair with the left channel duplicated to both ears, the right channel duplicated to both ears, and each channel alone. Any ordinary reference tone is explicitly identified. Audio starts only through a user action. Local response recording and JSON export support later comparison of settings.

The demo uses adaptations appropriate to browser playback, including its sample rate, noise duration and output gain. It is an educational implementation of published mechanisms, **not an exact laboratory replication or a demonstration of intelligible sentence synthesis**. Computational and browser checks cannot establish what an individual listener perceives.

## Research basis

**Culling, Summerfield and Marshall (1998)** demonstrated vowel identification using paired binaural-edge transitions. The accessible abstract verifies the mechanism, but does not supply all Experiment 3 parameters. The demo's vowel presets are therefore exploratory. The 0.5% transition width described in the abstract belongs explicitly to their first two experiments.

- [Primary abstract — DOI 10.1121/1.423059](https://pubmed.ncbi.nlm.nih.gov/9637035/)
- [Culling and Darwin (1993), ordinary vowel formants used as illustrative starting positions](https://users.sussex.ac.uk/~cjd/papers/1993CullingDarwinJASA.pdf)

**Gockel, Carlyon and Plack (2009)** demonstrated a perceived missing fundamental from multiple binaurally created harmonic components. This supports the complex-pitch mode; it does not establish speech intelligibility.

- [Primary paper — DOI 10.1121/1.3132527](https://pmc.ncbi.nlm.nih.gov/articles/PMC2869036/)

**Culling, Edmonds and Hodder (2006)** tested speech information resynthesized through interaural correlation and obtained very low sentence intelligibility from that cue alone. Their particular construction is a useful baseline and limitation, not proof that every future encoding must fail.

- [Primary paper — DOI 10.1121/1.2140806](https://orca.cardiff.ac.uk/id/eprint/3274/)

## Development milestones

1. **Static stimulus demonstrator:** verify generation, channel routing, start/stop behaviour and reproducible parameter settings. Obtain initial listener observations.
2. **Recognition calibration:** establish repeatable pitch and vowel judgments with matched controls and fresh noise realizations. Save settings per listening setup.
3. **Vowel transitions:** move between successful static settings; check whether changing parameters introduces useful or unintended monaural cues.
4. **Slow syllables:** evaluate timing, transitions and consonant distinctions independently.
5. **Limited vocabulary:** test recognition of new examples from a small known set, then unfamiliar words and phrases without answer prompts.
6. **Expressive experiences:** develop voice-like instruments and guided participation around effects that remain clear and repeatable.

## Experimental principles

**Strict phantom mode** deliberately encodes vocal structure through interaural relationships without mixing an ordinary speech recording into the output. **Assisted mode**, if introduced later, may add conventional acoustic cues and must remain separately labelled.

Test the actual rendered channels. Equal average spectra or a phase-only algorithm do not by themselves prove the absence of monaural speech cues. A mono sum is not the primary control: summation can turn phase relationships into ordinary spectral structure.

Participation—imitation, humming, matching and call-and-response—is an accepted future direction, not part of the initial speech-generation claim. Guided discovery and unprompted recognition should have separate results. Reveal intended words after an initial recognition attempt; record uncertainty and unsuccessful trials as useful evidence.

The first success criterion is a dependable, controllable perceptual instrument. Clear arbitrary speech remains a research milestone.

## Prototype verification

The generated 48 kHz single-pitch, vowel and complex-pitch buffers, plus an inverted-background vowel at 44.1 kHz, were checked independently using NumPy FFTs. Left/right magnitude-spectrum differences were approximately 2 × 10⁻⁸ relative RMS; the complete phase-and-magnitude relation matched the intended construction to approximately 3.6 × 10⁻⁸ relative RMS. Seed reproducibility, shared peak attenuation and JavaScript syntax checks passed.

Static code review found no blocking channel-routing or lifecycle issue. Automated browser playback and visual checks could not be completed because a browser executable was unavailable in the execution environment. No perceptual listening result is claimed. The first user run should establish audibility on the actual browser, headphones and listening setup.
