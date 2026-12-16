# C991: Small long-join counts at weights seven and eight at 5,901 plays

**Claim.** At 5,901 plays, a shortest seven-symbol superpermutation with total long-join weight `W=7` needs at least four long joins. At `W=8`, it needs at least five. The following deficits are also impossible at these weights:

| Weight | Long joins | Excluded deficits within the capacity range |
| ---: | ---: | --- |
| 7 | 2 or 3 | All |
| 7 | 4 | 42–49 and 51 |
| 7 | 5 | 42, 43, and 45 |
| 8 | 2, 3, or 4 | All |
| 8 | 5 | 42–49 and 51 |
| 8 | 6 | 42 and 43 |

One join has weight at most four. These are exclusions of join budgets, not of the length 5,901. The unrestricted interval remains **5,901–5,905**.

## Capacity and block costs

Use `W=T_3+2T_4+3T_5+4T_6` and `D=T_3+T_4+T_5+T_6`. As in [C984](../C984-5901-long-join-weight/STATEMENT.md), `U ≥ 42`, and the capacity identity is
`U+C+q+7S+6W=102`.
Here `C` is the ordinary ring count, `q` counts prescribed endpoint merges, and `S` is the incidence resource in [the block census](../corridor-blocks/STATEMENT.md). There are `N ≤ S` nonordinary cycles. The total cost available at 5,901 is `U-30`; each long join consumes `5(j-3)` outside individual block excess. Define `E=U-30-5(W-D)`. Negative `E` is impossible.

If `S=0`, there are no exceptional cycles or incidence repetitions. Splitting the open path at its `D` long joins gives exactly `D+1` blocks with total deficit `U`, excess `E`, and at most `102-U-6W` endpoint merges.

For `S>0`, split into three types of nonordinary cycles, with counts `L,A,P` summing to at most `S`.

- Open each of the `L` cycles with a long join at one such join. Opening costs at least six beyond the long-join surcharge already counted, and all long cuts give `D+1` blocks across the original open path and those cycles. There must be `L ≤ D`.
- Open each of the `A` remaining cycles with a short A or B seam at that seam. Each contributes one additional block and costs at least one.
- The `P` remaining cycles use O and q only. If their combined deficit is `d_P`, their cost is at least `6P+2d_P`. When `P=0`, take `d_P=0`.

Consequently the `D+1+A` blocks must have combined deficit `U-d_P`, excess at most `E-6L-A-6P-2d_P`, and at most `102-U-6W-7S` q seams. Keeping repetitions inside the blocks while ignoring any additional incidence costs relaxes the problem, so an empty resource row remains an exclusion. Ignoring cycle closure and overlaps between blocks also only relaxes it.

The reproducer regenerates the complete bank through excess ten and counts its 654 distinct (`d, e, q`) profiles, including marked and repeating blocks. It convolves the profile set over the required number of blocks; no higher-excess profile is needed when `0 ≤ E ≤ 10`, by block nonnegativity. [cases.tsv](cases.tsv) is the complete resource-only table. It marks `E>10` untested, not excluded, and it leaves just one resource row for `W=7,D=3`: `U=60`.

## Closing the last weight-seven three-join row

At `W=7,D=3,U=60`, capacity forces `C=q=S=0`. Thus four class-disjoint blocks must have total deficit 60 and excess 10. The only eligible multiset of (`d,e`) profiles is two copies each of (`14,2`) and (`16,3`), with three available spellings per profile. Their class counts are 172 and 188 respectively. The three possible join multisets are lengths (`3,4,6`,`3,5,5`,`4,4,5`).

Normalize the first state to the identity. For each join length `j`, try every target state whose first `6-j` letters agree with the source's last `6-j` letters of its six-letter good window. This enlarged relation does not require bad intermediate windows. The independent tuple engine tries all four block positions, rejects only occupied-class collisions, and tracks the join and profile multiplicities exactly.

| Join lengths | Starts | After first join | After second join | Complete paths |
| --- | ---: | ---: | ---: | ---: |
| 3, 4, 6 | 6 | 247 | 0 | 0 |
| 3, 5, 5 | 6 | 41 | 0 | 0 |
| 4, 4, 5 | 6 | 45 | 0 | 0 |

Therefore the final `W=7,D=3` resource row is impossible too.

## Replay

Run `python3 verify.py` from an LF checkout with a GNU-compatible C++20 compiler. It checks the source and bank hashes, verifies every resource row, and replays the three endpoint searches with no caps.
