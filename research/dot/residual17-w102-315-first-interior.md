# First-interior exterior exclusions and checkpoint

Scope: cost-137 W102/V35, H48/R128, one open nonborrowed chain, nine links, marked even shortfalls 3+15 and eight saturated chains. Here the heavier chain occupies **position 1**, counting positions from zero, and reversal covers its mirror. Nothing here settles another interior position, a different typed family, or the overall 5,901–5,905 interval.

## Replayable exclusions in this commit

| Light, heavy holes | Arithmetic profiles | Obstruction |
|---|---:|---|
| (16, 32) | 2 | No right exterior |
| (14, 34) | 2 | No right exterior |
| (12, 36) | 2 | No right exterior |
| (10, 38) | 2 | No right exterior |
| (8, 40) | 2 | No right exterior |
| (6, 42) | 2 | No right exterior |
| (4, 16) | 30 | No right exterior |
| (2, 18) | 32 | No right exterior |
| (0, 20) | 32 | No right exterior |
| (16, 30) | 40 | No right exterior |
| (14, 32) | 40 | No right exterior |
| (12, 34) | 40 | No right exterior |
| (6, 16) | 144 | No right exterior |
| (4, 18) | 190 | No right exterior |
| (0, 22) | 192 | No right exterior |
| (2, 20) | 192 | No right exterior |
| (8, 16) | 474 | No right exterior |
| (16, 28) | 249 | No disjoint join among 6,773,760 left placement checks across 448 right exteriors |

From the repository root, run:

```sh
node research/dot/verify-residual17-w102-315-first-interior.cjs
```

The collector checks the exact cap and overlay blobs already in this directory. It enumerates arithmetic profiles with all contiguous-window caps, constructs the right exterior with its first permutation normalized, and matches the literal and bit geometry counts and multiplicities. If no right exterior exists the case is impossible regardless of the left or middle. For (16,28) it also exhausts all relative alphabet placements of the left exterior and rejects every join for a repeated rotation class. The verifier rejects a capped run.

## Separate replay checkpoints

The following entries are a progress record, **not replayable from this commit**. Their corresponding certificate archives are separate from the files above.

| Slice | Checked result |
|---|---|
| Heavier chain at an endpoint | 38 supported hole pairs excluded, including the 35 already supported by the [preceding public endpoint replay](residual17-w102-nine-link-315-even-2-42.md) and its predecessors. Three additional archives are not included here. |
| First interior, (8,38) | 51,200 exterior placements, 400 joint boundary-and-mask orbits, all excluded (233 by two-sided reachability and 167 by terminal-aware phase flow). |
| First interior, (10,36) | 124,160 exterior placements, 970 orbits, all excluded (512 by reachability and 458 by phase flow). |
| First interior, (6,40) | At the checkpoint, 364,544 of 418,560 placements excluded; 54,016 remained open. |

For interior phase flow the missing middle is still a single path of rows, with both its attachment seams specified. Root and terminal sets are determined by the two exterior permutations. The phase proof charges at most one unit per row, with terminal allowance enforced only at legal exits. The range for the unrestricted problem does not change.
