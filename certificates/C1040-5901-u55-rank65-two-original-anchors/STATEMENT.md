# C1040: Two original P0 anchors of profile rank 65 excluded at U55

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** Two of the original 1,146 normalized anchor hypotheses in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family are excluded: pattern P0, root index 42, kept-bank offset 2,045,582, positions 0 and 1. The profile rank is 65, (6,1,0). This does not exclude position 2 or any other rank-65 anchor and is not a new unrestricted lower bound.

Use the ordinary minimum-profile anchor search, not a special-profile re-anchoring. In this search the required block word and position are fixed and all remaining block ranks are at least 65. Exact resource feasibility, literal joins, traversal reversal, the reserved opposite endpoint and disjoint occupied classes are unchanged. The independent literal first-target geometry reconstructs all 295 representative first targets for position 0 and all 263 for position 1. Three initially capped targets were recovered using longer-budget retries; no incomplete target is credited. The 558 exact representative vectors reconstruct the two exact original vectors. These match an independently compiled uncapped whole-root replay byte for byte, and the terminal counts are zero.

The original frontier immediately after C1039 has 65 hypotheses open. These two are newly excluded by C1040. The historic 927 direct vectors are unchanged; these two exact reconstructed original vectors reside in this separate certificate so they are counted once in the certificate closure ledger. The effective original coverage is 1,083/1,146 (927 direct original vectors and 156 certificate closures), leaving 63. The unrestricted range remains 5,901–5,905.

```
python3 -B certificates/C1040-5901-u55-rank65-two-original-anchors/verify.py
python3 -B certificates/C1040-5901-u55-rank65-two-original-anchors/verify.py --existing-bank /path/to/bank55.tsv
```

The default verifier builds or pins the exact bank, regenerates the original census, independently audits the representative geometry and replays the two direct roots uncapped. Smoke mode audits coverage without repeating path searches. This is not kernel-checked Lean.
