# C995: Weight eight with six long joins requires deficit at least 48 at 5,901 plays

**Claim.** At 5,901 plays, the family with weight eight and six long joins cannot have deficit 44, 45, 46, or 47. [C991](../C991-5901-weight-seven-eight-join-counts/STATEMENT.md) already rules out lower deficits in this family. Therefore this family requires deficit at least 48. The unrestricted interval remains **5,901–5,905**.

## Reductions and the exceptional-cycle branch

Using [C991](../C991-5901-weight-seven-eight-join-counts/STATEMENT.md), capacity reads C+q+7S=54−U. Thus S≤1 in the four deficits checked. The excess left after paying the long-join surcharge is E=U−40, between four and seven. The complete excess-seven bank has 34,350 spellings and no repetitions. Its maximum deficit by excess zero through seven is 4, 10, 14, 16, 16, 20, 22, 26; in particular d≤4+6e.

At S=0, the open path contains all six long joins and splits into seven class-disjoint blocks. Their required total deficit and excess are (U,E), and their total q seam count is at most 54−U.

At S=1 there is at most one nonordinary cycle.

- With none, the incidence rank is one. No individual block can repeat internally at this excess. Therefore one six-unit penalty is outside the block costs, charged either by a repetition across blocks or by unused incidence rank. If E≥6, this leaves at most one unit in seven blocks, whose deficit is at most 28+6=34; otherwise there is no nonnegative residual.
- A nonordinary cycle with a long join consumes six beyond its long-join surcharge when cut at that join. After all long cuts, it and the open path produce seven blocks, with the same upper bound 34.
- An O/q-only cycle of deficit d requires cost at least 6+2d. The budget forces d=0 and leaves the same insufficient amount for the open path.
- Otherwise the cycle opens at an A or B seam, costing one. With incidence rank zero, a cycle block of deficit d_c, excess e_c and q_c merged seams leaves the seven open-path blocks exact resources (U−d_c,E−1−e_c) and q at most 47−U−q_c. The verifier compares the closed-spelling bank against that exact resource test, without imposing cycle/path overlap.

There is no compatible closed spelling at U=45. At U=44,46,47 the only compatible spelling is 5A5A5A5A5, closing with A, with (d_c,e_c,q_c)=(0,0,0). The open path then has deficit U, exact excess E−1, and q at most 47−U. Its geometry can be tested without placing the cycle.

## Exact open-path test

The join multisets are five T3 and one T5, or four T3 and two T4. As in [C993](../C993-5901-two-deficit-52-join-budgets/STATEMENT.md), the target of a long join must preserve the overlap and have only bad intervening windows. There are 8, 44, and 296 such targets at lengths 3, 4, and 5. The verifier tries all admitted starting spellings from the normalized first state, all eligible join orders and targets, and every compatible block spelling. It rejects only class intersections and impossible remaining resource profiles. No exterior-ring placement is required for this exclusion.

| Deficit | S | Starting spellings | Largest number of five-block prefixes among the two multisets | Six-block prefixes | Complete paths |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 44 | 0 | 50 | 163 | 0 | 0 |
| 44 | 1 | 10 | 0 | 0 | 0 |
| 45 | 0 | 43 | 22 | 0 | 0 |
| 46 | 0 | 482 | 30,413 | 0 | 0 |
| 46 | 1 | 100 | 1,030 | 0 | 0 |
| 47 | 0 | 945 | 19,084 | 0 | 0 |
| 47 | 1 | 178 | 320 | 0 | 0 |

All searches finished. Run `python3 verify.py` from an LF checkout with Python 3 and a GNU-compatible C++20 compiler. The verifier regenerates and pins the bank, checks the possible short-cycle spellings independently, and compares the complete per-depth census for both join multisets in every branch, without caps.
