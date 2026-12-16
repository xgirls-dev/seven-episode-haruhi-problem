# At most nine units of long-join weight at 5,901 plays

**Claim.** In the exact corridor decomposition of a shortest 5,901-play seven-symbol superpermutation, let
`W = T3 + 2 T4 + 3 T5 + 4 T6`
be its long-join weight and let `D = T3 + T4 + T5 + T6` count the long joins. Then **W ≤ 9**. Additionally, if W = 9, then D ≥ 7, and D = 7 requires U ≥ 43. Here U denotes corridor deficit. These are exclusions of join budgets, not of the length 5,901. The unrestricted interval is still **5,901–5,905**.

## Reductions from the exact budget

[C974](../C974-corridor-5901-u42/STATEMENT.md) proves U ≥ 42 at 5,901. The [capacity identity](../../research/dot/u25-global-5902-coverage.md) is
`U + C + q + 7S + 6W = 102`.
Thus W ≤ 10, and S = 0 at W = 9 or 10. In the [incidence accounting](../corridor-blocks/STATEMENT.md), X = S − N ≥ 0, with N the number of nonordinary cycles and X the incidence cycle rank. Hence N = X = 0. All long joins are on the open path. Parallel incidences within that piece would give positive rank, so there are no repeated rotation-class slots apart from the prescribed q endpoint merges, and the D+1 blocks are mutually class-disjoint. Only ordinary rings may occur outside the path.

At length 5,901 the total excess is U − 30. Cutting the D long joins leaves block excess
`e = U − 30 − 5(W − D) ≥ 0`.

* If W = 10, then U = 42 and C = q = 0. The bound e ≥ 0 forces D ≥ 8. [C976](../C976-ten-t3-5901/STATEMENT.md) excludes D = 10 (all T3). [C975](../C975-one-t4-5901/STATEMENT.md) excludes D = 9 (eight T3 and one T4). D = 8 leaves nine blocks with total (U,e) = (42,2), and exactly two cases: six T3 and two T4, or seven T3 and one T5.
* If W = 9, then U ≤ 48 and e ≥ 0 forces D ≥ 6. For D = 6, one has U = 45+e and 0 ≤ e ≤ 3. The complete [low-excess census](../corridor-blocks/counts.tsv) bounds each block’s deficit by `4 + 6e_i` at these four values of its excess `e_i` (the exact maxima are 4, 10, 14, 16). Seven blocks therefore have U ≤ 28+6e < 45+e. For D = 7 and U = 42, eight blocks have e = 2 in total. No block of excess at most two contains a B or q seam, and no repetitions occur. Thus q = 0 and C = 6. The two join patterns are five T3 and two T4, or six T3 and one T5. The path-only test below overestimates what could be completed by exterior rings.

## Endpoint-only search

Regenerate the complete block bank through excess two from the pinned corridor-block generator. It has 65 spellings and 20 resource profiles. Count multiplicities in the ordered resource recurrence: nine blocks have 32,175 ordered spelling tuples at (42,2), before geometry. This count is not the number of viable paths.

Normalize the first good state to 0123456 (the last symbol is the missing one). For a join of length j, every actual target starts with the last 6−j letters of the source's six-letter window. The verifier permits **every** completion of that prefix to a good state, whether or not the intermediate windows or the shorter overlaps are legal. There are 24, 120, and 720 targets for lengths three, four, and five. This deliberately enlarged join relation suffices for exclusion. A positive result in it alone would not be a valid playlist.

At each step, the search tries each join length still required, every endpoint of that type and each spelling whose remaining resources can still be completed. It rejects a collision only when a new block uses a rotation class already used by the path. The resource recurrence ignores geometry, so it cannot discard a feasible completion. The supplied Python checker independently spells the blocks on tuples, computes classes by canonical cyclic rotations, and replays the endpoints without the C++ geometry table. Both traversals agree at every search depth for all four cases and three nonzero controls.

| W | D | (T3,T4,T5) | First blocks | Admitted after seven joins | Complete paths |
| --- | --- | --- | ---: | ---: | ---: |
| 10 | 8 | (6,2,0) | 30 | 0 | 0 |
| 10 | 8 | (7,0,1) | 30 | 0 | 0 |
| 9 | 7 | (5,2,0) | 10 | 0 | 0 |
| 9 | 7 | (6,0,1) | 10 | 0 | 0 |

All searches ran to completion. Together with C975 and C976 this rules out W = 10 entirely. Other W = 9 cases and lower join weights are not excluded by this certificate.

## Replay

Run `python3 certificates/C984-5901-long-join-weight/verify.py` from an LF checkout with Python 3 and a GNU-compatible C++20 compiler. It verifies the source checksums, regenerates the bank, checks the low-excess scalar bound, compares every depth and terminal count from both engines, and requires no paths in any target run. No search caps are used in the verifier.
