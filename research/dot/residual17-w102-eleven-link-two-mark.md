# No two marked chains can complete the eleven-link W102 lane

This continues the [single-mark proof](residual17-w102-eleven-link-single-mark.md). Retained weight 102 and value 35 with eleven weight-four links require twelve disjoint chains, 36 holes and 126 rows. For a chain define shortfall as (5+2h-r). Total shortfall is six, and a chain with positive shortfall is called marked. The other chains have zero shortfall and even holes.

With exactly two marks their shortfalls are (1+5, 2+4,) or (3+3). Their hole parities agree because the total hole count is even. The (1+5) odd pair is impossible by the single-chain cap (odd holes require shortfall at least two). The five remaining types are therefore exhaustive. For equal marks we can defer either one, and the search covers every position of the deferred chain.

## Exact check

For each type, defer the mark of larger shortfall, and enumerate normalized runs on either side with zero or one copy of the smaller mark. Check every member of the normalized chain catalogue, the twenty-four allowed embeddings at each internal weight-four join, and actual class disjointness. Contiguous subruns also must satisfy the pinned row cap for their number of chains and holes. This is a necessary upper bound, so it never removes a valid completion.

For every position of the deferred mark, embed it in the left exit frame (or normalize it at the left endpoint). The right run must use the missing holes, the correct number of smaller marks, and exactly the complementary circular-class mask. Fix the first three symbols of that right run according to the deferred exit. Relative locations of those three symbols canonically partition the 720 circular classes into 30 bins of size 24. Relabeling carries the same counts between frames. A right mask with the wrong bin counts cannot match. When the counts agree, the verifier checks exact mask equality under all 24 allowed right relabelings. Empty left or right runs are included.

Each case was replayed with bit and literal occupancy. The right signature is computed by popcounts or by counting the individual class bins. The controls check all 5,040 relabelings of each of the 720 circular classes preserve the cyclic offsets of those three labels. The outputs were identical:

| Two marks | Hole parity | Left/deferred placements tested | Disjoint partial placements | Matching right masks |
|---|---|---:|---:|---:|
| 1 + 5 | even | 369,981,048 | 44,432 | 0 |
| 2 + 4 | even | 234,476,616 | 33,540 | 0 |
| 2 + 4 | odd | 84,252,144 | 11,386 | 0 |
| 3 + 3 | even | 151,487,211 | 21,981 | 0 |
| 3 + 3 | odd | 39,364,896 | 14,344 | 0 |

All 125,683 disjoint partial placements failed the necessary right-bin test. Together with the one-mark proof, the eleven-link lane now requires at least three marked chains. This is six typed exclusions in this lane, not a closure of the lane or a change to the unrestricted length bound.

## Replay

From the repository root, with the same pinned D/RX tables as the exact-shortfall verifier:

```sh
p=research/dot
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt grid.txt
c++ -O3 -std=c++20 "$p/verify-residual17-w102-eleven-link-two-mark.cpp" -o check-two-mark
node "$p/verify-residual17-w102-eleven-link-two-mark.js" grid.txt ./check-two-mark
```
