# Experiment 115 — Public split-structure audit and creator-context correction
Date: 2027-01-01
Status: NO COMPLEMENTARY-SHARE STRUCTURE ESTABLISHED; CREATOR WORDING RECONTEXTUALISED.

## Scope
Tested the Experiment 114 hypothesis only against public creator-message context and already-published artifact metadata. No private device, private account, or personal data was accessed.

## A. Creator-context check: "halving of the price"
The complete creator message export was searched for half/halving, friends/family/data/together, laptop, NOTE/notes, ying yang, and door.

Relevant primary creator messages:
- #3923 (2020-05-11): "Let's see what bitcoin is worth the next halving ... The price is in half, but what does it mean"
- #5069 (2020-11-24): "We have our reasons halving the price money at every bitcoin halving event :-)."
- #5365 (2021-01-07): "It'll be split on the next halving."
- #8364 (2023-01-12): "Every btc halving the price will half too."
- #9595 (2023-08-06): "Technically my friends and family can get to all my data if they'd work together. In that scenario, don't expect a halving of the price."

Interpretation:
- #3923/#5069/#5365/#8364 establish that "halving the price" was an established recurring creator joke/statement about reducing the monetary reward at Bitcoin halving events.
- Therefore #9595's final clause is more naturally read as a continuation of the prize-price/Bitcoin-halving joke, not as direct evidence that a cryptographic secret is split into two halves.
- The first clause of #9595 remains a genuine data/collaboration hint, but it does NOT establish Shamir secret sharing, 2-of-2, or any cryptographic split. Confidence in a specific split-key inference is lowered.

## B. Public artifact inventory / split test
Already authenticated public records describe these independent OpenSSL Salted__ envelopes:
- Cosmic Duality blob: salt 2d3f6fe06dc950e6; 1328 ciphertext bytes.
- SalPhaseIon inner blob: salt 3ab585348552415d; 80 ciphertext bytes.
- Phase-3.2 trailing blob: salt b45a5e3d827593ca; 80 ciphertext bytes.
- URL-path blob: salt 74c974e3f92e64b5; 96 ciphertext bytes.

A public third-party technical report states that the four ciphertexts share no 16-byte ciphertext blocks and that roughly 35,000 structured concatenation/mixing combinations produced no meaningful relationship; apparent outputs were PKCS#7 noise. This is secondary evidence, not a local rerun in this experiment. It supports treating the envelopes as separately encrypted objects, not as chunks of one common CBC ciphertext.

Crucial distinction:
- Different AES-CBC envelopes do not by themselves prove or disprove a higher-level secret-sharing scheme.
- However, the public material currently in scope does not label any envelope as a share, specify a threshold, identify a common share format, or provide a deterministic reconstruction rule.
- No arbitrary split points, thresholds, XOR combinations, or file-name guesses were tried.

References:
- Public summary of the authenticated artifacts: https://github.com/dqbq/gsmgiopuzzle/blob/main/FULL_SUMMARY.md
- Public independent blob-combination analysis: https://github.com/HosterjackAGV/gsmg-5btc-puzzle/blob/main/docs/BLOB-COMBINATION-ANALYSIS.md

## C. NOTE and hidden-room context
- #66568 says a hidden laptop contains the actual answer; #66571 mentions people who have met the creator; #66573 says close friends have the best chance; #66574 labels the close-friends statement a hint.
- #66962 says "Latetly, I'm working with many NOTES" as a reply to #66958. The referenced #66958 message is not present in the retrieved contiguous excerpt; therefore this response cannot be interpreted reliably as a music-note instruction. No musical-note extraction is justified.
- #66903 says "Well, it's hidden in a room with a hidden door." It is a reply to #66901, whose parent text is not present in the retrieved excerpt. This is a fresh public clue candidate but lacks its referent and does not yet define a specific file, image region, or operation.
- #9599 separately states that reaching "ying yang" permits same-day solving. This remains a phase gate, not evidence for a particular share scheme.

## Result
1. The literal "price halves" phrase in #9595 is probably economic/Bitcoin-halving wordplay, not a key-splitting instruction.
2. The collaboration/data clause and hidden-laptop/close-friends hints remain relevant context, but they do not establish a cryptographic mechanism.
3. The public ciphertext envelopes are separate CBC objects by known salt/length and secondary no-common-block evidence; no explicit share structure has been identified.
4. The phrase "hidden in a room with a hidden door" (#66903) is the strongest fresh lead to investigate next, but its reply parent/context must be recovered before assigning an extraction.

## Next experiment
116 — Recover the complete public context of #66901/#66903 and map "room"/"hidden door" to already-public puzzle assets only. Independently inspect whether the #66568 laptop/close-friends wording refers to a publicly documented artifact, without trying to locate or access the creator's real device or private data.

No key candidate, private key, or funded-address match has been produced.
