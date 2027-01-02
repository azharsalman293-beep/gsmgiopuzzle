# Experiment 167 — exact reproducibility check for the Phase 3.2 VIC board

Date: 2027-01-02
Branch: codex/experiment-110-screen-line-stop-20270101

## Exact source values
Ciphertext (149 digits):
`15165943121972409169171213758951813141543131412428154191312181219433121171617137149110916631213131281491109166131412199114371612126021664313711154112`

Keyed alphabet (28 symbols):
`fubcdora/lethingkymvpszjqwx.`

## Board model
The 28 symbols fill a 3-row straddling checkerboard:
- Top row: 8 symbols in the ten columns except the two blank columns.
- First lower row: 10 symbols.
- Second lower row: 10 symbols.

For each ordered pair (a,b) of distinct decimal digits, the decoder reads a as the first lower-row selector and b as the second lower-row selector; other digits index the top row. A selector consumes the following digit as its column.

## Reproduction result
An independent implementation enumerated all 90 ordered pairs. Exactly one pair yielded the full expected plaintext:
- a=1, b=4
- output (91 letters):
`INCASEYOUMANAGETOCRACKTHISTHEPRIVATEKEYSBELONGTOHALFANDBETTERHALFANDTHEYALSONEEDFUNDSTOLIVE`

The next-highest English-letter frequency alternatives are not coherent plaintext; the 1,4 output is the only exact match to the expected complete message. This supports the VIC decoding as a reproducible result rather than relying on the original notebook's screenshot.

## Corrected claim boundary
The checkerboard decode is verified. The relationship between the phrase “Half and Better Half” and the two funded Bitcoin addresses is still not established beyond the text's explicit mention of two private keys / beneficiaries. No AES plaintext, private scalar, or address match was recovered.
