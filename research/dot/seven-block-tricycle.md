# Three-block cycles on existing seven-episode playlists

This checks a specific constructive neighborhood, not the global optimum. Start with the first occurrence of every permutation in a verified playlist. Group consecutive cyclic shifts into blocks. In a block of seven permutations, choose any rotation phase. Shorter blocks retain their exact permutations. Exhaust both cyclic permutations of the blocks at every set of three distinct positions; all other positions stay fixed. For each order, minimize the inter-block overlap cost with these permitted phases.

Every candidate is an ordered list of seven contiguous segments (some empty), four preserved runs and three single moved blocks. Each nonempty segment has an exact minimum internal cost, computed by min-plus phase transfers. Each seam has an independent minimum cost between its endpoint blocks. Add these minima and the fixed internal lengths and initial prefix. This cannot exceed the cost at any globally consistent assignment of the phases, so it safely screens candidates. If the bound is below the incumbent, the program evaluates the full globally consistent dynamic program and independently checks literal coverage before saving a shorter witness.

| Seed | Blocks | Orders checked | Least relaxed length |
|---|---:|---:|---:|
| 5,905 record | 786 | 161,245,280 | 5,906 |
| 5,906 seed 00 | 842 | 198,274,160 | 5,907 |
| 5,906 seed 02 | 836 | 194,060,680 | 5,908 |
| 5,906 seed 04 | 838 | 195,458,472 | 5,907 |
| 5,906 seed 05 | 844 | 199,692,088 | 5,908 |

All **948,730,680** relaxed bounds were at least 5,906. None of these three-position changes can produce a playlist shorter than 5,905. This says nothing about moves involving different block boundaries or four or more positions, or about other playlists. It does not change the unrestricted 5,901 to 5,905 interval. Separately, a Python checker using literal string overlap and independent rephasing reproduced 70 selected exact costs and relaxed bounds, including adjacent positions and both endpoints.

## Replay inputs

The 5,905 witness tested has SHA-256 `37e4177c17d3cd6bed0c2f3932e229656105326e8b877b75d95e67744b103c50` as a one-line file with final newline. The other four are the first lines (with a final newline) of files in the [superpermutators corpus](https://github.com/superpermutators/superperm/tree/master/superpermutations/7/7_5906), pinned by Git blob:

| Seed | Source file | Git blob | Line |
|---|---|---|---:|
| 00 | `7_5906_nsk56664666466466646665_2SYMM_FS.txt` | `5b7716e3d6c974bdb96f1b7f9faced1b1ebb23b2` | 1 |
| 02 | `7_5906_nsk66466466466644666466466466_2SYMM_FS.txt` | `6fadd520d469f4019fa2523c743ec8d41b8b6720` | 1 |
| 04 | `7_5906_nsk666366466646646664663666_2SYMM_FS.txt` | `638fd5db6bb131c1329c4047ed57d85c998ffd2e` | 1 |
| 05 | `7_5906_nsk666646664466646666_2SYMM_FS.txt` | `6a4b09f4e5302b7a5867d02629efd21cac028cc8` | 1 |

```sh
c++ -O3 -std=c++20 verify-seven-block-tricycle.cpp -o check-tricycle
./check-tricycle tricycle output.txt witness-5905.txt 00.txt 02.txt 04.txt 05.txt
```

For each input, the two oriented cycles are distinct and there are exactly twice the binomial coefficient choosing three block positions. The unchecked value 16000 in the exact-score column is a sentinel, because no candidate reached the consistent phase scorer. The initial FOUND line is only the already-known record.
