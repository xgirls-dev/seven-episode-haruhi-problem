# Weight nine, eight long joins, U=46 (5,901 plays)

New branch following [C990](../certificates/C990-5901-weight-nine-eight-joins-u45/STATEMENT.md), which excludes U≤45 in this family. Capacity is C+q+7S=48−U=2, so S=0. The nine class-disjoint blocks have exact deficit 46, excess 11 and at most two q seams. Join multiset is seven T3, one T4. This tests necessary open-path conditions before any exterior-ring matching. No unrestricted bound change.

## Inputs and independent census

Regenerated complete cap-eleven bank with `research/dot/corridor-blocks.cpp` (3,641,065 rows; SHA-256 c88a348f6196db59ee696513c035b4a45e4305c3ebe6f03e48287843012235a1). From the 3,389,801 filtered rows, C990's unchanged `d8-hybrid.cpp` and C987's independent `audit-roots.py` agree on all 4,673 normalized starts, exactly and in order, from 1,596,516 admissible before reversal. Ordered census SHA-256 67cf0b37edc48a30e99014f611126473be51818e0bd947e51c3a9015deabe08c. The C985 literal control on cap-four bank matched the C990 expected nine-resource counter string (8 block depths in the control).

```sh
g++ -O3 -std=c++20 -Iresearch/dot research/dot/corridor-blocks.cpp -o banks
g++ -O3 -std=c++20 -Iresearch/dot certificates/C990-5901-weight-nine-eight-joins-u45/d8-hybrid.cpp -o exact
./banks 11 bank11.tsv
D8=1 ./exact bank11.tsv 46 census-bad > census.txt
python3 certificates/C987-5901-weight-nine-eight-joins/audit-roots.py 46 bank11.tsv > independent.txt
# For a half-open range (example):
D8=1 ./exact bank11.tsv 46 one-t4-bad 0 271 > shard.out 2> shard.err
python3 continuation/audit-weight-nine-eight-joins-u46-shard.py 0 271 census.txt shard.out shard.err
```

## Exact-only progress

02:12 UTC, Dec. 24: first attempt [0,4673) was capped at 235 s. Pinned log auditor credited the completed prefix [0,271), each with zero terminal paths. Root 271 was interrupted and receives no credit. See [exact replay ledger](weight-nine-eight-joins-u46-replayed-roots.tsv). **271/4,673** completed; next root 271. Remaining U46/U47/U48 unresolved.

02:22 UTC, Dec. 24: fresh bank and census rebuilt and both SHA-256 pins checked. Exact [271,332) completed (61 additional roots); 332/4,673 now excluded. Root 332 interrupted, no credit. Next ordinal 332. Overall range unchanged.

02:33 UTC, Dec. 24: root 332 hit the 235 s cap without a completed exclusion. Added [per-root budget patch](d8-u46-root-budget.patch) to the unchanged C990 runner and [skip-aware auditor](audit-weight-nine-eight-joins-u46-budget.py). The budget resets accumulated traversal counters and trace on a timeout; capped roots receive no credit. Two budgeted roots [0,2) matched the prior exact ledger; a one-second budget deferred 332 and finished 333–334, with both exact vectors matching a separate uncapped replay. Ledger now covers [0,332) and [333,335), 334/4,673. Next sweep begins 335, with 332 deferred for splitting. No global bound change.

02:42 UTC, Dec. 24: the three-second per-root budget sweep [335,4673) ran until the external cap. Exact log auditor credited 1,193 new starts, 43 individually capped, root 1571 interrupted. Completed ledger now 1,527/4,673. Attempted through 1571; next broad-sweep ordinal 1572. Deferred roots through 1571: 332, 358, 386, 417, 421, 427, 443, 468, 513, 519, 566, 570, 609, 615, 637, 660, 697, 698, 741, 746, 790, 795, 813, 841, 844, 885, 913, 936, 962, 987, 1025, 1040, 1173, 1187, 1213, 1267, 1328, 1344, 1349, 1350, 1429, 1430, 1517, 1518, 1571. Capped/interrupted work receives no credit. Global interval unchanged.

02:52 UTC, Dec. 24: the next three-second per-root budget sweep [1572,4673) credited 1,308 exact starts, deferred 40 individually capped roots, and interrupted root 2920 at the external cap. Completed ledger now 2,835/4,673. Attempted through 2920; next broad-sweep ordinal 2921. Deferred roots through 2920: 332, 358, 386, 417, 421, 427, 443, 468, 513, 519, 566, 570, 609, 615, 637, 660, 697, 698, 741, 746, 790, 795, 813, 841, 844, 885, 913, 936, 962, 987, 1025, 1040, 1173, 1187, 1213, 1267, 1328, 1344, 1349, 1350, 1429, 1430, 1517, 1518, 1571, 1593, 1638, 1657, 1658, 1755, 1760, 1778, 1799, 1802, 1804, 1837, 1995, 1998, 2006, 2023, 2043, 2047, 2078, 2092, 2111, 2122, 2208, 2220, 2248, 2368, 2376, 2381, 2472, 2473, 2522, 2523, 2618, 2619, 2709, 2713, 2725, 2873, 2875, 2881, 2897, 2920. No credit for any incomplete work. Global interval unchanged.

03:02 UTC, Dec. 24: the next three-second per-root budget sweep [2921,4673) credited 1,392 exact starts, deferred 46 individually capped roots, and interrupted root 4359 at the external cap. Completed ledger now 4,227/4,673. Attempted through 4359; next broad-sweep ordinal 4360. Deferred roots through 4359: 332, 358, 386, 417, 421, 427, 443, 468, 513, 519, 566, 570, 609, 615, 637, 660, 697, 698, 741, 746, 790, 795, 813, 841, 844, 885, 913, 936, 962, 987, 1025, 1040, 1173, 1187, 1213, 1267, 1328, 1344, 1349, 1350, 1429, 1430, 1517, 1518, 1571, 1593, 1638, 1657, 1658, 1755, 1760, 1778, 1799, 1802, 1804, 1837, 1995, 1998, 2006, 2023, 2043, 2047, 2078, 2092, 2111, 2122, 2208, 2220, 2248, 2368, 2376, 2381, 2472, 2473, 2522, 2523, 2618, 2619, 2709, 2713, 2725, 2873, 2875, 2881, 2897, 2920, 2947, 2962, 2982, 2994, 3080, 3095, 3186, 3194, 3196, 3197, 3279, 3280, 3324, 3325, 3381, 3382, 3451, 3519, 3537, 3568, 3612, 3623, 3625, 3626, 3689, 3690, 3757, 3760, 3761, 3864, 3867, 3904, 3996, 3999, 4039, 4042, 4047, 4048, 4096, 4105, 4147, 4215, 4222, 4275, 4282, 4295, 4359. No credit for any incomplete work. Global interval unchanged.

03:09 UTC, Dec. 24: broad sweep [4360,4673) finished, 300 exact additional roots, 13 individually capped. All 4,673 starts attempted, 4,527 exact exclusions. Deferred set consists of the following 146 roots: 332, 358, 386, 417, 421, 427, 443, 468, 513, 519, 566, 570, 609, 615, 637, 660, 697, 698, 741, 746, 790, 795, 813, 841, 844, 885, 913, 936, 962, 987, 1025, 1040, 1173, 1187, 1213, 1267, 1328, 1344, 1349, 1350, 1429, 1430, 1517, 1518, 1571, 1593, 1638, 1657, 1658, 1755, 1760, 1778, 1799, 1802, 1804, 1837, 1995, 1998, 2006, 2023, 2043, 2047, 2078, 2092, 2111, 2122, 2208, 2220, 2248, 2368, 2376, 2381, 2472, 2473, 2522, 2523, 2618, 2619, 2709, 2713, 2725, 2873, 2875, 2881, 2897, 2920, 2947, 2962, 2982, 2994, 3080, 3095, 3186, 3194, 3196, 3197, 3279, 3280, 3324, 3325, 3381, 3382, 3451, 3519, 3537, 3568, 3612, 3623, 3625, 3626, 3689, 3690, 3757, 3760, 3761, 3864, 3867, 3904, 3996, 3999, 4039, 4042, 4047, 4048, 4096, 4105, 4147, 4215, 4222, 4275, 4282, 4295, 4359, 4409, 4413, 4462, 4469, 4475, 4476, 4499, 4538, 4566, 4579, 4629, 4635, 4663. This is not family closure; only the completed roots count. Next targeted retry of deferred roots.
