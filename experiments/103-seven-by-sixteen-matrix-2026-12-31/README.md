# Experiment 103 — seven passwords × sixteen XOR-triangle survivors

Date: 2026-12-31 · Puzzle NOT SOLVED · Bounded primary-structure test.

## Source objects

- Seven canonical password tokens, in creator order:
  `matrixsumlist, enter, lastwordsbeforearchichoice, thispassword, matrixsumlist, yourlastcommand, secondanswer`.
- Chain4 contains 35 32-byte blocks. Seven contain the literal byte `0x77`; remove those, leaving 28 unmarked blocks.
- Apply the XOR triangle to those 28 blocks. Lucas' theorem gives 16 survivors where `C(27,i)` is odd:
  `0,1,2,3,8,9,10,11,16,17,18,19,24,25,26,27` (zero-based positions in the 28-block unmarked list).

## Matrix hypothesis

Hash each of the seven tokens with SHA-256, preserving the duplicate `matrixsumlist` rows. Cross the seven 32-byte digests with the 16 survivor blocks to form a 7×16 matrix.

Test:
- cell combination: XOR or addition modulo secp256k1 order;
- matrix reduction: row/column XOR or arithmetic sum modulo curve order;
- Yin-Yang: opposite-end row/column pair sums and absolute differences, retaining the center row;
- Chain4 operand: omitted, added, or subtracted.

This yields 7 row outputs + 16 column outputs = 23 base candidates per matrix family, plus the explicitly defined Yin-Yang pair outputs.

## Verification and secrecy

Use the verified Bitcoin address oracle. Candidate scalars, raw password digests, Chain4 blocks, and operand are never emitted; reports contain only SHA-256 fingerprints, counts and target-hit metadata. The canonical seven-token XOR prefix and XOR-triangle/Lucas identity are asserted as controls.

No arbitrary offsets, KDFs, block reorderings or private-key output.


## Result — focused CI run 52857375962

<badge color="success">Reproduction and controls passed</badge>

- Seven canonical password digests and 16 XOR-triangle survivors produced a 7×16 matrix.
- 28 unmarked blocks and 16 Lucas survivors were reproduced exactly; repeated adjacent-XOR triangle equals XOR of the 16 selected survivors.
- Tested 549 candidate scalars across cell XOR/add, row/column XOR/sum, Yin-Yang opposite-end pair sums/differences, and operand none/plus/minus.
- All 549 were valid scalar-domain candidates; zero matched the target address.
- The canonical seven-token XOR prefix was verified as `a795de11`; no key or candidate scalar was emitted.

This closes only the tested 7×16 matrix-combination families. The combine function remains unresolved.
