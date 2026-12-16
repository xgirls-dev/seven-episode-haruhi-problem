# Weight-nine eight-join paths at deficit 42 and 5,901 plays

**Claim.** At 5,901 plays, a shortest solution with long-join weight W = 9 must have corridor deficit U ≥ 43. The new search excludes U = 42 with seven T3 joins and one T4, the eight-long-join case at this weight. The unrestricted interval is **5,901–5,905**.

## Reduction

Use the [capacity and incidence reductions](../C984-5901-long-join-weight/STATEMENT.md). At weight nine, the capacity identity gives q+C=48−U and S=0, so all joins at length three or greater occur on the single open path. There are no exceptional cycles and no repeated class slots beyond prescribed q merges. The only eight-join multiset of weight nine contains seven T3 joins and one T4. The path has nine mutually class-disjoint blocks and ordinary exterior rings. At U=42 its blocks have total excess U−30−5=7, with at most six q seams; the five-unit surcharge is for T4. We check the open path before any exterior-ring test.

This completes the deficit-42 row across weight-nine join counts. [C984](../C984-5901-long-join-weight/STATEMENT.md) and [C986](../C986-5901-weight-nine-seven-joins/STATEMENT.md) exclude seven or fewer long joins at this weight. Nine long joins at weight nine are all T3; [C977–C983](../C983-nine-t3-5901-q1/STATEMENT.md) exclude the deficit-42 case for every seam count. No more than nine long joins fit at weight nine. [C974](../C974-corridor-5901-u42/STATEMENT.md) already excludes U < 42.

## Reversal and normalized mask search

Through excess seven, the [complete corridor block bank](../corridor-blocks/STATEMENT.md) has 34,350 spellings. Exact deficit, excess and q upper-bound accounting allows 16,188 possible first spellings before symmetry. Use [the reversal argument of C986](../C986-5901-weight-nine-seven-joins/STATEMENT.md) with nine blocks. Rank block profiles by spelling multiplicity, breaking ties lexicographically, and choose an orientation whose first rank is at most its last. The search checks reflection of all good states, class equivalences, strand moves, q seams and join edges. A second census using both ends and seven interior block profiles verifies every admitted starting spelling: 360 after reversal.

After each allowed prefix, try every required join and every resource-admissible block in its new phase. The checker allows all targets with bad intermediate windows (8 for T3 and 44 for T4), a necessary condition by the [corridor definition](../../research/dot/README.md#november-28-2026-exact-corridor-accounting). Each spelling is walked directly from the identity to obtain its mask and endpoint. To test a block at a different start, the occupied mask is relabeled to that start's normalized alphabet. This relabeling is bijective on classes. The intersection of the normalized masks in a group of candidates can only reject the group if a class common to all its members is already occupied. The exact pairwise mask test is still used for every candidate not rejected as a group. Accepted masks and endpoint labels are transported back to the original alphabet. The verifier samples these transformations against literal walks, and checks all used phases on a smaller literal-search control.

Every one of the 360 permitted starts was exhausted. The search reached 2,654 eight-block prefixes, but not a single full nine-block path. No exterior-ring analysis or unverified capped prefix is used in the exclusion.

## Replay

Run `python3 certificates/C987-5901-weight-nine-eight-joins/verify.py` from an LF checkout with Python 3 and a GNU-compatible C++20 compiler. It checks the source hashes, regenerates the bank, verifies the resource census by both methods, and compares the per-root log digest and terminal counts. The `--smoke` mode verifies the census and the literal-search control without replaying the target search. Full replay has no node or time cap.
