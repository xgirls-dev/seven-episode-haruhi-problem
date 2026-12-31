# C1030: Minimum profile ranks 51–52 at U55 are excluded for both patterns

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** No candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P0 (four T3 and one T5) or P1 (three T3 and two T4) has minimum block-profile rank in [51,52] in the pinned U55 bank. This is a scoped exclusion, not an unrestricted lower bound.

Apply the grouped special-profile re-anchoring theorem of [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md), with special interval [51,52] and profiles (2, 2, 0), (3, 2, 0). Every block has rank at least 51 and at least one is special. Six such special blocks alone have d≤18, instead of 55. Select a minimum-ranked nonspecial block, which has rank >52, and reverse the path if necessary so at most two blocks precede it. The same exact special-profile predicate and independent resource oracle apply, with literal geometry and endpoint relabeling unchanged.

The independent ordered census matches 22 eligible profiles and 104 oriented words, giving 624 hypotheses across the two patterns and three anchor positions. The complete oracle ledger contains 580 fully executed roots and 44 reconstructed roots. The independently audited literal first-target geometry partitions those 44 into 8,179 relabeling representatives, retaining the opposite endpoint for interior anchors. The 36 capped P0 shards and 20 capped P1 shards were all recovered in longer exact retries. No skipped shard is credited. All representative vectors and all 624 resulting terminal counts are zero at terminal depth. The separately compiled uncapped fast replay matches every depth vector exactly. The original 191-word census and 121-row pre-certificate frontier identify exactly 30 previously open original hypotheses in the stated ranks (18 P0, 12 P1). Their exclusion raises effective U55 coverage to 1,055 of 1,146 (927 direct original vectors, 128 certificate closures), leaving 91. The unrestricted interval remains 5,901–5,905.

```
python3 -B certificates/C1030-5901-u55-special-ranks51-52/verify.py
python3 -B certificates/C1030-5901-u55-special-ranks51-52/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier rebuilds or pins the bank, audits both ordered censuses and complete exact coverage, and replays all 624 hypotheses uncapped. `--smoke` audits coverage without replay; `--oracle` additionally replays with the independent resource predicate. This is a computer-assisted proof component, not kernel-checked Lean.
