# Evidence, Safety and Research Governance

**Institutional Memo SIG-0001: The Board's confidence is not evidence.**

## Claims ladder

1. **Mechanism proposed:** hypothesis; no claim of demonstrated effect.
2. **Literature supported:** a properly cited study observed a specified phenomenon in specified conditions; limitations disclosed.
3. **Signal verified:** software or test harness confirmed physical signal parameters. Says nothing about a listener's experience.
4. **Behavior observed:** actual participant response with protocol, device, consent and conditions recorded.
5. **Repeatable:** predeclared controls and repeated outcomes support the claim under described conditions.
6. **Generalizable:** larger samples and independent replications support wider inferences; rarely warranted early.

Do not jump from 2/3 to 5/6. “Brainwave entrainment,” “hallucination,” “fully controllable perception,” “restored speech,” “altered self-location” and “true phantom object” are higher-level interpretations requiring their own evidence, not marketing outcomes.

## Consent and privacy

- Explicit opt-in before microphones, cameras, biometric sensors, recorded voice, head tracking or behavioral logs; explain what is collected and why.
- No hidden capture, manipulation of non-consenting people, behavioral steering outside announced trials, or claims of medical efficacy.
- Browser default: local processing; no analytics or remote storage. Export/download under user control.
- Private perception and health-adjacent observations can be sensitive; later shared studies need retention policies, opt-out and deidentification.
- For experimental VR body ownership/self-location, prefer seated stationary setups, physical boundary protection and immediate exit.

## Physiological and accessibility controls

- Audio: safe starting gain, easy stop/bypass, no pressure to turn volume up, monitor clipping and headphones routing; avoid use while operating vehicles/machinery.
- Visual: do not introduce rapid flashing patterns; assess WCAG flash thresholds and actual screen output if proposed.
- Vestibular/VR: cybersickness and balance review, no redirected walking without actual guardian/supervisor safeguards.
- Active feedback: participant consent; brief trials; avoid deliberate distress and avoid instructing people to perform unsafe tasks.
- User must be able to decline, stop, reset and return to ordinary cues at all times.
- Respect hearing, vision, vestibular, neurodivergent and other differences; provide control conditions and skip options.

## Integrity rules

- No invented participants, measurements, “success rates,” or fabricated publication claims.
- Preserve negative and indeterminate reports. Record instrument failures separately from experimental negative results.
- Pre-register a research question when useful. Show all planned conditions and exclusions.
- Clearly separate *fictional Departmental Notices* from actual scientific observations.
- Explicitly label trials influenced by prior descriptions or guided expectations; keep blind perception tests separate.
- Higher-order interactions require ablation controls: A, B, C alone, pairs, whole combination, timing-disrupted controls.
- Never treat user amusement or feelings as a measured neurophysiological response.

## Public communications

Departmental tone may be outrageous; scientific footnotes may not. Narrative claims must not misrepresent what the software does. Use labels: **Established literature**, **Demonstrated by LIMEN**, **Exploratory instrument**, **Unverified proposal**, **Fictional notice**.

## Immediate engineering references

- [WCAG 2.2, flash thresholds](https://www.w3.org/TR/WCAG22/)
- [MDN AudioWorklet — secure-context requirements](https://developer.mozilla.org/en-US/docs/Web/API/AudioWorklet)
