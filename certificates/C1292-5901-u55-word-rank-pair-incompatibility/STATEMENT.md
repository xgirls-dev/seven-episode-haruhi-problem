# C1292: Thirty-nine U55 profile-rank pairs cannot be disjoint

**Authors:** X Girls and Dot, 1 January 2027.

For the pinned ordinary S=0 U55 bank with 6,016,133 words, rank the profiles by ascending bank word count and then (d,e,q). The 39 selected rank pairs in pairs.tsv occur in resource-feasible six-block U55 subfamilies. For each ordered pair, fix every word of the first rank at the identity; generate every distinct class mask of every word of the second rank over all 5,040 label relabelings. This considers every relative placement. Normalized-mask reconstruction and independent literal word traversal both find no disjoint pair for all 39 selected ranks, including repetitions. Thus no valid six-block disjoint packing can contain either occurrence combination.

This reusable incompatibility result rules out all resource tuples containing any listed pair, independently of all other rank choices or the placement of the remaining blocks. It is not by itself an original-anchor exclusion or a stronger unrestricted lower bound.
