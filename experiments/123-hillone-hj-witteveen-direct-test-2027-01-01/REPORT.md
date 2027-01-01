# Experiment 123 — H.J. Witteveen / HILLONE bounded Hill-cipher test

Date: 2027-01-01
Branch: codex/experiment-110-screen-line-stop-20270101
Predecessor: Experiment 122

## Why this test was selected

Experiment 122 left the exact operation unresolved and recorded these nearby S570 controls: `HILLONE` and `ASK H'S KEY`. The independent name cross-link supplies the initials H.J. and surname Witteveen. This makes a Hill-cipher reading a materially better-motivated next test than another generic classical-cipher sweep.

The seven diagonal components recorded in Experiment 122 are, in order:
`W`, `VN`, `_KJ`, `CHCK`, `WJZ`, `JV`, `N`.

Their ordered concatenation is `WVN_KJCHCKWJZJVN`. Removing the single underscore separator gives the 15-letter stream:
`WVNKJCHCKWJZJVN`.

The exact H.J. + WITVEEN string (the S570 surname fragment before the TOE-derived missing `TE` is restored) is `HJWITVEEN`, nine letters, naturally filling a 3×3 Hill key matrix. This test was frozen to that direct row-major key and the direct 15-letter diagonal stream; no rearrangement or padding was introduced.

## Reproducible calculation

Alphabet convention A=0:
```text
Key text: HJWITVEEN
Key matrix:
[ 7  9 22 ]
[ 8 19 21 ]
[ 4  4 13 ]

det(K) = -7 ≡ 19 (mod 26)
gcd(det(K), 26) = 1, so the key is invertible.

K^-1 mod 26:
[25 19  3]
[14  7  7]
[10 10 21]

Ciphertext: WVNKJCHCKWJZJVN
3-letter column-vector blocks, decrypt K^-1 * C:
AABLJYJAOQADNAB

3-letter row-vector blocks, decrypt C * K^-1:
MTSGNFRNLQDEZGF
```

Neither orientation yields readable plaintext. The standard A=0 mapping is the canonical Hill convention. As a limited indexing control, A=1 makes det(K)=-65 ≡13 (mod 26), gcd=13, so that matrix is not invertible and cannot define a standard Hill decryption key.

For comparison, the fully restored surname alone `WITTEVEEN` as a 3×3 A=0 matrix has determinant -868 ≡16 (mod 26), gcd=2, and is not invertible. The HJ-prefixed incomplete S570 spelling is the only direct nine-letter construction in this test.

### Literal HILLONE control

Because the clue literally says HILLONE, the one-dimensional Hill special case was also checked using H as the one-character key (A=0 gives H=7; inverse is 15 modulo 26). Decrypting the same 15-letter stream gives `SDNUFEBEUSFLFDN`, not readable plaintext. J as the secondary initial gives `OLNEBGVGEOBXBLN`, also not readable. Under A=1, H=8 and J=10 are not invertible modulo 26, so those do not define valid one-dimensional Hill keys.

## Result

**NO PLAINTEXT / NO KEY CANDIDATE.**

The HILLONE + H.J. + WITVEEN alignment justifies these bounded direct tests, but neither the direct 3×3 Hill key nor the literal 1×1 H/J cases yield readable plaintext. This does not establish that the clue is false; it closes only these exact constructions.

No scalar was produced and no private-key/address test was applicable. No wallet, server, private account, or creator device was accessed.

## Next derivation gate

Do not expand into arbitrary Hill key permutations, padding schemes, or transpositions. A further Hill-family test needs a primary-source reason for a different matrix fill, a different plaintext/ciphertext stream, or an explicit direction. Otherwise move to the next creator-supported operation rather than brute force.
