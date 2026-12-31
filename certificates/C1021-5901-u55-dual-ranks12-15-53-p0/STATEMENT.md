# C1021: Two required profile intervals exclude the rank-53 P0 subfamily

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** In the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P0 (four T3 and one T5), no candidate can have minimum block-profile rank in [12,15] and minimum rank of a block outside that interval in [53,53]. This excludes the remaining nine grouped P0 alternate hypotheses whose nonspecial anchor rank is 53. It is a nested, scoped computer-assisted exclusion, not nine additional original-anchor exclusions or a new unrestricted lower bound.

## Two required special-profile intervals

The single-interval re-anchoring proof in [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md) selects a minimum nonspecial anchor. For this subfamily require at least one block from each of the two disjoint intervals A=[12,15] and B=[53,53]. Every allowed block has rank in A, in B, or greater than 53; ranks below 12 and between 16 and 52 are impossible because the minimum nonspecial rank is asserted to be in B. The profiles in A are (1,2,0), (1,3,0), (1,4,0), (1,5,0); the sole profile in B is (4,1,0). Six blocks drawn solely from A and B have d≤24, not 55. Thus some block lies outside both sets.

Choose a least-rank block outside both sets, of rank r>53. Reverse the path if needed so at most two of the other five blocks are before that anchor. The join multiset, occupied-class disjointness and resources are preserved. The ordered independent census checks literal reversal closure. Every remaining block is in A, B, or has rank≥r. At least one block of both A and B must occur.

For z designated blocks let T[z] contain every attainable tuple (sd,se,sq,m), where the first three entries are the exact summed resources and m is a two-bit record of whether A (bit 1) and B (bit 2) occur. Initialize T[0]={(0,0,0,0)}; extend by any designated profile, OR-ing its tag into m, and discard resource totals above the target. This finite sum-set recursion allows repeated profiles. Let b be the two-bit mask of requirements still unmet, initially 3. The exact necessary feasibility test with n remaining blocks and resources d,e,q is

```
exists z in [0,n], (sd,se,sq,m) in T[z]:
    (m & b) == b
    sd <= d, se <= e, sq <= q
    bestMin[n-z][d-sd][e-se][q-sq] >= r
```

Here bestMin is the same exact rank-threshold resource table used in C1016 and C1019. Since r>53, the non-designated blocks counted by that table cannot have a smaller or designated rank. Choosing a designated block clears its corresponding requirement; other choices preserve the mask. Terminal depth requires b=0. Profile-option and exact resource-feasibility caches include this mask, and the latter is cleared when anchor rank changes. Every literal geometric join, endpoint-frame and occupied-class test is unchanged. The separate oracle checks each new cached feasibility value by independently enumerating permitted profile choices with the remaining requirement mask.

## Exact coverage

The independent literal bank census agrees on 20 eligible profiles and 100 oriented words. P0 therefore has 300 alternative hypotheses (three anchor positions and 100 words). The complete grouped oracle search and the separately compiled uncapped fast replay completed all 300 with identical depth vectors and zero terminal paths. The checker and oracle are identical to [C1020](../C1020-5901-u55-dual-ranks12-15-51-52-p0/STATEMENT.md), which independently reproduced eight nontrivial single-interval controls.

The nine previously open grouped P0 hypotheses are closed by this theorem. Their exact original grouped direct depth vectors are not fabricated; they are recorded separately in the grouped certificate closure ledger. The group12–15 P0 proof frontier has 19 remaining hypotheses. The 964 of 1,146 original U55 hypotheses already covered do not increase until a complete original subfamily is excluded. The unrestricted range remains 5,901–5,905.

## Reproduction

```sh
python3 -B certificates/C1021-5901-u55-dual-ranks12-15-53-p0/verify.py
python3 -B certificates/C1021-5901-u55-dual-ranks12-15-53-p0/verify.py --existing-bank /path/to/bank55.tsv --oracle
```

The verifier rebuilds the pinned U55 bank by default, or accepts a byte-identical existing bank; audits the independent census and exact ledger, then replays all 300 P0 roots uncapped. Optional oracle replay checks the same vectors using the independent top-down resource predicate. This is not a kernel-checked Lean theorem.
