# C1098: Selected original U55 anchors excluded

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** The following 3 original normalized hypotheses in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family are excluded:

- P0, position 1, root 74, offset 3575821, rank 53.
- P0, position 2, root 112, offset 4677057, rank 53.
- P0, position 2, root 128, offset 5013271, rank 55.

Use ordinary minimum-profile anchor search. The fixed word and position are identified by the original ordered census; every remaining block has rank at least the anchor rank. The literal first-target geometry and resource constraints are unchanged. All 876 exact representative shards account for these hypotheses, including exact recovery of any capped or interrupted shards. The reconstructed vectors match the independent uncapped whole-root replay exactly, and terminal visits are all zero.

Of the 24 original hypotheses previously open, these 3 are now excluded. The historic 927 direct vectors remain unchanged; these exact original vectors are stored in this separate certificate and counted exactly once in the closure ledger. Original U55 effective coverage becomes 1,125/1,146 (927 direct and 198 certificate closures), with 21 remaining. Overall range remains 5,901–5,905.

```
python3 -B certificates/C1098-5901-u55-original-anchor-subset/verify.py
python3 -B certificates/C1098-5901-u55-original-anchor-subset/verify.py --existing-bank /path/to/bank55.tsv
```

The verifier pins or rebuilds the bank, regenerates the ordinary census, independently audits representative geometry and replays these original roots uncapped. Smoke mode audits coverage without a new full replay. This is a scoped computer-assisted exclusion, not kernel-checked Lean.

The additional adaptive block audit reconstructs 7 complete representative shards from 59 exact half-open kept-bank intervals. It independently verifies complete disjoint offset coverage and exact vector equality before merging.
