# GSMG.IO — Master project archive and continuity index
**Snapshot date:** 2026-12-31  
**Purpose:** One entry point for all available source material, creator clues, historical investigation, experiment records, corrections, and the next research questions. This is an index and synthesis, not a claim that the puzzle is solved.

> **Current verdict: NOT SOLVED.** No independently verified private key/scalar matches either funded target address. A structural clue, a decrypted intermediate, a padding-valid AES output, a statistical signal, or a wallet-derived candidate is not a solution. Acceptance requires a locally reproducible cryptographic match to the actual prize address(es).

## 0. How to use this archive at the start of every conversation
1. Read this file first.
2. Read the current audit register and its addenda:
   - [Master experiment status 069–108](MASTER_EXPERIMENT_STATUS_069_108.md)
   - [Full audit report](AUDIT_2026-12-31.md)
   - [Register 069–081](EXPERIMENT_REGISTER_069_081.md)
   - [Register 082–089](EXPERIMENT_REGISTER_082_089.md)
   - [Register 090–105](EXPERIMENT_REGISTER_090_105.md)
   - [Register 106–108](EXPERIMENT_REGISTER_106_108.md)
3. Read the creator-source file before interpreting any hint:
   - `experiments/069-prime-balance-2026-10-13/sources/CREATOR_SOURCED.md`
   - its `PROVENANCE.json` and `README.md`
4. For historical attempts before 069, use the canonical historical attempt log embedded in the creator-source snapshot:
   - `experiments/069-prime-balance-2026-10-13/sources/docs/ATTEMPT_LOG.md`
   - It records the older v-series and many grouped tests. It predates the 069–108 register and must be read together with the newer registers.
5. For broad historical context, read `FULL_SUMMARY.md`, `GreatReasearch.md`, `discoveries.md`, `dead_ends.md`, `evidence.md`, `hypothesis_tree.md`, `timeline.md`, `artifact_inventory.md`, and `FINAL_SOLUTION.md`. These contain historical claims and solver interpretations; use provenance labels and the corrections below.
6. Inspect current branch/PR/Actions state before resuming. Do not rely on an old CI status captured in this file.
7. Do not repeat a registered experiment unless a specific implementation defect, new primary-source evidence, or materially different hypothesis justifies it. Record the reason before running.
8. Keep candidate private keys and secret material local. Never send a seed, private key, WIF, or secret candidate to an external service.

## Arabic comprehensive study\n- [FULL_PUZZLE_STUDY_AR_2026-12-31.md](FULL_PUZZLE_STUDY_AR_2026-12-31.md) — comprehensive Arabic synthesis of the stage chain, source hints, first-image evidence, SalPhaseIon, historical tests, 069–108 audit, public solve claims, open questions, and session-start rules.\n\n## 1. Puzzle identity and hard constraints
- Project: GSMG.IO 5 BTC Bitcoin puzzle.
- Official puzzle start: https://gsmg.io/puzzle
- Final stage URL recorded in project materials: https://gsmg.io/89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32
- Main prize address: `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe`
- Secondary/halving destination investigated in the project: `17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa`
- Puzzle reportedly began with 5 BTC funded on 2019-04-13; historical records describe prize halving. Any current balance/spend status must be rechecked on-chain and must not be copied from stale snapshots.
- Participation constraint from the user: **no payment and no sats spent**. Public reading/research only; do not make a transaction, pay an entry fee, or use paid posting.
- User's success criterion: recover the actual solution/key, not just audit experiments or repeat tests. Verify against the real funded target address(es). A public address is not a wallet login/account identifier and does not reveal the private key.

## 2. Source archive inventory and integrity
A Gmail attachment named `gsmgiopuzzle-main.zip` was retrieved from the user's Gmail thread titled `Zip` (sent 2026-12-30). It is a historical repository snapshot dated 2026-12-06, not the current 2026-12-31 GitHub head.
- ZIP size reported by the archive: 47,542,230 bytes.
- ZIP contains 956 entries.
- SHA-256: `976883f17b6f7de0ea1792478c650260b6ca11934404082e3fcddc09aee98df5`
- Extracted locally to inspect source files and inventory. The ZIP is not the latest source of experiments 069–108; those are documented in the live GitHub repository and audit branch.
- The snapshot includes important historical root documents and evidence: `FULL_SUMMARY.md`, `GreatReasearch.md`, `discoveries.md`, `evidence.md`, `dead_ends.md`, `hypothesis_tree.md`, `timeline.md`, `artifact_inventory.md`, plus `experiments/003`–`005`, `experiments/069` onward, original images/binaries, scripts, reports, source captures, and a historical attempt log.
- This archive index does not replace those 956 files. They remain the underlying evidence and should be preserved.

## 3. Creator-authenticated clue timeline
Primary source rule: only creator-published GSMG pages/images, coherent plaintext decrypted from creator-published ciphertext, and messages from the Telegram admin account `Jrk Bgrt` count as creator-source material. Community interpretations, solver labels, and third-party scripts are not creator instructions.

The creator-source transcription in `CREATOR_SOURCED.md` records these statements (quotes below are excerpted; consult the source file for full context and provenance):
- **2020-01-04:** image still from *The Matrix Reloaded*, the Merovingian cake / causality scene. The phase-two part-one password `causality` is recorded as authenticated.
- **2020-01-14:** “Yellow has a number and so does Blue”; return to the first puzzle piece; “the rabbits nest may contain a whole lot more.”
- **2020-02-20:** Decentraland screenshot at parcel `-41,-17`; the audio difference channel is recorded as decoding `HASHTHETEXT`.
- **2020-05-11:** “who knows what you'll find after opening the 2nd door. The price is in half, but what does it mean”.
- **2020-08-02:** “Really nobody managed to find the extra door”.
- **2021-01-21:** “a few might not require the internet anymore.”
- **2021-03-01:** creator remarks about the prime part and asks which primes `2,3,5,7` are needed (full context in source file).
- **2021-03-14:** “Breaking salphation should be giving the feeling of the phase's name.”
- **2021-12-02:** “There is / Another / D O O R”.
- **2021-12-25:** another-door hint remains; prime numbers are required; some characters need to be “zeroed out”.
- **2021-12-31:** expiry date of Neo's passport is `11-09-2001`.
- **2022-12-11:** creator reacts to a solver's Time-Life *Cosmic Duality* book-cover image: “That is very specific”; if solved, it will be “scary specific”.
- **2023-01-08:** “provided a very specific hint already.”
- **2023-01-09:** “prime number is very important to get any further.”
- **2023-02-23:** encoded creator image yields the ordered pipeline below.
- **2023-05-02:** another reference to Neo's passport expiration date.
- **2023-08-03:** “Are you really looking for just the btc…?” and “Actually, the hardest part is done.”
- **2023-08-06:** “Once you hit a ying yang, you'll be able to solve it the same day.”
- **2025-04-28:** “Did anyone found yingyang? I don't think so … when yingyang is reached, 2 hours max.” / “It's the next phase.”
- **2026-03-03:** “I only need to look at the address. If any of you reaches the next phase, the price is taken in no-time.” This was in response to a claimed extraction of “ying yang” / “salvation”; it does not authenticate that solver's extraction.
- **2026-03-03:** creator endorsed with pointing-up emoji a solver statement ending “turning inward to find the solution.”
- **2026-03-03:** “No hints, only free will”; “Jacque was quite an inspiring lad”; “I'm going to rewatch episode 3.5 with the better half.”
- **2026-05-28:** “The puzzle is still valid!”
- **2026-07-12:** creator says a hidden laptop contains “the actual answer”; “My close friends have the best chance of solving it (a few tried). But they don't have the skills some of you do”; then “NOTE: that is a hint.”
- **2026-07-12:** creator says the 5 BTC was never the actual prize, only a tiny fraction, and says BTC remains available. Asked whether SalPhaseIon is 100% solvable, he answered “Yes” and described the qubits remark as a conditional fallback if he had made a mistake. Do not misquote the truncated conditional as a claim that the puzzle requires quantum computing.
- **2026-07-16:** “Lately, I'm working with many NOTES” and “Give yourself yourself and yourself will be given yourself.”

### 3.1 The creator-authored seven-line pipeline (2023-02-23)
The creator-source file records the decoded text in this order:
```
yellowblueprimes
matrixsumlist
lastwordsbeforearchichoice
yinyang
wewontgiveawaythepassword
itsinfrontofyoureyesbutyourenotseeingit
verylaststepisatruegiveawaypromised
```
This ordered wording is a primary-source constraint. The specific data object or operation each phrase acts on is not fully specified by the creator; assigning it to a particular matrix, token stream, byte range, or password is solver inference until independently demonstrated.

### 3.2 Important distinctions in the clues
- The creator's spelling varies: “ying yang”, “yingyang”, and the pipeline token `yinyang`. Preserve the exact spelling from each source.
- “YinYang” is not automatically equivalent to the Chinese symbol or to any one mathematical transform. The traditional duality symbol may suggest complement/opposites, but this is an interpretation until tied to the creator's exact mechanism.
- The creator's 2025 statement says the next phase after reaching YinYang should take no more than two hours. This is a timing claim, not an instruction to spend two hours on arbitrary searches.
- The 2026 statement that the puzzle is classically solvable / classically verified appears in the creator-source analysis of the July 12 exchange. Read the full quoted exchange and conditional wording; it supports a classical finite solution, not an ungrounded guess at a classical cipher family.
- “Better Half” occurs in a 2026-03-03 message about rewatching episode 3.5. The earlier decoded Architect text says “the private keys belong to Half and Better Half and they also need funds to live.” These are separate clue occurrences; their relationship is not fully established.
- The creator's “close friends” / NOTE clue is primary. Do not convert it into doxxing or broad identity searches. Search only public puzzle materials and the creator's public posts.
- The Telegram profile screenshot for Jrk Bgrt / @SoWut was inspected from the user's Gmail attachment `2600.jpg`. It shows a man and woman in the profile photo; the image alone does not establish identities or prove the woman is the “Better Half”.

## 4. Established phase and intermediate evidence
The repository documents a multi-stage chain. Use the source artifacts and byte-exact checks; do not assume every community reconstruction is creator-authenticated.
- Initial puzzle starts from a coloured-square image and a sequence of linked pages/objects.
- Phase-two part-one password `causality` is tied to the creator's 2020-01-04 Matrix/cake clue in the creator-source record.
- Decentraland coordinates `-41,-17` and the audio-difference channel lead to `HASHTHETEXT` in the historical reconstruction.
- SalPhaseIon contains multiple textareas/blobs and a sequence of encrypted material. The source archive includes exact byte captures, hex, text, region analysis, and reports; use those rather than retyping or relying on OCR alone.
- The Architect plaintext includes a long monologue, a 149-digit string, a checkerboard/VIC clue, another encrypted blob, and the sentence:
  `IN CASE YOU MANAGE TO CRACK THIS THE PRIVATE KEYS BELONG TO HALF AND BETTER HALF AND THEY ALSO NEED FUNDS TO LIVE`
- The 2023-02-23 pipeline gives the ordered final instructions in §3.1.
- The 14×14 matrix/prime construction is documented in Experiment 069 and later 096–102. Under the declared spiral and prime assignment, there are 24 coloured cells (15 blue, 9 yellow); raw sums are blue 484 and yellow 479. One convention zeros/removes prime 5 from blue, yielding blue 479 to match yellow 479. The Architect offset 479 points to `PRIVATEKEY`. This is a reproducible structural pointer, not the private key and not proof that the zeroing convention is the intended one.
- Another documented quote construction uses a 23-word Jacque Fresco quote, normalized to 140 characters under the stated convention. The XOR values `F73D92` and `A94021` produce `5E7DB3`, used in a 16/7 partition. This is a tested solver construction, not a creator-authenticated mapping.
- The historical source files distinguish a 1327-byte Cosmic plaintext from a reconstructed 1151-byte Chain4 plaintext. Do not conflate the two. The Chain4 XOR mask has secondary/community provenance, not authenticated creator provenance.
- The prize address is the final acceptance oracle. Wallet addresses, labels such as Half/Better Half, or solver-generated wallet candidates do not prove prize control.

## 5. Hypotheses and dead ends — preservation rules
The following material is documented in the historical files and must remain searchable:
- `hypothesis_tree.md`: competing mechanisms, supporting/contradicting evidence, and confidence/status.
- `dead_ends.md`: rejected bounded candidate families and why they were rejected.
- `discoveries.md`: numbered discoveries and their provenance.
- `evidence.md`: evidence ledger, including OCR, source capture, and negative tests.
- `GreatReasearch.md`: broad research notebook (filename spelling is as committed).
- `timeline.md`: chronological investigation notes.
- `artifact_inventory.md`: source and derived artifact inventory.
- `experiments/069-prime-balance-2026-10-13/sources/docs/ATTEMPT_LOG.md`: older consolidated attempt log (reported to include 120 historical experiment modules; its last consolidation predates 069–108).
Do not silently promote a hypothesis to fact. Record every future item as one of: creator-authenticated, reproduced from creator artifact, solver-derived, community-derived, report-only, or unverified.

## 6. Experiment status 003–108
### Foundational artifacts
- **003 SalPhaseIon:** small blob and fixed blob files exist.
- **004 Cosmic:** `cosmic_decrypted.bin` (1327 bytes) exists as a known intermediate.
- **005 Crypto controls:** Phase 2 binary/ciphertext/salt and crypto control fixtures exist.
These are foundational artifacts, not proof that the final key has been recovered.

### Experiments 069–108
The complete detailed register is in [MASTER_EXPERIMENT_STATUS_069_108.md](MASTER_EXPERIMENT_STATUS_069_108.md). The summary below is only a navigation aid:
- **069:** prime balance / Architect anchor; local run evidence; no dedicated Actions run identified. 4,240 replay materials, zero exact prize hits. 484/479 and 479→PRIVATEKEY are structural.
- **070:** 16,777,216 static map/order combinations and 3,000 wallet-chain comparisons; no exact hit in tested family.
- **071:** 96 direct AES readings, 1,638 primary-envelope decryptions, 70 bridge materials, 15 source/prime materials; no exact hit or structured plaintext.
- **072:** 5,328 materials and 95,904 attempt paths; no exact hit. Conditional after-Z order statistic p≈0.00065 under the declared model; structural only, not a decoder.
- **073:** positional decoder batch; A10 passed 3/3 vectors in verified CI; don't misattribute overall workflow failure to A10.
- **074:** oracle recheck and prime reinsertion; oracle cross-check passed; registered rechecks negative.
- **075:** digit-stream/blob families; one padding event failed plaintext gate.
- **076:** order signal / stream relations; structural, not a key.
- **077:** restricted decoder; registered readings negative.
- **078:** parity residues/cell census; U1/U2 reproducible, U3/U4 unverifiable; cell localization downgraded after later control failure.
- **079:** odd-row stream; positive control failed and census incomplete; framing not validated.
- **080:** controls repair; cell positive control failed, H09 8/10, H10 incomplete; dependent cell-localization claims downgraded.
- **081:** order-as-carrier; J01–J09 ran, J10 census complete; J05 D=0 is tautological; no gates or prize hits.
- **082:** cut relation map; D=0 results are construction-tautological under stable sorting/restriction, not independent evidence.
- **083:** Bifid pair/boundary reconstruction script exists; claimed 1:4 weighted negative test is unverified because code/run evidence does not execute it.
- **084–086:** not located in the examined repository/branch inventory; do not infer they never existed outside it.
- **087:** Bifid source-order provenance executed; nominal p-values exploratory/non-independent, no family-wise correction.
- **088:** prime-residue source-order; 24 comparisons and family-wise correction; minimum corrected p≈0.738, no corrected signal.
- **089:** CI/infrastructure audit only; not a cryptanalytic experiment.
- **090:** selector order carrier, 216 attempts; zero gates/hits, controls pass.
- **091:** Bifid rail permutation, 216 attempts; zero gates/hits, controls pass.
- **092:** Bifid square geometry, 432 attempts; two padding events, zero plaintext gates/hits.
- **093:** rechecked both 092 padding events; both failed structured-text gates.
- **094:** OCR transcription; modes 4 and 11 agree on 161 tokens; mode 3 returns 160. Not unanimous across all OCR modes.
- **095:** matrixsumlist 161-grid arithmetic census; later correction verified CI run 52851669872, job 163610584434, artifact 18281972364; no row/column sum 479 or 484 in the two raw layouts. An earlier audit addendum saying execution unverified is superseded by this later direct artifact discovery.
- **096:** marker MatrixSumList; integrated in 104/105 suite, not a standalone run; matrix total 963, blue 484/yellow 479 under explicit conventions.
- **097:** Chain4 reconstruction; reproducible 1151-byte plaintext and 35-block selector, but XOR mask provenance is secondary/community.
- **098:** Yin-Yang operation maps; 24 attempts, controls pass, zero hits.
- **099:** MatrixSumList password readings; 73 materials, 730 attempts, zero gates/scalar/target hits.
- **100:** 14×14 MatrixSumList readings; 150 materials, 1,500 attempts, zero gates/scalar/target hits.
- **101:** Architect/Yin-Yang word readings; 58 materials, 580 attempts, zero gates/scalar/target hits.
- **102:** 14×14 Architect/Yin-Yang; 120 materials, 1,200 attempts, zero gates/scalar/target hits; equal 479 totals under selected zeroing convention are structural only.
- **103:** 7×16 matrix; integrated suite; bounded registered operations only.
- **104:** Phase 3.2 final AES; 1,443 materials, 4,841 actual attempts, 10 padding-valid events, zero scalar observations and zero target hits. Canonical Cosmic positive control passes. Ten padding events failed structured plaintext gates.
- **105:** Yin-Yang 479 prize gate; 546 materials, 14,178 scalar derivations, 10,693 unique scalars, zero valid WIF inputs, zero exact target matches in the enumerated family. JSON metadata/artifact naming defect documented.
- **106:** protocol only; no script/result/CI.
- **107:** proposed test only; previous seven-attempt/padding-failure claim withdrawn; not run.
- **108:** proposed test only; previous twelve-attempt/padding-failure claim withdrawn; not run.

### CI and audit provenance rules
- 069–072 have local run/reproduction files; the audit did not find dedicated GitHub Actions runs for their saved main commit. Do not call them CI-verified.
- 073–081 share general workflow run 52941349703 (and later 52937559121 for H09 issue); a failing overall workflow can still contain valid per-probe passing results. Read individual job/probe logs.
- 082/083/087/088/095/106–108 are not all executed by generic CI; only cite a dedicated run/artifact when it exists.
- 104/105 integrated suite runs: 52933012751 and 52937559039. 104 isolated success run: 52937559039. Use exact report/artifact IDs in the register.
- PR #17 is open, draft, unmerged; do not merge without explicit user instruction. Its head was recorded as `fix/experiment-104-cosmic-control-id-20261231`; latest audit register/PR state must be rechecked before any mutation.
- No new puzzle-solving test was launched during the 2026-12-31 evidence audit.

## 7. Critical contradictions and corrections to retain
1. Earlier records sometimes used “CI verified” too broadly. Distinguish local execution, generic CI, dedicated experiment CI, and protocol-only.
2. 082's D=0 is a tautology caused by stable-sorting a subset with the same original-order key.
3. 083's report claimed a 1:4 prime-weighted negative test that the committed reproduction script does not implement; no matching run/artifact was found.
4. 087 nominal p-values are exploratory; some measurements encode the same underlying feature.
5. 088's family-wise-corrected comparisons do not support the fixed prime-residue positional hypothesis.
6. 094 OCR mode 3 has 160 tokens while modes 4 and 11 agree on 161.
7. 095 was initially described as unverified, but a later direct audit located run 52851669872 / artifact 18281972364 and corrected it to executed, bounded arithmetic census.
8. 097–104 inherit provenance limits from community-derived Chain4/XOR mask.
9. 104 padding-valid outputs are not valid plaintext.
10. 105 closes only its enumerated 546-material family, not all possible YinYang mechanisms.
11. 106 is a protocol, not an executed experiment.
12. 107/108's prior claimed execution results are withdrawn and must not be cited as negative tests.
13. Main-branch root docs were stale at 072 in the audited snapshot; audit-branch notices/addenda were added without rewriting history.
14. No exact private-key match to either target address has been verified.

## 8. Current repository, branch and Gmail records
- Repository: https://github.com/azharsalman293-beep/gsmgiopuzzle
- Audit branch: https://github.com/azharsalman293-beep/gsmgiopuzzle/tree/audit/experiment-integrity-2026-12-31
- Master register: https://github.com/azharsalman293-beep/gsmgiopuzzle/blob/audit/experiment-integrity-2026-12-31/MASTER_EXPERIMENT_STATUS_069_108.md
- Audit report: https://github.com/azharsalman293-beep/gsmgiopuzzle/blob/audit/experiment-integrity-2026-12-31/AUDIT_2026-12-31.md
- PR #17: https://github.com/azharsalman293-beep/gsmgiopuzzle/pull/17 (do not merge without explicit approval).
- Gmail continuity archive thread: `1a2cb482fd9bc56e`, subject “أرشيف شامل لمشروع لغز GSMG.IO – نقطة الاستمرار حتى 31-12-2026”.
- Gmail audit updates: `1a2cb7896cf4add2`, `1a2cb7d3dbf6c063`, `1a2cb81f2948256b`, `1a2cb85207b50b20`, `1a2cb878cf7d66d6`, plus the experiment 104–108 correction threads listed in Gmail.
- Gmail ZIP snapshot thread: `1a2c6afe70737bc3`; message ID `1a2c6b07f6e347f1`; attachment `gsmgiopuzzle-main.zip` (historical snapshot; SHA-256 in §2).
- Gmail also contains the independent Gemini phase-1 analysis thread `1a2c57ba56aa10a3` and the initial explanation/response thread `1a2c5764b720de84`. These are secondary analyses, not creator evidence.

## 9. Next research priorities (not yet executed)
These are research questions, not instructions to launch broad searches:
1. Re-open the exact creator-source transcript and source images for the 2023 pipeline and 2026 “classically verified” statement. Extract surrounding messages and byte/source provenance before interpreting.
2. Reconcile all source variants of the final-stage instructions, including exact spellings and the disputed OCR character(s).
3. Identify the creator-forced mapping from `yellowblueprimes` → `matrixsumlist` → `lastwordsbeforearchichoice` → `yinyang`, with no invented offsets, permutations, masks, or modulo rules.
4. Revisit the primary-source “second door” and “rabbits nest” wording alongside the original first puzzle image; distinguish a real second route from solver-generated constructions.
5. Revisit “YinYang” only through source-grounded operations that have not already been tested in 098–102 and the historical v-series. The word alone does not authorize trying every complement, mirror, reversal, or pair-sum transform again.
6. Check the original SalPhaseIon/Architect materials for the creator's “23 ciphers / 16 encryption / 7 intertwined passwords” wording and the precise “one for one, four for one” / IBM-1141 references; preserve what is literal versus inferred.
7. Before a new test, search `ATTEMPT_LOG.md`, `dead_ends.md`, experiment reports, and CI artifacts; state the novelty claim and preregister a finite test with positive/negative controls.
8. Do not use personal identity investigation of the creator or the profile-photo woman as a substitute for solving the public cryptographic puzzle.

## 10. Mandatory record format for every future action
For each search or experiment, add:
- unique ID/date and question;
- exact source URL/path/message ID/commit;
- whether source is creator-authenticated, solver-derived, community-derived, or unknown;
- exact input bytes or immutable hash;
- exact command/script and environment;
- declared candidate family and why it follows from the clue;
- positive and negative controls;
- complete counts and result files/artifact IDs/digests;
- what was ruled out (bounded wording only);
- what remains open;
- duplicate-check against prior attempt log;
- next step, or explicit stop reason.
Never write “solved”, “key found”, or “negative” without the exact scope and acceptance evidence.

---
**Final status at archive creation:** this file consolidates the currently available records; it does not claim that every prior chat message has been recovered verbatim. The 2026-12-06 ZIP is a historical 956-entry snapshot, and current 069–108 records are maintained separately in the live GitHub audit branch. The remaining work is to continue source recovery and evidence-backed solving without losing any prior result.


## 11. Latest source-audit addendum (2026-12-31)
A direct review of the creator-source transcription and the complete 871-line historical attempt log is recorded here:
[Creator-hint and historical attempt-log audit](CREATOR_HINT_AND_ATTEMPT_LOG_AUDIT_2026-12-31.md).
This addendum distinguishes the historical v1–v78 attempt numbering from experiment IDs 003–108; preserves the exact seven-line 2023 pipeline; records the 2023/2025 YinYang + two-hour clue relationship; corrects the unsupported assumption that “Better Half” proves a private-key split or a named person's identity; and flags that the literal word “classic” must be verified against raw creator messages before being quoted. It also lists existing bounded YinYang, NOTES, close-friends, split-envelope, and post-479 negative tests, and defines the next task: build a v1–v78 ↔ 003–108 artifact crosswalk.
