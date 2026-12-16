# C993: Two deficit-52 join budgets at 5,901 plays are impossible

**Claim.** At 5,901 plays, the families with four long joins at weight seven and five at weight eight cannot have deficit 52. With [C992](../C992-5901-two-deficit-50-join-budgets/STATEMENT.md), each now requires deficit at least 53. The unrestricted interval remains **5,901–5,905**.

## Reductions

Use [C991](../C991-5901-weight-seven-eight-join-counts/STATEMENT.md)'s cost decomposition. For either budget, the seven units left after the long-join surcharge are 52−30−5(3)=7. The excess-seven bank contains 34,350 spellings, none with an internal repetition. For each excess e from zero to seven, the largest possible deficit is respectively 4, 10, 14, 16, 16, 20, 22, and 26. In particular d≤4+6e.

The capacity at weight eight gives C+q+7S=2. Consequently S=0. Six class-disjoint blocks on the open path must have combined deficit 52, excess seven, and at most two q seams. Their resources admit 30 profiles and 165 candidate starting spellings.

At weight seven, C+q+7S=8, so S is either zero or one. When S=0, five mutually class-disjoint blocks must have combined deficit 52, excess seven, and at most eight q seams. The resource test leaves 14 profiles and 58 starting spellings.

For S=1 at weight seven, q≤1 and there is at most one nonordinary cycle. If there is none, the incidence rank is one. No individual block can have a repetition within excess seven. Therefore the rank unit costs six outside the five block excesses, either from a repeated class across cuts or from the unused incidence-rank term. The block deficit is then at most 20+6(7−6)=26, a contradiction.

If there is a nonordinary cycle containing a long join, opening it consumes six additional units and gives the same five-block bound. If it has only O and q, and deficit d_c, it costs at least 6+2d_c. Thus d_c=0 since the total budget is seven, and the open path still has deficit at most 26. In the remaining case, open the cycle at a short A/B seam. This uses one unit beyond the corresponding block excess. Check the cycle's literal closing seam against the bank and the remaining resources of five open blocks. The only possible cycle block is the zero-deficit, zero-excess, zero-q spelling 5A5A5A5A5, closing with A. Since the incidence rank is now zero, the five open blocks have exact excess six, deficit 52, and at most one q seam. There are five possible profiles and 14 starting spellings. The search below does not check overlap with that cycle.

## Exhaustive endpoint checks

A long join of length j must preserve the final 6−j letters of the source window as the initial letters of the target window. In the exact corridor decomposition, every intermediate six-letter window is bad (repeats a letter). For each j, the verifier constructs all targets with the required overlap and only bad intermediates, allowing 8, 44, 296, and 2,312 targets for j=3, 4, 5, and 6 respectively. An admissible block's class mask is obtained by spelling it directly and changing the phase by symbol relabeling. Only actual class overlaps and impossible remaining numerical profiles cause pruning. Geometry outside the open path is not used.

| Weight and branch | Long-join lengths | Starts | After one join | After two | After three | After four | After five |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 7, S=0 | 3,3,3,6 | 58 | 35,430 | 620 | 0 | 0 | n/a |
| 7, S=0 | 3,3,4,5 | 58 | 8,257 | 1,098 | 0 | 0 | n/a |
| 7, S=0 | 3,4,4,4 | 58 | 470 | 36 | 0 | 0 | n/a |
| 7, S=1 and short-seam cycle | 3,3,3,6 | 14 | 1,731 | 4 | 0 | 0 | n/a |
| 7, S=1 and short-seam cycle | 3,3,4,5 | 14 | 422 | 20 | 0 | 0 | n/a |
| 7, S=1 and short-seam cycle | 3,4,4,4 | 14 | 19 | 0 | 0 | 0 | n/a |
| 8, S=0 | 3,3,3,3,6 | 165 | 345,272 | 268,016 | 2,770 | 0 | 0 |
| 8, S=0 | 3,3,3,4,5 | 165 | 70,251 | 265,984 | 4,918 | 0 | 0 |
| 8, S=0 | 3,3,4,4,4 | 165 | 5,038 | 11,449 | 585 | 0 | 0 |

Each search finished with no admissible complete path.

Run `python3 verify.py` from an LF checkout with Python 3 and a GNU-compatible C++20 compiler. It regenerates the pinned bank, checks the short-seam cycle census, and reproduces all rows without search caps.
