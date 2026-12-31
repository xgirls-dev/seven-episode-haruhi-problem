# C1045: Six grouped alternate hypotheses in U55 excluded

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** Six previously open P1, position-0 alternate hypotheses of the grouped minimum-profile ranks [2,3] re-anchoring at 5,901 plays, weight seven, five long joins, U55, S=0 are excluded. These are grouped roots 15, 38, 66, 140, 143 and 149 in the pinned 188-word census, not six original anchor hypotheses.

The grouped re-anchoring reduction of [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md) uses ranks 2–3 as the required special interval. Every block belongs to the permissible interval or has rank at least the chosen nonspecial anchor rank, with at least one special block required. The exact first-target representative partition and independent resource predicate yielded all 230 representative vectors for these six roots. Reconstructing all six root vectors matches separate uncapped fast replay byte for byte; all terminal visits are zero.

This updates group2–3 to 981 exact direct vectors (975 historical + six here), plus 99 separately certified nested exclusions from C1028, C1029, C1031, giving 1,080/1,128 alternate hypotheses covered and 48 remaining. This certificate does not claim a new original exclusion; original U55 remains 1,088/1,146 and unrestricted interval 5,901–5,905.

The verifier pins or rebuilds the bank, independently audits the grouped census and representative geometry, and replays the six original alternate roots uncapped. `--oracle` additionally replays with the independent resource predicate; `--smoke` checks coverage without replay.

```
python3 -B certificates/C1045-5901-u55-group2-3-alt-subset/verify.py --existing-bank /path/to/bank55.tsv
```

This is a scoped computer-assisted exclusion, not a kernel-checked Lean theorem.
