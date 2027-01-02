# C2023: exact resource and ordered-prefix restrictions for U56 ranks 18 and 2

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

For ordinary U56 at 5,901 plays, the complete rank-18 and rank-2 minimum resource censuses have 119,297 and 168,988 multisets. Union of the pinned pair, triple, quadruple, quintuple and six-block packing certificates leaves 22,636 and 27,391 respectively. Applying exact directed pair/triple seam constraints and the required minimum-rank position (including reflection) gives the twelve allowed sets in tables.tsv. For position 2 only, separate permutation and subset-recursion computations of the exact depth-three ordered scan-prefix restriction yield byte-identical tables for both patterns and both ranks.

The verifier regenerates the full censuses with both ascending enumeration and independent descending DP count; verifies pinned certificate manifests; independently checks every rejected order with subset recursion; and independently regenerates both prefix tables. These are necessary conditions only, with no new original anchor exclusion and no unrestricted bound change. The resource and prefix tables are regenerated rather than storing duplicate large files. The optional output directory retains these reproducible tables for later geometry checks.
