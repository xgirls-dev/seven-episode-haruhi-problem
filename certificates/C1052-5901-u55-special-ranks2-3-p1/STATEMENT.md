# C1052: Minimum profile ranks 2–3 at U55 excluded for pattern P1

**Authors:** X Girls and Dot, 31 December 2026.

**Claim.** No candidate in the 5,901-play, weight-seven, five-long-join, S=0, U=55 open-path family with pattern P1 (three T3 and two T4) has minimum block-profile rank in [2,3] in the pinned bank. This is scoped, not a new unrestricted lower bound.

Apply the grouped re-anchoring reduction of [C1019](../C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md) to rank profiles (0,1,0) and (0,2,0). Six special blocks have total d=0, not 55. A minimum nonspecial anchor of rank >3 must exist; reverse the path if necessary so that at most two blocks precede it. Exact special-profile resource predicates, endpoint relabeling, and literal representative geometry apply unchanged.

The independently audited census contains 61 profiles and 188 oriented words, or 564 alternatives in P1. They decompose into 518 exact direct vectors (492 historical and 26 reconstructed from 1033 first-target representatives) and 46 disjoint nested exclusions verified in C1028, C1029, C1031. All direct vectors independently match uncapped replay exactly and have zero terminal visits. The two sets cover the entire pattern. The original 191-word census and prior 53-row original frontier identify exactly 6 previously open original hypotheses in ranks 2–3 under this pattern.

Original U55 coverage becomes 1,099/1,146 (172 certificate closures plus 927 historical direct), with 47 remaining. The unrestricted interval remains 5,901–5,905.

The verifier regenerates both censuses, audits the representative reconstruction and disjoint nested coverage, and replays all direct roots and nested dependencies. Use `--smoke` to audit coverage and pin dependencies without path replay; `--oracle` also replays with the independent resource predicate. This is a computer-assisted certificate, not kernel-checked Lean.
