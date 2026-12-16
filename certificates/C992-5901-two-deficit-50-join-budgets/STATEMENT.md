# C992: Two deficit-50 join budgets at 5,901 plays are impossible

**Claim.** At 5,901 plays, the combinations weight seven with four long joins and weight eight with five long joins cannot have corridor deficit 50. Together with [C991](../C991-5901-weight-seven-eight-join-counts/STATEMENT.md), each family requires deficit at least 52. The unrestricted interval remains **5,901–5,905**.

## Reducing both cases to small block banks

The accounting is that of [C991](../C991-5901-weight-seven-eight-join-counts/STATEMENT.md). Capacity at deficit 50 gives C+q+7S=10 at weight seven and C+q+7S=4 at weight eight. At both weights the excess available to blocks and nonordinary cycle costs, after the long-join surcharge, is 50−30−5(3)=5.

At weight eight, S is zero, hence there are no nonordinary cycles, incidence repetitions, or class intersections within the open piece beyond q endpoint merges. The five long joins divide it into six mutually class-disjoint blocks.

At weight seven, S is zero or one. Suppose S=1:

- If there is no nonordinary cycle, the incidence rank X is one. The complete excess-five census has no internally repeating block. The rank unit therefore costs six outside the block excesses: it is either a repeated class across two blocks of the open piece or is charged by the remaining incidence-rank term. The budget is only five.
- If there is one nonordinary cycle, a long join in it would cost at least six beyond the long-join surcharge, and an O/q-only cycle would cost at least six. In the remaining case, opening the cycle at a short A/B seam consumes at least one unit and gives a sixth block. Each block of excess e≤5 has deficit at most 4+6e. Thus total deficit is at most 24+6(5−1)=48, a contradiction.

So S is zero here as well. Four long joins split the open piece into five class-disjoint blocks. Since their total excess is five and total deficit is 50, every block must attain equality in d≤4+6e. The census has equality only at e=0 or e=1 in this range. Consequently all five blocks have (d,e,q)=(10,1,0), with two possible spellings.

For the weight-eight family, the resource recurrence uses six blocks with total deficit 50, total excess five, and at most four q seams. It admits 20 spellings as potential starts. The eight possible profiles (d,e,q), with their spelling counts, are (0,0,0):1; (2,0,0):1; (4,0,0):1; (6,1,0):4; (8,1,0):3; (10,1,0):2; (12,2,0):5; and (14,2,0):3. In particular there are no q seams in this family.

## Endpoint search

The tuple search follows [C991](../C991-5901-weight-seven-eight-join-counts/STATEMENT.md). Normalize the first state to 0123456, with the last symbol the missing one. For a join of length j, allow all target good states whose first 6−j letters equal the source window's last 6−j letters, without requiring bad intermediate windows. This enlarged relation can only add possibilities. Each valid block mask is computed directly from its spelling and relabeled into the chosen phase; a collision with an occupied rotation class rejects the child. The remaining resource test ignores overlaps and is therefore also a relaxation.

| Weight | Long-join lengths | Starts | After one join | After two joins | After three joins | After four joins | After five joins |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 7 | 3,3,3,6 | 2 | 146 | 0 | 0 | 0 | n/a |
| 7 | 3,3,4,5 | 2 | 31 | 0 | 0 | 0 | n/a |
| 7 | 3,4,4,4 | 2 | 3 | 0 | 0 | 0 | n/a |
| 8 | 3,3,3,3,6 | 20 | 24,506 | 2,489 | 0 | 0 | 0 |
| 8 | 3,3,3,4,5 | 20 | 4,574 | 4,687 | 14 | 0 | 0 |
| 8 | 3,3,4,4,4 | 20 | 205 | 196 | 8 | 0 | 0 |

Every traversal ran to exhaustion and found no complete path. Neither family needs an exterior-ring test.

## Replay

Run `python3 verify.py` from an LF checkout with a GNU-compatible C++20 compiler. It pins the source and block-bank hashes, regenerates the complete excess-five bank, checks each reduction against the bank, and verifies every depth count for the six searches. No search caps are used.
