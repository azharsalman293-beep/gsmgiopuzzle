# Experiment 155 — 2026 NOTE hint, chat provenance, and VIC/BTCSEED triage

Date: 2027-01-02
Branch: codex/experiment-110-screen-line-stop-20270101
Status: new cross-source lead; no key recovered.

## Purpose

Reassess the VIC “Half and Better Half” output against the newly available 2026-07-12 official hint and the full Telegram-export findings summarized in upstream issue #11. Also evaluate whether the proposed DBBI/FAED → BTCSEED Bifid result is strong enough to use as a terminal key route.

## Verified source observations

1. The original Phase 3.2 notebook documents the VIC plaintext:
   `INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE`.
   It is a message, not a private key. The notebook's derivation is not independently reproduced in this experiment.

2. The upstream 2026-07-12 official hint says:
   “My close friends have the best chance of solving it (a few tried). But they don't have the skills some of you do. NOTE: that is a hint.”
   The explicit capitalized “NOTE” is a plausible pointer to musical notes, but the intended meaning is not established.

3. The 2026-07-12 second message is a separate hint: “The '5' btc was never the actual prize. That was only a tiny fraction.” Its precise interpretation remains open.

4. Upstream issue #11 comment (2026-08-23) quotes Jrk's 2023-08-06 Telegram answer: solving is possible offline; internet is technically needed to claim the prize. The same export quotes Jrk on 2024-11-29 saying one more “microstep” would likely solve the puzzle, and on 2023-04-14 that interpreting all hints is the hard part. These are reported quotations in a community archive discussion, not direct primary-source files independently authenticated here.

5. Upstream issue #13 proposes DBBI/FAED Bifid output beginning BTCSEED. The same issue's subsequent analysis points out a structural bias: with this alphabet, all odd output positions are restricted to D/B/C/E, so the apparent BTCSEED prefix is not clean evidence of a plaintext. The one Z is likewise structurally expected and should not be treated as a separator. The proposal is therefore quarantined as unverified and not used to derive key material.

6. Upstream maintainer Naddiseo asked whether SHA-256 hashes of the new strings had been tried as AES passwords or address seeds. That is a suggestion, not evidence that such a derivation is correct. No broad password sweep was run here.

## Cross-link to prior audio work

Experiment 151 independently reproduced the Decentraland audio's phase-inversion output `HASHTHETEXT`.
Experiment 152 mapped those ASCII bytes to MIDI note names as one possible interpretation, but that mapping was exploratory and did not reveal a password.

The 2026-07-12 “NOTE” hint makes the musical-note interpretation worth prioritizing for a *specific, constrained* follow-up. It does not yet establish:
- that NOTE means musical notation rather than a written note/message;
- that the audio's ASCII bytes should be converted directly to MIDI pitches;
- that “close friends” refers to Logic's song, a musical interval, a chord, or any particular pair of notes.

## Current conclusion

The best new direction is to treat “NOTE” as an explicit clue candidate and test it against original audio and other musical references with an output criterion fixed in advance. Do not turn “Half and Better Half” into a guessed key split, and do not hash BTCSEED or the 570-character Bifid output into AES keys absent a verifiable structural reason.

No private key was found or verified against either funded prize address:
- `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`
- `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`

## Sources

- Original upstream notebook: `Naddiseo/gsmgio-5btc-puzzle/phase3.2.ipynb`, pinned commit `9e61693404ef74e8e681598116d371924f399ffa`.
- Upstream README and 2026-07-12 hint assets, same pinned commit.
- Upstream issue #11 and comments: https://github.com/Naddiseo/gsmgio-5btc-puzzle/issues/11
- Upstream issue #13 and comments: https://github.com/Naddiseo/gsmgio-5btc-puzzle/issues/13
- Prior project reports: experiments/151, 152, 154.
