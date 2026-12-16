# C994: Closing the five-join family at weight eight at 5,901 plays

**Claim.** At 5,901 plays, a shortest seven-symbol superpermutation at weight eight must have at least six long joins. At weight seven, the four-long-join family must have deficit at least 56. The unrestricted range is **5,901–5,905**.

The previous exclusions [C991](../C991-5901-weight-seven-eight-join-counts/STATEMENT.md), [C992](../C992-5901-two-deficit-50-join-budgets/STATEMENT.md), and [C993](../C993-5901-two-deficit-52-join-budgets/STATEMENT.md) established that each of these families needs deficit at least 53. At weight eight the capacity bound is 54, so the only remaining deficits for five joins are 53 and 54. At weight seven the new exclusion covers 53, 54 and 55 for four joins, but does not exclude 56–60.

## The weight-seven deficit-53 incidence case

At weight seven and deficit 53, the capacity identity is C+q+7S=7. Thus the only branch with S positive has S=1 and C=q=0. The block budget after the long-join surcharge is E=53−45=8. We use the cycle accounting of [C991](../C991-5901-weight-seven-eight-join-counts/STATEMENT.md).

If there is no nonordinary cycle, the incidence rank is one. If any individual block contains a repetition, the census of q=0 blocks through excess eight shows that it must spend all eight units and have deficit at most nine. The four other blocks have zero excess and deficits at most four each, so total deficit is at most 25. Otherwise the incidence unit costs at least six outside the individual block excesses, leaving at most two. Five blocks then have deficit at most 20+6(2)=32, using the bound d≤4+6e checked in the census.

If there is a nonordinary cycle, it is the only one. A cycle containing a long join consumes at least six beyond the already-accounted long-join surcharge; its blocks plus the path give five blocks of combined excess at most two, and deficit at most 32. An O/q-only cycle of deficit d costs at least 6+2d, where d≤1 in this budget. The total deficit of that cycle and the five remaining blocks is at most 33. Otherwise, cut the cycle at an A/B seam, which costs one. The verifier checks all closed short-seam profiles of excess at most seven and q=0. For every such cycle, five open blocks would need combined deficit 53 minus the cycle deficit, excess at most seven minus the cycle block excess, and q=0. No combination survives even these relaxed resource constraints.

Thus all cases in the new search have S=0: the remaining weight-seven deficits 54 and 55, and both weight-eight deficits, force it directly by the capacity identity.

## Open-path enumeration

The D+1 class-disjoint blocks have deficit U, excess U−45, and at most 102−6W−U prescribed q seams. Their candidate spellings come from the complete bank through excess ten. Every join preserves the last 6−j letters of the source window and has only bad intermediate windows, as in [C993](../C993-5901-two-deficit-52-join-budgets/STATEMENT.md). The solver covers all three join multisets at each weight, rejects only class collisions and impossible remaining resource profiles, and never requires an exterior-ring match.

| Weight | Deficit | Candidate starts | Largest number reaching penultimate block over the three multisets | Complete paths |
| ---: | ---: | ---: | ---: | ---: |
| 7 | 53 | 70 | 0 | 0 |
| 7 | 54 | 680 | 0 | 0 |
| 7 | 55 | 1,386 | 0 | 0 |
| 8 | 53 | 309 | 0 | 0 |
| 8 | 54 | 1,100 | 20 | 0 |

In the longest surviving branch, weight eight and deficit 54, the join lengths 3,3,3,4,5 give 20 five-block prefixes but none can add the sixth and final block. All five cases were exhausted.

## Replay

Run `python3 verify.py` from an LF checkout with Python 3 and a GNU-compatible C++20 compiler. It regenerates the pinned ten-excess bank, checks the weight-seven incidence reduction, and reproduces every per-depth count for the fifteen endpoint searches without caps.
