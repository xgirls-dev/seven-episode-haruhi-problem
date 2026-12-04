# Exclude the 12-link, weight-102 kernel cell

A sequence with 12 weight-4 links and 30 holes cannot have value at least 35 (at least 125 rows). This excludes one kernel cell of the cost-137 search, not the full cost level. More generally, there is no sequence of 13 consecutive chains in which every chain has one of the exact (holes, rows) pairs (0,5), (2,9), (4,13).

## Reduction

Use the sequence model and valid table D from [Halfar's written proof, Sections 1.1–1.2](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/PROOF_5901.md). Cut the sequence at each weight-4 link in turn. After chain i, the row caps of the pieces are D[i−1,a] and D[12−i,30−a], where a is the number of prefix holes. The sum of the weights of the two pieces is 96, so every cell used is within the established table's weight range. For each cut, every a for which the two row caps sum to at least 125 is even. This is a check over twelve cuts and 31 integer levels. All thirteen individual chains therefore have an even number of holes.

At each even h from 0 to 30 the one-chain row cap is at most 5+2h, with equality only for h=0,2,4. Over the thirteen chains that sums to 125. The putative sequence must attain equality on every chain, leaving only the three pairs above.

## Exact search

The first block entry is normalized to 0123456 by relabeling. Enumerate rows of lengths 1 to 6 via the weight-2 row step, then connect rows inside chains with exact weight 3 and reject repeated classes. For the three saturated pairs there is precisely one normalized chain each. Compare catalogue construction with and without interval pruning. For each chain join, enumerate the next block entry at exact weight 4 from the preceding exit. Relabel the chosen normalized chain by that entry, then reject any overlap in visited classes. The generator independently checks the exact weight-4 successor lists by prefix lookup and minimal overlap. Bitmask and literal occupancy implementations agree.

Without using the 30-hole total or any word grammar, live prefixes by depth 0 to 13 are `1, 3, 18, 75, 256, 613, 1293, 2292, 3172, 4408, 3776, 736, 400, 0`. The search visits 1,227,027 placements, and none reaches depth 13. An additional check imposing the 30-hole total and the four-chain cap dies at depth 9, but it is not needed for the result.

```sh
node research/dot/verify-defect17-twelve-link-kernel.js capD.txt
```

Use Halfar's [pinned capD.txt](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt). The verifier checks its Git blob hash. The unrestricted interval remains 5,901–5,905 plays.
