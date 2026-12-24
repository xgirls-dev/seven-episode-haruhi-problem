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

03:13 UTC, Dec. 24: tested [root-list dispatcher](d8-u46-root-list.patch) and [list auditor](audit-weight-nine-eight-joins-u46-list.py) on noncontiguous list 0,332,333,334 with a one-second budget. Three completed roots match direct vectors exactly; root 332 was skipped, without credit. A ten-second root-list pass over the 146 deferred roots credited ten additional exact starts, capped twelve, and interrupted 813 at 180 s. Ledger 4,537/4,673, 136 remaining. Resume this ten-second pass at the first deferred ordinal >813. Remaining roots: 332, 358, 427, 443, 519, 615, 637, 660, 697, 698, 746, 795, 813, 841, 844, 885, 913, 936, 962, 987, 1025, 1040, 1173, 1187, 1213, 1267, 1328, 1344, 1349, 1350, 1429, 1430, 1517, 1518, 1571, 1593, 1638, 1657, 1658, 1755, 1760, 1778, 1799, 1802, 1804, 1837, 1995, 1998, 2006, 2023, 2043, 2047, 2078, 2092, 2111, 2122, 2208, 2220, 2248, 2368, 2376, 2381, 2472, 2473, 2522, 2523, 2618, 2619, 2709, 2713, 2725, 2873, 2875, 2881, 2897, 2920, 2947, 2962, 2982, 2994, 3080, 3095, 3186, 3194, 3196, 3197, 3279, 3280, 3324, 3325, 3381, 3382, 3451, 3519, 3537, 3568, 3612, 3623, 3625, 3626, 3689, 3690, 3757, 3760, 3761, 3864, 3867, 3904, 3996, 3999, 4039, 4042, 4047, 4048, 4096, 4105, 4147, 4215, 4222, 4275, 4282, 4295, 4359, 4409, 4413, 4462, 4469, 4475, 4476, 4499, 4538, 4566, 4579, 4629, 4635, 4663. No global bound change.

03:22 UTC, Dec. 24: ten-second retry list of 123 deferred ordinals >813 credited 17 exact roots, capped 15, and interrupted 1837. Ledger 4,554/4,673, 119 remaining. Continue the current pass at first missing ordinal >1837; remaining set: 332, 358, 427, 443, 519, 615, 637, 660, 697, 698, 746, 795, 813, 885, 936, 962, 1173, 1187, 1328, 1344, 1350, 1430, 1517, 1518, 1657, 1658, 1760, 1804, 1837, 1995, 1998, 2006, 2023, 2043, 2047, 2078, 2092, 2111, 2122, 2208, 2220, 2248, 2368, 2376, 2381, 2472, 2473, 2522, 2523, 2618, 2619, 2709, 2713, 2725, 2873, 2875, 2881, 2897, 2920, 2947, 2962, 2982, 2994, 3080, 3095, 3186, 3194, 3196, 3197, 3279, 3280, 3324, 3325, 3381, 3382, 3451, 3519, 3537, 3568, 3612, 3623, 3625, 3626, 3689, 3690, 3757, 3760, 3761, 3864, 3867, 3904, 3996, 3999, 4039, 4042, 4047, 4048, 4096, 4105, 4147, 4215, 4222, 4275, 4282, 4295, 4359, 4409, 4413, 4462, 4469, 4475, 4476, 4499, 4538, 4566, 4579, 4629, 4635, 4663. No global bound change.

03:32 UTC, Dec. 24: ten-second retry list of 90 deferred ordinals >1837 credited 17 exact roots, capped 14, and interrupted 2962. Ledger 4,571/4,673, 102 remaining. Continue the current pass at first missing ordinal >2962; remaining set: 332, 358, 427, 443, 519, 615, 637, 660, 697, 698, 746, 795, 813, 885, 936, 962, 1173, 1187, 1328, 1344, 1350, 1430, 1517, 1518, 1657, 1658, 1760, 1804, 1837, 2006, 2023, 2092, 2208, 2220, 2368, 2376, 2381, 2473, 2523, 2618, 2619, 2725, 2897, 2962, 2982, 2994, 3080, 3095, 3186, 3194, 3196, 3197, 3279, 3280, 3324, 3325, 3381, 3382, 3451, 3519, 3537, 3568, 3612, 3623, 3625, 3626, 3689, 3690, 3757, 3760, 3761, 3864, 3867, 3904, 3996, 3999, 4039, 4042, 4047, 4048, 4096, 4105, 4147, 4215, 4222, 4275, 4282, 4295, 4359, 4409, 4413, 4462, 4469, 4475, 4476, 4499, 4538, 4566, 4579, 4629, 4635, 4663. No global bound change.

03:42 UTC, Dec. 24: ten-second retry list of 58 deferred ordinals >2962 credited 15 exact roots, capped 16, and interrupted 3999. Ledger 4,586/4,673, 87 remaining. Continue the current pass at first missing ordinal >3999; remaining set: 332, 358, 427, 443, 519, 615, 637, 660, 697, 698, 746, 795, 813, 885, 936, 962, 1173, 1187, 1328, 1344, 1350, 1430, 1517, 1518, 1657, 1658, 1760, 1804, 1837, 2006, 2023, 2092, 2208, 2220, 2368, 2376, 2381, 2473, 2523, 2618, 2619, 2725, 2897, 2962, 3080, 3095, 3194, 3197, 3280, 3325, 3382, 3537, 3568, 3623, 3626, 3690, 3757, 3760, 3761, 3864, 3999, 4039, 4042, 4047, 4048, 4096, 4105, 4147, 4215, 4222, 4275, 4282, 4295, 4359, 4409, 4413, 4462, 4469, 4475, 4476, 4499, 4538, 4566, 4579, 4629, 4635, 4663. No global bound change.

03:51 UTC, Dec. 24: ten-second retry list of 26 deferred ordinals >3999 finished with 19 exact roots and seven capped. The ten-second deferred pass is complete (a few externally interrupted roots remain); exact ledger 4,605/4,673, 68 remaining. Next targeted larger-budget replay or split. Remaining set: 332, 358, 427, 443, 519, 615, 637, 660, 697, 698, 746, 795, 813, 885, 936, 962, 1173, 1187, 1328, 1344, 1350, 1430, 1517, 1518, 1657, 1658, 1760, 1804, 1837, 2006, 2023, 2092, 2208, 2220, 2368, 2376, 2381, 2473, 2523, 2618, 2619, 2725, 2897, 2962, 3080, 3095, 3194, 3197, 3280, 3325, 3382, 3537, 3568, 3623, 3626, 3690, 3757, 3760, 3761, 3864, 3999, 4047, 4048, 4413, 4475, 4476, 4579, 4635. No global bound change.

03:54 UTC, Dec. 24: first thirty-second targeted retry credited root 427, deferred 332, 358, 443 and 519 again; 615 interrupted at external cap. Ledger 4,606/4,673, 67 remaining. Next try splitting expensive roots by all 52 literal first-bridge keys to preserve partial progress; larger-budget pass may resume later. No global bound change.

04:00 UTC, Dec. 24: added [first-series patch](d8-u46-first-series.patch) and [independent literal-key auditor](audit-weight-nine-eight-joins-u46-first-series.py). Control root 333: all 52 exact first keys, summed depth 2–9 and counted depth 1 once, matching the original direct root vector `(1,3434,1082,423,31,0,0,0,0)`. Root 332 (bank offset 354502) then completed [37/52 exact first bridges](weight-nine-eight-joins-u46-332-first-coverage.tsv), 15 capped: `3:2,3:3,3:4,3:6,4:6,4:12,4:13,4:16,4:19,4:26,4:27,4:32,4:33,4:38,4:39`. Occupied-class-set relabeling test for this root has 52 singleton orbits, so this route yields no symmetry credit. No root exclusion yet; 4,606/4,673. Continue exact retry only on the 15 uncovered first keys.

04:04 UTC, Dec. 24: fifteen-second retry excluded 13 of the 15 deferred first bridges, leaving only T3 keys 2 and 3 (50/52 exact). Sixty-second individual retries of both capped, with no new credit. Next split the remaining two by the second spelling's literal filtered bank index. No global bound change, root 332 still open.

04:11 UTC, Dec. 24: validated [second-bank series patch](d8-u46-second-series.patch) and [interval auditor](audit-weight-nine-eight-joins-u46-second-series.py) on root 332, bridge 4:0. Four disjoint slices matched the exact direct vector, including all second-index counts. For bridge 3:2 (target 12), all 34 intervals over [0,3389801) finished exactly; the [second ledger](weight-nine-eight-joins-u46-332-3-2-second-coverage.tsv) aggregates to (1, 46853, 2085960, 10015074, 21519463, 22508036, 2925798, 916, 0). First ledger 51/52, only 3:3 remains. No whole-root or global bound change.

04:14 UTC, Dec. 24: all 34 intervals for bridge 3:3 (target 13) finished exactly, completing all 52 first keys of root 332. [Independent root auditor](audit-weight-nine-eight-joins-u46-direct-root.py) checked literal targets and both full second partitions against first-bridge totals. Root visit vector (1, 813585, 9355416, 33928811, 63775093, 61869568, 7782477, 2294, 0) with zero terminal paths. Exact root ledger now 4,607/4,673, 66 remaining. This demonstrates saving smaller verified partitions removes the restart bottleneck; no global bound change.

04:22 UTC, Dec. 24: thirty-second retry list missing >=615 credited five exact roots, capped four, and interrupted 936. Ledger 4,612/4,673, 61 remaining. Continue the current pass at first missing ordinal >936. A separate normalized root-end mask equivalence scan (profile and rank preserved) found five pairs among all 4,673 roots, but all paired roots were already excluded; no extra credit. Remaining set: 358, 443, 519, 615, 637, 660, 698, 936, 962, 1173, 1187, 1328, 1344, 1350, 1430, 1517, 1518, 1657, 1658, 1760, 1804, 1837, 2006, 2023, 2092, 2208, 2220, 2368, 2376, 2381, 2473, 2523, 2618, 2619, 2725, 2897, 2962, 3080, 3095, 3194, 3197, 3280, 3325, 3382, 3537, 3568, 3623, 3626, 3690, 3757, 3760, 3761, 3864, 3999, 4047, 4048, 4413, 4475, 4476, 4579, 4635. No global bound change.

04:32 UTC, Dec. 24: thirty-second retry list missing >936 credited three exact roots, capped five, and interrupted 1518. Ledger 4,615/4,673, 58 remaining. Continue the current pass at first missing ordinal >1518. Remaining set: 358, 443, 519, 615, 637, 660, 698, 936, 962, 1173, 1187, 1350, 1430, 1518, 1657, 1658, 1760, 1804, 1837, 2006, 2023, 2092, 2208, 2220, 2368, 2376, 2381, 2473, 2523, 2618, 2619, 2725, 2897, 2962, 3080, 3095, 3194, 3197, 3280, 3325, 3382, 3537, 3568, 3623, 3626, 3690, 3757, 3760, 3761, 3864, 3999, 4047, 4048, 4413, 4475, 4476, 4579, 4635. No global bound change.

04:42 UTC, Dec. 24: thirty-second retry list missing >1518 credited two exact roots, capped six, and interrupted 2208. Ledger 4,617/4,673, 56 remaining. Continue the current pass at first missing ordinal >2208. Remaining set: 358, 443, 519, 615, 637, 660, 698, 936, 962, 1173, 1187, 1350, 1430, 1518, 1657, 1658, 1804, 1837, 2023, 2092, 2208, 2220, 2368, 2376, 2381, 2473, 2523, 2618, 2619, 2725, 2897, 2962, 3080, 3095, 3194, 3197, 3280, 3325, 3382, 3537, 3568, 3623, 3626, 3690, 3757, 3760, 3761, 3864, 3999, 4047, 4048, 4413, 4475, 4476, 4579, 4635. No global bound change.

04:52 UTC, Dec. 24: thirty-second retry list missing >2208 credited three exact roots, capped five, and interrupted 2725. Ledger 4,620/4,673, 53 remaining. Continue the current pass at first missing ordinal >2725. Remaining set: 358, 443, 519, 615, 637, 660, 698, 936, 962, 1173, 1187, 1350, 1430, 1518, 1657, 1658, 1804, 1837, 2023, 2092, 2208, 2220, 2381, 2473, 2523, 2619, 2725, 2897, 2962, 3080, 3095, 3194, 3197, 3280, 3325, 3382, 3537, 3568, 3623, 3626, 3690, 3757, 3760, 3761, 3864, 3999, 4047, 4048, 4413, 4475, 4476, 4579, 4635. No global bound change.

05:02 UTC, Dec. 24: thirty-second retry list missing >2725 credited five exact roots, capped four, and interrupted 3537. Ledger 4,625/4,673, 48 remaining. Continue the current pass at first missing ordinal >3537. Remaining set: 358, 443, 519, 615, 637, 660, 698, 936, 962, 1173, 1187, 1350, 1430, 1518, 1657, 1658, 1804, 1837, 2023, 2092, 2208, 2220, 2381, 2473, 2523, 2619, 2725, 2897, 2962, 3325, 3382, 3537, 3568, 3623, 3626, 3690, 3757, 3760, 3761, 3864, 3999, 4047, 4048, 4413, 4475, 4476, 4579, 4635. No global bound change.

05:12 UTC, Dec. 24: thirty-second retry list missing >3537 credited five exact roots, capped five, and interrupted 4048. Ledger 4,630/4,673, 43 remaining. Continue the current pass at first missing ordinal >4048. Remaining set: 358, 443, 519, 615, 637, 660, 698, 936, 962, 1173, 1187, 1350, 1430, 1518, 1657, 1658, 1804, 1837, 2023, 2092, 2208, 2220, 2381, 2473, 2523, 2619, 2725, 2897, 2962, 3325, 3382, 3537, 3690, 3757, 3760, 3761, 4047, 4048, 4413, 4475, 4476, 4579, 4635. No global bound change.

05:20 UTC, Dec. 24: final thirty-second retry list missing >4048 credited three exact roots and capped two. Ledger 4,633/4,673, 40 remaining. Longer retry pass finished; now prioritize audited splitting of remaining costly roots (starting 358). Remaining set: 358, 443, 519, 615, 637, 660, 698, 936, 962, 1173, 1187, 1350, 1430, 1518, 1657, 1658, 1804, 1837, 2023, 2092, 2208, 2220, 2381, 2473, 2523, 2619, 2725, 2897, 2962, 3325, 3382, 3537, 3690, 3757, 3760, 3761, 4047, 4048, 4475, 4476. No global bound change.

05:21 UTC, Dec. 24: root 358 (previously repeatedly capped) completed all 52 first keys in a single ten-second-per-key series with no caps. [Complete ledger](weight-nine-eight-joins-u46-358-first-coverage.tsv) independently audited; vector (1, 108308, 1242805, 3859218, 6518055, 4979959, 282508, 10, 0). Root ledger 4,634/4,673, 39 remain. No global bound change.

05:25 UTC, Dec. 24: root 443 completed 48 of 52 first keys in a ten-second-per-key sweep; the last four (3:2–3:5) all completed exactly at thirty seconds per key. [Full first ledger](weight-nine-eight-joins-u46-443-first-coverage.tsv) audited to root vector (1, 360469, 4327847, 14689779, 25767963, 21070599, 1636843, 324, 0). 4,635/4,673, 38 remaining. No global bound change.

05:28 UTC, Dec. 24: root 519 completed 51/52 at ten seconds per first key, then final 3:4 at sixty seconds (finished early). [All 52 exact keys](weight-nine-eight-joins-u46-519-first-coverage.tsv) independently audited to (1, 182683, 1738432, 5398971, 8829735, 8113478, 1080126, 314, 0). Root ledger 4,636/4,673, 37 remain. No global bound change.

05:30 UTC, Dec. 24: root 615 completed 51/52 at ten seconds, then final 3:2 at sixty seconds (finished early). [All 52 exact keys](weight-nine-eight-joins-u46-615-first-coverage.tsv) independently audited to (1, 161201, 1597486, 5033454, 7953124, 7483330, 1756335, 3456, 0). 4,637/4,673, 36 remain. No global bound change.

05:32 UTC, Dec. 24: root 637 completed 50/52 at ten seconds, then final keys 3:2 and 3:3 at sixty seconds (both finished early). [All 52 exact keys](weight-nine-eight-joins-u46-637-first-coverage.tsv) independently audited to (1, 258271, 2400578, 7823155, 13836354, 13528159, 2364174, 3556, 0). 4,638/4,673, 35 remain. No global bound change.

05:35 UTC, Dec. 24: root 660 (offset 730931) finished 50/52 exact first keys at ten seconds per key; remaining 3:2 and 3:3 capped again at thirty seconds. [First-bridge ledger](weight-nine-eight-joins-u46-660-first-coverage.tsv) preserves exact partitions. Next split the last two by literal second-bank index. 4,638/4,673, 35 remaining; no global bound change.

05:42 UTC, Dec. 24: for root 660, both 3:2 and 3:3 completed all 34 exact second-bank intervals. Independent direct-root auditor checked the full first ledger and both second partitions, vector (1, 561180, 6664307, 23850529, 44466382, 44675605, 6155522, 3530, 0). Root ledger 4,639/4,673, 34 remain. No global bound change.

05:44 UTC, Dec. 24: root 698 (offset 771403) finished 48/52 exact first keys at ten seconds per key; remaining 3:2,3:3,3:4,3:5 capped. [First-bridge ledger](weight-nine-eight-joins-u46-698-first-coverage.tsv) preserves exact partitions. Next longer key retries or split by second index. 4,639/4,673, 34 remain; no global bound change.

05:54 UTC, Dec. 24: at root 698, bridge 3:5 completed at 45 seconds, three other first keys capped. Bridge 3:2 (target 2886) then completed all 34 exact second-bank slices, aggregate (1, 52257, 2361384, 11232821, 24252629, 24529017, 2742530, 1403, 0); [second ledger](weight-nine-eight-joins-u46-698-3-2-second-coverage.tsv). First ledger 50/52; remain 3:3 and 3:4. No root or global bound change.

06:03 UTC, Dec. 24: root 698 bridges 3:3 and 3:4 each completed all 34 exact second-bank intervals. The independent root audit checked all 52 first keys and the three second partitions; root vector (1, 961512, 12941158, 48021181, 90500116, 82408364, 8355602, 3509, 0). Root ledger 4,640/4,673, 33 remain. Next root 936. No global bound change.

06:11 UTC, Dec. 24: root 936 completed 50/52 keys at ten seconds and the remaining 3:2 and 3:3 at 65 seconds per key. [Full first ledger](weight-nine-eight-joins-u46-936-first-coverage.tsv) independently audited to (1, 319475, 3902449, 13520527, 23818607, 23311362, 3840434, 3042, 0). Root ledger 4,641/4,673, 32 remain.

06:13 UTC, Dec. 24: root 962 (offset 1040283) completed 50/52 keys at ten seconds each. [Partial first ledger](weight-nine-eight-joins-u46-962-first-coverage.tsv); two retries remain (3:2 and 3:3). No root or overall bound change.

06:15 UTC, Dec. 24: both root 962 remaining first keys (3:2 and 3:3) completed exactly at 65 seconds per key. Independent root auditor checked all 52, vector (1, 509043, 5149801, 16875237, 29587717, 27527534, 3220505, 1111, 0). Root ledger 4,642/4,673, 31 remaining; next root 1173. No global bound change.

06:18 UTC, Dec. 24: root 1173 completed 51/52 keys at ten seconds and 3:2 at 65 seconds. [Full first ledger](weight-nine-eight-joins-u46-1173-first-coverage.tsv) independently audited to (1, 167544, 1751384, 5113097, 7563769, 6716194, 1344407, 1001, 0). Root ledger 4,643/4,673.

06:21 UTC, Dec. 24: root 1187 completed 50/52 keys at ten seconds and 3:2, 3:3 at 65 seconds each. [Full first ledger](weight-nine-eight-joins-u46-1187-first-coverage.tsv) independently audited to (1, 319610, 2663516, 7982958, 13161283, 12066107, 1843411, 2207, 0). Root ledger 4,644/4,673, 29 remain.

06:24 UTC, Dec. 24: root 1350 (offset 1287041) completed 50/52 keys at ten seconds; 3:5 completed at 65 seconds, 3:4 capped. [Partial first ledger](weight-nine-eight-joins-u46-1350-first-coverage.tsv) has 51/52. Split 3:4 by second-bank index. No root or overall bound change.

06:30 UTC, Dec. 24: root 1350 bridge 3:4 finished all 34 exact second slices; independent root audit checked all 52 first keys and the second partition. Vector (1, 413486, 4585845, 15417100, 25881609, 25653287, 6106660, 19534, 0). Root ledger 4,645/4,673, 28 remain.

06:35 UTC, Dec. 24: root 1430 (offset 1318196) completed 49/52 first keys at ten seconds; 3:0 completed in longer retry, 3:2 capped and 3:3 interrupted. [Partial first ledger](weight-nine-eight-joins-u46-1430-first-coverage.tsv) has 50/52. Split 3:2 and 3:3 by second-bank index. No root or overall bound change.

06:42 UTC, Dec. 24: root 1430 bridges 3:2 and 3:3 each completed all 34 exact second slices; independent root audit checked all 52 first keys and both second partitions. Vector (1, 566802, 6421384, 22826128, 41641387, 42764058, 7904342, 15184, 0). Root ledger 4,646/4,673, 27 remain.

06:46 UTC, Dec. 24: root 1518 (offset 1368753) completed 34/52 exact keys; eight capped and ten interrupted in the first sweep. The first retry (3:2) capped again, so no new credit. [Partial first ledger](weight-nine-eight-joins-u46-1518-first-coverage.tsv). Next finish 4:34–43 and 4:32–33 in a short sweep, then split costly 3 and 4 keys as warranted. No overall bound change.

06:53 UTC, Dec. 24: root 1518 audited ten more first keys (4:33, 35–43), first ledger 44/52. Its 3:2 bridge (target 4044) completed 31/34 exact second-bank slices, [partial second ledger](weight-nine-eight-joins-u46-1518-3-2-second-coverage.tsv) covers [0,3100000). Retry only [3100000,3200000), [3200000,3300000), [3300000,3389801). Other first keys still open: 3:3, 3:4, 3:6, 4:12, 4:26, 4:32, 4:34. Root ledger 4,646/4,673, 27 remain. No global bound change.

06:56 UTC, Dec. 24: final three second slices of root 1518 bridge 3:2 completed exactly. Aggregate (1, 133601, 4996529, 23229064, 48867420, 54693067, 8853060, 11356, 0). First ledger 45/52; other seven keys remain. No root or bound change.

07:03 UTC, Dec. 24: root 1518 five remaining cheaper keys (4:12, 4:26, 4:32, 4:34, 3:6) finished exactly at 45 seconds per key. Bridge 3:3 (target 4045) completed all 34 second partitions, aggregate (1, 91278, 3286791, 14903662, 31321499, 34620092, 4804003, 4565, 0). First ledger 51/52, only 3:4 remains. Root ledger unchanged; no overall bound change.

07:05 UTC, Dec. 24: root 1518 final bridge 3:4 finished all 34 second slices. Independent direct-root audit verified all 52 first keys and three second partitions. Vector (1, 1192096, 15336147, 57304067, 109312539, 114010495, 16904269, 19031, 0). Root ledger 4,647/4,673, 26 remain. Next root 1657. No global bound change.

07:10 UTC, Dec. 24: root 1657 completed 49/52 keys at ten seconds, then 3:0, 3:1 and 3:2 at 55 seconds each. [Full first ledger](weight-nine-eight-joins-u46-1657-first-coverage.tsv) independently audited to (1, 269725, 3272336, 10604810, 17334861, 13506692, 1068291, 85, 0). Root ledger 4,648/4,673, 25 remain.

07:15 UTC, Dec. 24: root 1658 (offset 1473878) completed 10/52 exact keys; eleven capped, 31 interrupted; two further first keys capped at 55 seconds. [Partial first ledger](weight-nine-eight-joins-u46-1658-first-coverage.tsv) preserves exact keys. Next run untouched 4:12–43 in short batches, then split expensive keys. No overall bound change.

07:24 UTC, Dec. 24: root 1658 added 22 exact keys in an eight-second sweep of 4:12–43, then nine more in the 23-second retry batch. First ledger 41/52, remaining 3:2, 3:3, 3:4, 3:6, 4:0, 4:24, 4:25, 4:32, 4:33, 4:38, 4:39. Next try the remaining 4 keys at 45s, then split the hard 3 keys by second-bank index. Root ledger 4,648/4,673 unchanged.

07:35 UTC, Dec. 24: root 1658 all seven remaining weight-four first keys finished at 45 seconds. First ledger 48/52; remaining 3:2,3:3,3:4,3:6. Bridge 3:2 (target 6) has 22/34 exact second slices ([0,2200000)), [partial ledger](weight-nine-eight-joins-u46-1658-3-2-second-coverage.tsv). Resume remaining twelve intervals only. Root ledger 4,648/4,673, 25 remain. No overall bound change.

07:45 UTC, Dec. 24: root 1658 bridge 3:2 gained nine exact second slices, now 31/34, covering [0,3100000). The next interval capped again at 170 seconds. Split the remaining [3100000,3389801) into 20,000-row subintervals, which the independent auditor permits as long as they form a contiguous partition. First ledger 48/52 unchanged. No global bound change.

07:54 UTC, Dec. 24: root 1658 bridge 3:2 completed the 15 narrower intervals, now all 46 exact contiguous second slices. Aggregate (1, 156959, 7656601, 39870935, 93732813, 107503467, 15500857, 17398, 0). Both 3:6 and 3:4 then completed exactly in the 65-second first-key retry. First ledger 51/52, only 3:3 remains. Root count still 4,648/4,673.

08:06 UTC, Dec. 24: root 1658 final bridge 3:3 target 7 has 35/46 exact second-bank slices, covering [0,3180000). The remaining eleven 20,000-row intervals must be replayed. First ledger 51/52 unchanged; no root or bound change.

08:11 UTC, Dec. 24: root 1658 final bridge 3:3 completed the last eleven narrower second slices. Independent root audit checked all 52 first keys and both complete 46-interval partitions. Vector (1, 2723040, 33598784, 130890003, 268593709, 281990416, 38111333, 41797, 0). Root ledger 4,649/4,673, 24 remain.

08:14 UTC, Dec. 24: root 1804 (offset 1633266) completed 50/52 keys at ten seconds, then 3:2 finished at 55 seconds, 3:3 interrupted. [Partial first ledger](weight-nine-eight-joins-u46-1804-first-coverage.tsv) 51/52; next retry 3:3 at 65 seconds or split. No overall bound change.

08:16 UTC, Dec. 24: root 1804 final key 3:3 completed exactly in 60-second retry. Independent audit row (1, 311794, 3631383, 12111977, 20465694, 20266933, 3714240, 1560, 0). Root ledger 4,650/4,673, 23 remain. Next root 1837. No global bound change.

08:22 UTC, Dec. 24: root 1837 completed 50/52 first keys at ten seconds, 3:3 at 55 seconds; 3:2 completed all 34 exact second slices. Independent root audit vector (1, 441105, 4279212, 13529481, 22324660, 19916907, 2170719, 290, 0). Root ledger 4,651/4,673, 22 remain.

08:25 UTC, Dec. 24: root 2023 (offset 1843056) completed 48/52 exact first keys at ten seconds; 3:0 capped again at 55 seconds. [Partial first ledger](weight-nine-eight-joins-u46-2023-first-coverage.tsv). Remaining 3:0–3; split expensive first keys by second-bank index. No overall bound change.

08:33 UTC, Dec. 24: root 2023 bridge 3:0 and 3:2 completed all 34 exact second slices each; 3:1 and 3:3 completed at 65 seconds. Independent root audit vector (1, 648098, 7727200, 25705509, 42675761, 37148878, 4325049, 2105, 0). Root ledger 4,652/4,673, 21 remain.

08:35 UTC, Dec. 24: root 2092 (offset 1939860) completed 50/52 exact first keys at eight seconds. [Partial first ledger](weight-nine-eight-joins-u46-2092-first-coverage.tsv). Remaining 3:2 and 3:3; retry at 65 seconds. No overall bound change.

08:39 UTC, Dec. 24: root 2092 final 3:2 and 3:3 completed at 65 seconds. Independent audit vector (1, 497705, 4687410, 15139864, 26531902, 26261299, 4320771, 4073, 0). Root ledger 4,653/4,673.

08:41 UTC, Dec. 24: root 2208 all 52 keys exact (50 at ten seconds, 3:2 and 3:3 at 65 seconds). Independent audit vector (1, 159600, 1705044, 4891302, 7018830, 6206187, 1707036, 3556, 0). Root ledger 4,654/4,673.

08:43 UTC, Dec. 24: root 2220 all 52 keys exact (51 at ten seconds, 3:2 at 55 seconds). Root ledger 4,655/4,673, 18 remain. Independent audit vector (1, 241646, 2034659, 5672676, 8545032, 7905023, 1607711, 1476, 0).

08:46 UTC, Dec. 24: root 2381 (offset 2072515) completed 50/52 exact at eight seconds. 3:2 capped at 50 seconds; 3:3 interrupted. [Partial first ledger](weight-nine-eight-joins-u46-2381-first-coverage.tsv). Next split 3:2 and retry or split 3:3. No overall bound change.

08:50 UTC, Dec. 24: root 2381 both 3:2 and 3:3 completed 34/34 exact second-bank slices. Independent audit vector (1, 321207, 3471861, 11542206, 19452188, 19735747, 5967060, 33860, 0). Root ledger 4,656/4,673.

08:52 UTC, Dec. 24: root 2473 all 52 keys exact (50 at eight seconds; 3:0, 3:2 at 55 seconds). Independent audit vector (1, 204763, 1532761, 4250047, 6451461, 5901423, 1203710, 1226, 0). Root ledger 4,657/4,673, 16 remain.

08:56 UTC, Dec. 24: root 2523 (offset 2125624) completed 43/52 exact keys at eight seconds; 3:2 capped again at 55 seconds. [Partial first ledger](weight-nine-eight-joins-u46-2523-first-coverage.tsv). Remaining 3:2,3:3,3:4,3:6,4:6,4:7,4:32,4:33,4:38. Retry cheaper weight-four keys at 45s, split 3:2 and 3:3. No overall bound change.

09:04 UTC, Dec. 24: root 2523 seven remaining cheaper keys (five weight-four, 3:4 and 3:6) finished exactly at 35 seconds. First ledger 50/52. Bridge 3:2 target 1446 now 31/34 exact second-bank slices covering [0,3100000). Split final [3100000,3389801) into 20,000-row intervals; 3:3 remaining. Root ledger 4,657/4,673 unchanged.

09:06 UTC, Dec. 24: root 2523 bridge 3:2 completed all 15 remaining smaller intervals, now 46 exact contiguous slices. Aggregate (1, 125687, 4548680, 19925850, 39618810, 44733667, 9367636, 14363, 0). First ledger 51/52; only 3:3 remains. No root or global bound change.

09:12 UTC, Dec. 24: root 2523 final 3:3 completed all 46 exact second slices. Independent root audit verified all 52 first keys and both complete 46-interval partitions. Vector (1, 855786, 13403954, 50966144, 94961133, 102422070, 20799353, 32299, 0). Root ledger 4,658/4,673, 15 remain.

09:16 UTC, Dec. 24: root 2619 (offset 2208141) completed 24/52 exact first keys; ten capped, 18 interrupted. 3:2 capped at 55s retry. [Partial first ledger](weight-nine-eight-joins-u46-2619-first-coverage.tsv). Next sweep untouched 4:26–43 in short batches then retry cheaper keys. No overall bound change.

09:25 UTC, Dec. 24: root 2619 added 15 exact first keys at eight seconds, 10 at 30 seconds, then 3:4 at 65 seconds. First ledger 50/52. Bridge 3:2 target 2718 has 22/34 exact second slices covering [0,2200000). Resume remaining 12; 3:3 also remains. Root ledger unchanged 4,658/4,673.

09:33 UTC, Dec. 24: root 2619 final 3:2 and 3:3 completed all 46 exact contiguous second slices each. Independent root audit verified all 52 first keys and both second partitions. Vector (1, 1443987, 15169852, 52342796, 95480669, 94131426, 12674492, 9878, 0). Root ledger 4,659/4,673, 14 remain.

09:36 UTC, Dec. 24: root 2725 (offset 2298657) completed 50/52 keys at eight seconds; 3:2 finished at 55 seconds and 3:3 interrupted. [Partial first ledger](weight-nine-eight-joins-u46-2725-first-coverage.tsv) 51/52; retry 3:3 at 65 seconds. No overall bound change.

### 2026-12-24 09:45 UTC — three additional roots excluded

The exact retry for root 2725's last first-bridge key (3:3) finished with zero depth-nine completions. Roots 2897 and 2962 each passed 50 of 52 keys under the 10-second per-key budget; exact retries at 65 seconds finished both remaining keys (3:2 and 3:3). For every root all 52 keys were then checked by the independent direct-root auditor against the pinned census. The complete first-bridge tables and aggregated root rows are committed. **4,662 of 4,673** normalized starts now excluded. Remaining: 3325, 3382, 3537, 3690, 3757, 3760, 3761, 4047, 4048, 4475, 4476. No change to the unrestricted 5,901–5,905 range.

### 2026-12-24 09:55 UTC — exact partial coverage

Root 3325 has 51/52 first-bridge keys audited, with only 3:2 capped at 65 seconds. Root 3382 has 50/52 audited, with 3:2 capped and 3:4 incomplete. All verified slices have zero terminal completions; partials are preserved separately and neither root is credited yet. Resume 3325 with second-bank partitioning, then retry 3382's 3:4 and partition 3:2. Complete root ledger unchanged at 4,662.

### 2026-12-24 10:04 UTC — partition audits close two more roots

Roots 3325 and 3382 each complete the remaining first-bridge key 3:2 via all 46 exact second-bank intervals, covering [0,3389801) without gaps. The remaining 3382 key 3:4 also finishes directly. The complete first/second tables pass independent direct-root auditing with zero depth-nine completions. Root 3537 now has 51/52 directly verified first keys; 3:2 is capped at eight seconds and remains open. **4,664 of 4,673** normalized roots excluded; nine remain: 3537, 3690, 3757, 3760, 3761, 4047, 4048, 4475, 4476. Unrestricted range unchanged.

### 2026-12-24 10:15 UTC — clean rebuild and one more root excluded

Regenerated the bank and census from pinned sources after the scratch environment reset; both hashes match. Root 3537's 3:2 direct retry finished, and the independent full first-bridge audit has zero terminal completions. Roots 3690 and 3757 each have 51 of 52 keys exact after the 8-second pass and 60-second retries. Only 3:2 is capped in each; use second-bank partitioning next. **4,665 of 4,673** normalized roots excluded; remaining 3690, 3757, 3760, 3761, 4047, 4048, 4475, 4476. Unrestricted range unchanged.

### 2026-12-24 10:24 UTC — three additional complete roots

3690 and 3757 each finish the capped 3:2 first-bridge key through 46 exact second-bank intervals. Independent direct-root auditing validates every interval and the aggregate key and root vectors. 3760 finishes 50/52 at eight seconds per first key, then both 3:2 and 3:3 at 45 seconds; the independent full audit also returns zero terminal completions. **4,668 of 4,673** normalized roots excluded. Remaining: 3761, 4047, 4048, 4475, 4476. Unrestricted range unchanged.

### 2026-12-24 10:35 UTC — bounded partial replay

Clean rebuild again matches the pinned bank and census hashes. Root 3761 completed 13 keys with nine capped and 30 unattempted within the initial wall-time limit; the ordered retry hit a cap before completing any additional key. Root 4047 completed 50 keys initially, then one of its two remaining keys on retry, leaving 3:0 capped. All 64 exact first-bridge slices are retained. Next use a cost-aware schedule for 3761 (weight-four keys first) and second-bank partitioning for 4047's last key. Neither root has been credited. 4,668 of 4,673 excluded, unchanged unrestricted range.

### 2026-12-24 10:45 UTC — 4047 ruled out; 3761 nearly complete

Root 4047 last key 3:0 passed all 46 exact second-bank intervals, and the independent full-root audit returned zero terminal completions. Root 3761 now has 47/52 exact first-bridge keys: 30 new keys in the reverse-order 10-second pass and four more in the 25-second retry. Remaining keys are 3:0, 3:2, 3:3, 4:2, 4:14. **4,669 of 4,673** starts excluded; remaining roots 3761, 4048, 4475, 4476. No bound change.

### 2026-12-24 10:55 UTC — root 3761 at 50/52 keys

Keys 4:2 and 4:14 completed under 65-second direct retries. Key 3:0 completed all 46 second-bank intervals and passed the independent aggregate check. Only 3:2 and 3:3 remain. Their verified contiguous second-bank prefixes are [0,1900000) (19 intervals) and [0,3180000) (35 intervals) respectively, all with zero depth-nine completions. Resume the uncovered suffixes rather than restarting. Complete root ledger still 4,669 of 4,673, unchanged unrestricted range.

### 2026-12-24 11:06 UTC — resume exact suffixes

The remaining two keys of root 3761 are still incomplete. Key 3:2 gained 58 exact 20,000-entry intervals, bringing contiguous coverage to [0,3060000). Key 3:3 hit a wall-time cap at its first 20,000-entry interval; reducing the interval width to 2,000 yielded six exact intervals and coverage [0,3192000). All retained intervals have zero terminal completions. Continue exact suffix partitioning from those endpoints; neither partial key is credited. Root ledger unchanged at 4,669.

### 2026-12-24 11:15 UTC — one first-bridge key remains for root 3761

Key 3:2 completed all 66 remaining 5,000-entry intervals. Combined with the existing prefix, all 143 exact intervals cover [0,3389801); independent aggregate audit passes. Key 3:3 capped at the first [3192000,3194000) interval despite a 180-second budget; no new exact rows credited there. Root 3761 now has 51/52 first keys. Isolate the expensive second-bank index with narrower intervals and/or later independent suffix intervals. Root ledger remains 4,669 of 4,673, no overall bound change.

### 2026-12-24 11:24 UTC — checkpoint all remaining roots

Clean rebuild confirmed the pinned hashes. The reverse-order first-bridge pass for roots 4048, 4475, 4476 produced 24, 42, and 8 exact keys respectively. The rest capped or were interrupted; no root is credited. Together with root 3761's 51 keys, all four remaining roots now have durable partial coverage. Prioritize 4475's ten unchecked keys, then 4048 and 4476; resume 3761's final hard interval separately. Complete ledger unchanged at 4,669.

### 2026-12-24 11:35 UTC — two partial roots advanced

A clean rebuild again matched both hashes. Root 4475 now has 50/52 first keys checked (eight additional exact keys); 3:0 and 3:1 remain capped after 65-second direct retries. Root 4048 has 31/52 keys checked (seven additional exact keys). The next pass will partition 4475's two expensive keys and continue the cheaper missing 4048/4476 keys. Complete ledger unchanged at 4,669.

### 2026-12-24 11:45 UTC — root 4475 excluded

Both remaining keys (3:0 and 3:1) finished all 46 exact second-bank intervals, and independent full-root auditing returned zero terminal completions. Root 4048 added four keys, now 35/52. **4,670 of 4,673** normalized roots excluded; remaining 3761, 4048, 4476. Unrestricted range unchanged.

### 2026-12-24 11:55 UTC — root 4048 nearly complete

The 32-second and 45-second first-key retries completed eleven more weight-four keys. Root 4048 is now 46/52 exact; remaining 3:2,3:3,3:4,3:6,4:12,4:32. No root credit until all six finish. Complete ledger unchanged at 4,670.

### 2026-12-24 12:05 UTC — root 4048 at 49/52

Clean rebuild matched hashes. Exact retries completed 3:6, 4:12 and 4:32, leaving only 3:2, 3:3 and 3:4. For 3:2, the first ten 100,000-entry second-bank intervals are exact, covering [0,1000000), with zero terminal completions. Resume the missing suffix using bounded partitions. Complete ledger unchanged at 4,670.

### 2026-12-24 12:14 UTC — root 4048 at 50/52

Key 3:4 completed all 68 second-bank intervals; independent aggregate audit passes. Key 3:2 added 32 exact 20,000-entry intervals, giving contiguous coverage [0,1640000). Only 3:2 and 3:3 remain for this root. All completed intervals have zero terminal completions. Complete ledger unchanged at 4,670.

### 2026-12-24 12:25 UTC — extend both remaining 4048 partitions

Key 3:2 added 56 exact 20,000-entry intervals; contiguous coverage [0,2760000). Key 3:3 completed 38 exact 50,000-entry intervals, covering [0,1900000). All completed intervals have zero terminal completions; both keys remain uncredited until their suffixes are complete. Root 4048 still has 50/52 exact keys and the root ledger remains 4,670.

### 2026-12-24 12:35 UTC — further exact suffix coverage

Clean regeneration again matches bank and census hashes. Root 4048 key 3:2 added eight exact 20,000-entry intervals; contiguous coverage [0,2920000). Key 3:3 added 64 exact 20,000-entry intervals; coverage [0,3180000). Both remaining keys have zero terminal completions in their checked prefixes, and neither is yet complete. Complete ledger remains 4,670.

### 2026-12-24 12:45 UTC — both remaining keys at 3,190,000

Root 4048 key 3:2 completed 27 further 10,000-entry intervals, and key 3:3 two further 5,000-entry intervals. Both now have exact contiguous coverage [0,3190000). The next interval is expensive for both; subdivide it instead of repeating the same capped range. Complete ledger remains 4,670.

### 2026-12-24 12:55 UTC — isolate expensive interval

A clean regeneration matched the hashes. Root 4476 gained five exact first-bridge keys and now has 13/52. For root 4048 key 3:3, seven exact 500-entry intervals extended the prefix to [0,3193500). The interval [3193500,3194000) capped; the last logged second-bank index was 3193864 (after 3193810). This provides a specific next subdivision, not an exclusion of either index. Complete ledger still 4,670.

### 2026-12-24 13:06 UTC — third-bridge split

The fixed second index 3193864 caps at 250 seconds. Exact preceding intervals now cover [0,3193864). The third-bridge patch partitions that isolated index by all 8 T3 and 44 T4 successors. All 52 partitions on control index 3193810 sum to its direct exact visit vector (depths 1 and 2 are common, depths 3–9 summed). The new audit validates exact markers and fixed prefix. On index 3193864, 47 of 52 third-bridge keys are exact, none terminal; five remain (T3 indices 0–4). No credit for the incomplete index. Complete ledger 4,670.

### 2026-12-24 13:16 UTC — isolate the last third key and complete the suffix

For key 3:3 at root 4048, second index 3193864 now has 51/52 third keys exact; only T3 index 2 capped. The full suffix [3193865,3389801) is exact, so this single index is the only missing part of that second-bank partition. The fourth-bridge patch subdivides T3 index 2 by the next bridge. On control third key 3:5, all 52 fourth keys sum to the direct third vector [1,1,5,24,14,2,0,0,0] (depths 1–3 common). The hard third key has 36/52 fourth keys exact; remaining T4 0–7 and T3 0–7. No incomplete index credited. Root ledger unchanged at 4,670.

### 2026-12-24 13:25 UTC — hard nested singleton closed for key 3:3

All 52 fourth-bridge keys completed, giving the last third-bridge vector; all 52 third keys aggregate to the exact singleton second-bank vector and the prefix/suffix combine without a gap. The independent direct-root ledger audit confirms 51/52 first keys, with 3:2 the only missing key. For that remaining key, the entire second-bank prefix and suffix also finish except singleton 3193864; 50 of its 52 third keys are exact, only T3 indices 2 and 3 remain. All completed checks have zero terminal completions. Complete root ledger remains 4,670.

### 2026-12-24 13:35 UTC — root 4048 excluded

Both remaining third keys at second index 3193864 completed all 52 fourth keys. The nested aggregate is exact, the full three second-bank partitions are gap-free, and the independent full root audit gives zero terminal completions. **4,671 of 4,673** normalized roots excluded. Root 3761's remaining key 3:3 now also has exact prefix and suffix except singleton 3193864, of which 51/52 third keys are exact (T3 index 2 remains). Remaining roots 3761 and 4476. Unrestricted range unchanged.

### Root 3761 complete (2026-12-24, 13:40 UTC)

The last third key (T3 index 2) within first bridge 3:3, second bank index 3193864 was exhausted via all 52 fourth keys. The fourth-series auditor returned 52 rows with zero depth-9 completions; summing only the disjoint depth-4 through depth-9 counts reproduced the final third row. The complete third, second-bank (including the previously audited suffix), and first-key partitions were then independently checked by the direct-root aggregator. Root 3761: `3761 2777940 1 1623402 20746593 78434215 150695516 168138732 37903100 115642 0`. The main replay ledger now contains **4,672/4,673** exact exclusions; only root 4476 remains. This is not a new unrestricted lower bound.

### 2026-12-24 13:52 UTC — final root first-key progress

A 30-second per-key budget on root 4476 completed the additional T4 keys 31, 33 and 27, with zero terminal completions. Five keys capped (4 38; 4 39; 4 30; 4 32; 4 26), and no capped or interrupted key was credited. Exact first coverage 16/52; root ledger still 4,672/4,673. Remaining keys need direct retries or bank-index subdivisions; no new unrestricted bound.

### 2026-12-24 14:02 UTC — exact first-bridge relabeling reduction

Two new direct exact keys (T4 25 and 21) bring the direct first ledger to 18/52, with five capped and no terminal paths. The equal visit vectors observed among some T4 keys suggest a stronger exact symmetry. The independent `audit-weight-nine-eight-joins-u46-root4476-equivalence.py` reconstructs the root's occupied rotation classes and each of the 52 legal bridge targets, then relabels every occupied class by the inverse target permutation, rotating each to begin with 0. The normalized occupied masks partition these keys into exactly 26 pairs, within bridge weight. For any pair, a symbol bijection sends one target to the other and carries the complete occupied mask to itself. All subsequent literal corridor and bridge operations commute with bijective symbol renaming, disjointness is preserved, and the remaining resources, admissible spelling choices, and reversal rank cap depend only on the common root and bridge weight, not symbol names. Thus the two future search trees are isomorphic, including the case of an occupied bridge target; the depth vectors and terminal counts agree. This is a relabeling of future states, not a claim that two complete root histories are identical. The checker validates matching vectors wherever both members were directly replayed and expands only orbits with at least one exact source row. Currently 10 pairs (20 keys) are covered; 16 representative keys remain: T3 0,2,3,6 and T4 0,2,6,8,12,14,15,18,20,24,26,38. The direct ledger is intentionally not inflated by inferred rows. Reproduce expanded coverage with `python3 audit-weight-nine-eight-joins-u46-root4476-equivalence.py census.txt weight-nine-eight-joins-u46-4476-first-coverage.tsv`. Root ledger still 4,672/4,673; unrestricted range unchanged.

### 2026-12-24 14:12 UTC — three more relabeling pairs excluded

T4 keys 2, 8 and 15 passed exact 30-second-budget replay, zero terminal completions. The corresponding paired keys 4, 10, 17 follow from the verified normalized-mask equivalence. Direct first-key coverage is 21/52; 13 pairs (26/52 keys) covered by replay plus equivalence. Remaining representatives T3 0,2,3,6 and T4 0,6,12,14,18,20,24,26,38. Five directly capped keys (0,6,12,14,18) received no exclusion credit; interrupted T4 20 likewise uncredited. Root ledger 4,672/4,673, unrestricted range unchanged.

### 2026-12-24 14:22 UTC — two T3 pairs excluded

T3 keys 3 and 6 completed exactly, both with zero terminal completions, and their twins 5 and 7 follow by the normalized-mask checker. Direct coverage now 23/52, expanded coverage 30/52 (15 of 26 pairs). Eleven representatives remain: T3 0,2; T4 0,6,12,14,18,20,24,26,38. T3 0 and 2, T4 0 and 6 capped at 45 seconds; T4 12 interrupted. No credit for capped or interrupted keys. Root ledger remains 4,672/4,673, overall range unchanged.

### 2026-12-24 14:32 UTC — three longer T4 replays complete

A 60-second per-key budget completed T4 14,18,20, all with zero terminal completions. The corresponding paired keys 16,19,22 follow by the verified relabeling equivalence. Direct coverage 26/52, expanded coverage 36/52 (18 of 26 pairs). Eight remaining representatives: T3 0,2; T4 0,6,12,24,26,38. T4 12 capped and T4 24 interrupted. Root ledger remains 4,672/4,673, overall range unchanged.

### 2026-12-24 14:42 UTC — six representative keys left

An 85-second budget completed T4 24 and 26, zero terminal completions. Their twins 30 and 32 follow by relabeling, so 20/26 pairs (40/52 first keys) are excluded, with 28 direct rows. T4 38 capped and T4 0 interrupted. Remaining representatives T3 0,2; T4 0,6,12,38. The root ledger remains 4,672/4,673; unrestricted range unchanged.

### 2026-12-24 14:52 UTC — five representative keys left

A 95-second budget completed T4 6 with zero terminal completions; its twin 7 follows by relabeling. Direct coverage 29/52; expanded coverage 42/52 (21/26 pairs). Remaining representatives T3 0,2; T4 0,12,38. T4 0 capped, T4 12 interrupted. The root ledger remains 4,672/4,673; unrestricted range unchanged.

### 2026-12-24 15:02 UTC — four representative keys left

T4 12 completed exactly within a 120-second budget; relabeling covers T4 13. Direct coverage 30/52, expanded 44/52 (22/26 pairs), with zero terminals. T4 38 capped after 59,858,944 budget ticks and did not receive credit. Remaining representatives T3 0,2; T4 0,38. These are now suitable for second-bank interval partitioning. Root ledger 4,672/4,673, unrestricted range unchanged.

### 2026-12-24 15:11 UTC — T4 38 exact by partition

All 34 second-bank intervals cover [0,3389801) without gaps, with zero terminal completions. The first-key aggregate is `4476 3193864 4 38 1734 1 504144 4154704 12889968 22577157 23555543 4506778 11607 0`; the corresponding T4 39 follows by exact relabeling. Direct/partition-derived coverage 31/52, expanded 46/52 (23/26 pairs). Remaining representatives T3 0,2; T4 0. Root count 4,672/4,673, unrestricted range unchanged.

### 2026-12-24 15:21 UTC — all T4 first keys excluded

All 34 second-bank intervals for T4 0 cover [0,3389801), zero terminal completions. First-key aggregate `4476 3193864 4 0 1680 1 427002 3588336 10635131 17737700 16901074 2942799 6256 0`; T4 1 follows by exact relabeling. Direct/partition coverage 32/52, expanded 48/52 (24/26 pairs). Only T3 0 and 2 representatives remain. Root ledger 4,672/4,673, unrestricted range unchanged.

A subsequent bounded T3 0 second-bank run completed eight 100,000-entry intervals (exact prefix [0,800000)) and reached index 828503 within the interrupted ninth interval. No credit for that partial interval. Resume with smaller subdivisions starting at 800000; T3 keys 0 and 2 remain.

### 2026-12-24 15:32 UTC — T3 0 second-bank prefix extended

Twenty-two additional exact intervals extend the contiguous prefix to [0,1200000), all zero terminal completions. The next [1200000,1300000) interval interrupted after index 1275708. Resume at 1200000 (smaller partitions), with no credit for the unfinished slice. T3 0 and 2 remain; overall range unchanged.

### 2026-12-24 15:42 UTC — T3 0 second-bank prefix 1.45M

Thirteen additional unique exact intervals cover through [0,1450000), all zero terminal completions. The next interval [1450000,1500000) interrupted after index 1473878. Resume at 1450000, subdividing if needed. No credit for the unfinished interval; two T3 representative keys remain.

### 2026-12-24 15:52 UTC — T3 0 exact prefix 1.9M

Thirteen new exact intervals extend the complete prefix to [0,1900000), zero terminal completions. The next slice [1900000,1950000) interrupted after index 1921537. No credit for that slice. Resume from 1900000; T3 0 and 2 remain.

### 2026-12-24 16:02 UTC — T3 0 exact prefix 2.1M

Eight new exact intervals extend the complete prefix to [0,2100000), all zero terminal completions. The next [2100000,2150000) slice interrupted after second index 2125624. No credit for that slice. Resume from 2100000; T3 0 and 2 remain.

### 2026-12-24 16:12 UTC — T3 0 exact prefix 2.2M

Six new exact intervals extend the contiguous prefix to [0,2200000), zero terminal completions. Interrupted [2200000,2250000) after second index 2208141. Resume with smaller slices at 2200000; no credit for the interrupted slice. T3 0 and 2 remain.

### 2026-12-24 16:22 UTC — T3 0 exact prefix 2.6M

Seventeen additional exact intervals extend the contiguous prefix to [0,2600000), zero terminal completions. Interrupted [2600000,2650000) after second index 2624470. No credit for the partial interval; resume at 2600000. Two T3 representative keys remain, root ledger unchanged.

### 2026-12-24 16:32 UTC — T3 0 exact prefix 2.75M

Seven new intervals extend the contiguous prefix to [0,2750000), all zero terminal completions. The next [2750000,2800000) slice interrupted after index 2777940. This index is itself the previously closed root 3761's bank offset, but no implication of exclusion under the current prefix is inferred. Resume at 2750000 with tighter partitions. Two T3 representatives remain.

### 2026-12-24 16:42 UTC — isolated expensive second-bank index

Six additional exact slices, including [2775000,2777940), extend the prefix to [0,2777940), all zero terminal completions. The isolated singleton [2777940,2777941) remained unfinished after the time budget. Next partition that singleton by its third bridge and separately finish the suffix. No credit for the singleton or untested suffix. Two T3 representative keys remain.

### 2026-12-24 16:52 UTC — T3 0 suffix started

Seven exact second-bank intervals cover [2777941,2900000), with zero terminal completions. Stored separately from the exact prefix [0,2777940). Interrupted next slice [2900000,2950000) after second index 2921368. The isolated singleton 2777940 and residual suffix [2900000,3389801) remain. T3 2 representative also remains; root and overall bounds unchanged.

### 2026-12-24 17:02 UTC — second expensive offset isolated

Two new exact intervals extend the suffix segment to [2777941,2920000), with zero terminal completions. [2920000,2930000) interrupted again at second index 2921368. Isolate that index separately; only exact intervals count. T3 0 prefix and suffix are still incomplete, and T3 2 remains.

### 2026-12-24 17:12 UTC — suffix through 3.15M except one singleton

Eight new exact intervals extend the suffix to [2777941,3150000) except isolated [2921368,2921369), with zero terminal completions. The next interval [3150000,3200000) interrupted after second index 3193864. Next partition around 3193864 to verify the rest of the bank separately; neither it nor the isolated 2777940 and 2921368 have been excluded. T3 2 remains, root and overall bounds unchanged.

### 2026-12-24 17:20 UTC — T3 0 second-bank sweep complete except three singletons

All 14 requested exact slices completed, each with zero terminal completions. The suffix now covers [2777941,3389801) except isolated indices 2921368 and 3193864. Combined with the exact prefix [0,2777940), only the three singleton indices 2777940, 2921368 and 3193864 remain uncovered for T3 0. These require independent third-bridge partitions; no conclusion for them follows from their appearing in earlier root checks. T3 2 remains entirely open. Root ledger and overall bounds unchanged.

### 2026-12-24 17:32 UTC — singleton 2777940 excluded

All 52 third-bridge partitions (eight T3 and 44 T4) of root 4476, first T3 key 0, second index 2777940 completed with zero terminal completions. Third-series audit confirmed exact prefix and summaries, bank and census hashes matched. The summed second row has visits `1 1 554719 5497382 18297419 28798309 7520930 26911 0`. The contiguous prefix is now [0,2777941); its third-partition ledger is retained. Only isolated second indices 2921368 and 3193864 remain for T3 0, plus the other representative T3 2. Root ledger and overall bounds unchanged.

### 2026-12-24 17:42 UTC — singleton 2921368 third-bridge split

The exact audit accepts 51 of 52 third keys for second index 2921368 under root 4476, T3 0; all 44 T4 and seven T3 keys (1 through 7) completed with zero terminal completions. The time limit interrupted T3 key 0. Retry it alone or partition by fourth bridge; no credit for the interrupted key. Second index 3193864 remains and T3 2 is untouched. Root ledger and overall range unchanged.

### 2026-12-24 17:52 UTC — singleton 2921368 excluded

The last third T3 key 0 completed independently, with zero terminal completions. All 52 distinct third keys are now checked for second index 2921368; their combined visit vector is `1 1 740969 7897698 26217357 38312102 7031752 10256 0`. The second-bank suffix now covers [2777941,3389801) except index 3193864. Together with the prefix this leaves exactly one isolated second index for T3 0. T3 2 remains; root ledger and overall range unchanged.

### 2026-12-24 18:02 UTC — final T3 0 singleton partially partitioned

For second index 3193864, 36 exact third-bridge keys (T4 8 through 43) completed with zero terminal completions. The time limit interrupted T4 key 7. The remaining third keys are T4 0 through 7 and T3 0 through 7. No credit for the interrupted key. T3 2 remains; root ledger and overall range unchanged.

### 2026-12-24 18:12 UTC — final singleton reduced to two third keys

Fourteen more exact third-bridge checks completed at second index 3193864: T4 keys 0–7 and T3 keys 2–7. All have zero terminal completions. Combined with the earlier ledger, 50 of 52 third keys are now excluded; only T3 keys 1 (interrupted) and 0 (not run) remain. Root ledger and overall bounds unchanged.

### 2026-12-24 18:24 UTC — fourth-bridge split of expensive key

The direct retry of third T3 key 1 at second index 3193864 interrupted without an exact summary. The fourth-bridge partition subsequently completed 36 exact T4 keys (8–43), all zero terminal completions and common first three visit counts 1, 1, 150958. Interruption at fourth T4 key 7. Continue the remaining 16 fourth keys; third T3 key 0 also remains. No root closure or range change.

### 2026-12-24 18:32 UTC — fourth-bridge split reduced to one key

Fifteen additional exact fourth-bridge partitions at second index 3193864, third T3 key 1, completed (T4 0–7, T3 1–7). All terminal counts zero, with the same shared first three counts. The combined ledger has 51 of 52 fourth keys; only fourth T3 key 0 was interrupted. Retry that key alone. Third T3 key 0 remains separately unresolved. Root ledger and overall bounds unchanged.

### 2026-12-24 18:43 UTC — third key 1 completed

The final fourth T3 key 0 finished with zero terminals. All 52 distinct fourth keys at third T3 key 1 now have exact exclusions, with common first three counts and aggregated visit vector `1 1 150958 5830729 28583208 51559958 10771537 22215 0`. The verified third row is included in the third-series ledger: 51 of 52 third keys at second index 3193864 are now excluded. A separate 180-second direct attempt at third T3 key 0 interrupted without an exact summary; split it by fourth bridge next. No claim of exclusion of that final key. Root and overall bounds unchanged.

### 2026-12-24 18:52 UTC — final third key reduced to three fourth keys

For second index 3193864, third T3 key 0, 49 of 52 fourth-bridge partitions completed exactly: all 44 T4 keys and T3 keys 3–7. All terminal counts zero, with shared first three visit counts 1, 1, 150958. The time limit interrupted fourth T3 key 2; keys 1 and 0 remain untested. These are the only remaining fourth partitions within first T3 key 0. T3 2 remains independently unresolved; root and overall bounds unchanged.

### 2026-12-24 19:02 UTC — first T3 key 0 completely excluded

The last three fourth partitions completed exactly. All 52 fourth keys of third T3 key 0 are checked, and all 52 third keys of second index 3193864 are checked. The second-bank prefix and suffix jointly form 134 gap-free intervals covering [0,3389801), each with zero terminal completions. The resulting first-bridge visit vector is `1 504144 24886329 135895254 336790848 424684682 75912427 136547 0`. The independent normalized-mask equivalence auditor expands 33 exact direct or partition-derived rows to 50 of 52 first keys. The sole remaining pair is T3 keys 2 and 4 (targets 866 and 868). Start T3 key 2 second-bank sweep next. Root 4476 and overall range are not yet closed.

### 2026-12-24 19:12 UTC — last representative T3 key 2 started

Fifteen exact second-bank intervals cover [0,750000) for T3 key 2 (target 866), with zero terminal completions. The next [750000,800000) interval was interrupted after second index 771403; no credit for it. Resume from 750000, using smaller slices if needed. The normalized-mask equivalence reduces the remaining first keys to this representative, but no second-bank checks are inferred from the T3 key 0 proof. Root ledger and overall bounds unchanged.

### 2026-12-24 19:21 UTC — all 4,673 normalized U46 roots excluded

All 57 remaining second-bank slices of T3 key 2 completed exactly. Together with the 15 earlier intervals they cover [0,3389801) with zero terminal completions; first-bridge visit vector `1 77133 3416832 15801924 32297385 30814858 3451291 867 0`. The independent occupied-mask equivalence auditor expanded the 34 directly checked or partition-derived keys to all 52 keys, with no missing pair and no disagreement for directly checked twins. The independent root auditor verified the two complete second-bank partitions against these first-bridge totals and reconstructed root 4476: `1 8608436 113001458 466083020 1010294394 1168659954 198936034 348446 0`. The complete ordinal/bank-offset ledger was matched against all 4,673 pinned census entries, with zero terminal counts. This closes U46 in the specified nine-block, seven-T3/one-T4 family at 5,901 plays. U47 and U48 remain; overall range still 5,901–5,905. Package a standalone certificate with explicit replay provenance and controls next.
