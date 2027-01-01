# Experiment 125 — 479/484 modulo-91 checkerboard plaintext alignment

Date: 2027-01-01
Source snapshot: AppleLamps/combined-puzzle @ c48349a0ccb4fcb363dc79221925e17b9a7a8d08

## Question

Does the unresolved 479/484/5 pointer family identify a meaningful location in one of the authenticated short source streams, without introducing a cipher or arbitrary rearrangement?

## Inputs and authenticated facts

- Yellow/blue prime balance: yellow = 479, blue = 484, difference = 5; zeroing the blue balancing prime yields 479 = 479.
- The authenticated checkerboard VIC plaintext is 91 letters long:
  `INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE`
- This plaintext is in `GSMG-CLEAN/data/checkerboard_vic_91.txt`; its 91-letter length is independently confirmed by the DBBI/S91 stage structure.

## Deterministic test

Use the already established zero-based indexing convention from Architect offset 479 and reduce the two balance values modulo the authenticated 91-character plaintext length:

- 479 mod 91 = 24
- 484 mod 91 = 29
- 484 - 479 = 5

Read from those exact zero-based positions:

- plaintext[24:29] = `ISTHE`
- plaintext[29:36] = `PRIVATE`
- plaintext[24:36] = `ISTHEPRIVATE`

Precise wording: the substring at 24 starts with the final two letters of `THIS`, followed by `THE`; the next position 29 begins `PRIVATE`. Thus the passage around the selected positions reads `...CRACK THIS THE PRIVATE...`. The 5-character interval is exactly `IS THE` after the initial `TH` of `THIS`; it is not a standalone word `IS`.

For comparison, one-based positions shift to `HISTH` and `EPRIV`, which do not preserve the same phrase boundary. The zero-based convention is independently established by the Architect's 479 -> PRIVATEKEY pointer; it is not newly selected for this test.

## Interpretation

This is a new, low-free-parameter semantic alignment linking the 479/484 yellow-blue result to the checkerboard plaintext. It gives a plausible explanation for why the puzzle's balance numbers should be applied to the 91-character source/message layer.

It is **not** a private-key derivation. The extracted phrase is an instruction/context pointer around `THIS THE PRIVATE...`, not a 32-byte scalar, WIF, or funded address match. It does not justify hashing the phrase or arbitrary substring brute force.

## Next constrained question

Determine whether the authenticated 91-character checkerboard plaintext is the intended receiver for the 479/484 offsets, and if so, what creator-specified operation follows the phrase boundary. The two source fragments should be treated as one contiguous message; do not invent extra ciphers or password forms.

## Result

Positive structural/textual alignment; no private-key candidate and no prize-address match. Preserve as a live lead, not as a solved step.
