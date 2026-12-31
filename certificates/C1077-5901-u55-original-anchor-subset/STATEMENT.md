# C1077: Selected original U55 anchors excluded

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** The following 2 original normalized hypotheses in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family are excluded:

- P0, position 2, root 42, offset 2045582, rank 65.
- P0, position 2, root 73, offset 3514664, rank 65.

Use ordinary minimum-profile anchor search. The fixed word and position are identified by the original ordered census; every remaining block has rank at least the anchor rank. The literal first-target geometry and resource constraints are unchanged. All 553 exact representative shards account for these hypotheses, including exact recovery of any capped or interrupted shards. The reconstructed vectors match the independent uncapped whole-root replay exactly, and terminal visits are all zero.

Of the 35 original hypotheses previously open, these 2 are now excluded. The historic 927 direct vectors remain unchanged; these exact original vectors are stored in this separate certificate and counted exactly once in the closure ledger. Original U55 effective coverage becomes 1,113/1,146 (927 direct and 186 certificate closures), with 33 remaining. Overall range remains 5,901–5,905.

```
python3 -B certificates/C1077-5901-u55-original-anchor-subset/verify.py
python3 -B certificates/C1077-5901-u55-original-anchor-subset/verify.py --existing-bank /path/to/bank55.tsv
```

The verifier pins or rebuilds the bank, regenerates the ordinary census, independently audits representative geometry and replays these original roots uncapped. Smoke mode audits coverage without a new full replay. This is a scoped computer-assisted exclusion, not kernel-checked Lean.
