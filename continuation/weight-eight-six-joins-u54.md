# Deficit 54 completed replay: 5,901 plays, weight eight, six long joins

This is the completed, scoped exact-replay checkpoint as of 22 December 2026. Both join patterns are exhausted, with all 13,022 normalized roots reconciled against the ordered census and no terminal paths. The [standalone reproduction certificate C1000](../certificates/C1000-5901-weight-eight-six-joins-u54/STATEMENT.md) is available; this does not exclude 5,901 plays without the branch hypotheses.

The same capacity equation gives `C + q + 7S = 0` at deficit 54. Thus there are no ordinary cycles, exceptional cycles, or q seams in this branch. The search has seven class-disjoint open-path blocks, excess 14, and either four T3/two T4 or five T3/one T5 joins.

To build a filtered bank and count normalized starts from the repository root:

```sh
c++ -O3 -std=c++20 -I research/dot continuation/corridor-blocks-filtered.cpp -o corridor-blocks-filtered
./corridor-blocks-filtered 14 bank14-q0.tsv 0 54
python3 continuation/audit-weight-eight-six-joins-roots.py 54 bank14-q0.tsv > u54-census.txt
```

The generator prunes when the seam count or deficit exceeds the allowed maximum, or a non-seam repeat occurs. Each quantity is nondecreasing from a block prefix to its descendants, so this is equivalent to filtering the original bank while keeping row order. As a control, `./corridor-blocks-filtered 13 bank13-q1.tsv 1 53` regenerated the established U53 bank byte for byte (SHA-256 `136d5e8bf0bb32a91e5dd2fab0470c3d39581bb344120eb0ab4eccb5298d7b16`).

The U54 bank has **20,671,735** rows, SHA-256 `4147ce84d38ff9e0745a7399bde1969117f195b3be1eeeb66a6f73ed8dbdf03e`. The streaming census reports **1,619,569** resource-admissible starts before reversal and **6,511** normalized starts for each join multiset. Its ordered transcript SHA-256 is `d273bb184cd9f536afcb7d375626c83ea96fad51acb1dea6b51a80c41386e2ae`. The unmodified C999 engine in `54 census-bad` mode independently reported the same 6,511 ordered starts and summary, compared byte for byte after moving its summary line after the start rows. The full C++ transcript SHA-256 is `7682b06a619e14f10629ce66f954660089e39a8d879a0a1b2b4fb2e2c7bf9189`.

## Exact replay checkpoint

The [per-root replay ledger](weight-eight-six-joins-u54-replayed-roots.tsv) records 13,022 completed searches, with no terminal path. The C999 engine ran in `54 <pattern>-bad` mode initially with two-second per-root budgets. The independent ordered census fixes root offsets, and only matched exact start/done pairs with zero terminals are credited. A per-root timeout or an unfinished root at the end of a run leaves that root open.

| Pattern | Prefix examined | Exact exclusions | Capped within prefix | Open overall |
| --- | --- | ---: | ---: | ---: |
| Four T3, two T4 | `[0,6511)` | 6,511 | 0 | 0 |
| Five T3, one T5 | `[0,6511)` | 6,511 | 0 | 0 |

Both broad sweeps have now attempted all roots. The final exclusion was one-T5 root 6508. The [empty frontier](weight-eight-six-joins-u54-frontier.tsv) is exactly the complement of the replay ledger in the independent ordered census. The complete ledger audit checked each normalized root and offset exactly once per pattern, with no capped root credited. The [shard trace audit](audit-weight-eight-six-joins-shard.py) validates the pinned census, matched start/done records, and zero survivors before granting credit; capped or interrupted roots are omitted. For a selected retry pass the same sorted `ROOT_ONLY` list to the audit with `--selection`. These counts do not change the unrestricted range of 5,901–5,905.

## Replay memory option

The [optional bank-memory patch](w8d6-bank-memory.patch) checks duplicates by borrowing strings already owned by the bank, then frees the duplicate table before building the ranks and masks. It does not change bank rows, ordering or traversal rules. The patched engine matched the exact two-T4 trace and the previously recorded one-T5 per-root vectors on `[0,16)` in both patterns. No new U54 exclusion is credited from those controls. Apply it to a local copy of the original C999 source if the unmodified engine is killed while loading the bank.

## Historical replay log

The entries below preserve the chronological partial results, including interim open counts. The current frontier and exact exclusion counts are the completed table above.

### Splitting the capped start at ordinal 6400

The spelling is `5A5A5A5A5` (bank offset 19697574). Independently rebuilding its occupied classes confirms the zero-based 5↔6 swap preserves the mask. It pairs the legal first-bridge targets at each weight, reducing the 8 T3, 44 T4, and 296 T5 targets to 4, 22, and 148 representatives respectively. For a given pair, relabel the suffix after the first bridge: overlap constraints, resource counts, and class disjointness against the fixed root mask are preserved. The argument applies to the same swap used in the [deficit-53 checkpoint](weight-eight-six-joins-u53.md), but exclusions must be replayed separately at deficit 54.

The first exact split replays at this root all finished without a terminal. Each row shows independent target verification and visits by depth for one bridge. The final two rows apply separately to both join patterns.

| Pattern | Bridge | Target | Visits | Mate |
| --- | --- | ---: | --- | --- |
| two-T4 | 3:3 | 867 | `1, 94, 2328, 959, 1, 0, 0` | 3:5 |
| two-T4 | 4:36 and 4:37 | 1728 and 1729 | `1, 0, 0, 0, 0, 0, 0` each | One another |
| two-T4 | 4:41 | 1737 | `1, 94, 2328, 335, 1, 0, 0` | 4:43 |
| one-T5 | 3:3 | 867 | `1, 94, 22953, 4330, 3, 0, 0` | 3:5 |
| two-T4 and one-T5 | 3:6 | 870 | `1, 0, 0, 0, 0, 0, 0` | 3:7 |
| two-T4 and one-T5 | 3:7 | 871 | `1, 0, 0, 0, 0, 0, 0` | 3:6 |

For example, `FIRST_LOG=1 FIRST_TYPE=3 FIRST_LO=3 FIRST_HI=4 ./exact-low-memory bank14-q0.tsv 54 two-t4-bad 6400 6401` replays the first row. The remaining representatives are still open, so neither 6400 entry is removed from the root frontier.

The [second-block split patch](w8d6-second-block-split.patch), applied after the bank-memory patch, restricts the bank index of the second block, without altering subsequent candidate choices. It requires a single root and a single first bridge. On the two-T4 control at 6400, bridge 3:3, the split at bank index 38,217 captured 47 accepted second blocks on each side and reproduced the entire original exact visit vector. On two-T4 bridge 3:0 (target 864), the exact slice `SECOND_LO=0 SECOND_HI=4000000` gave visits `1, 9493, 487125, 2871224, 148588, 7, 0`. Its checked relabeling also covers this bank-index slice for 3:1. The next attempted interval `[4000000,8000000)` timed out and is not credited. The root remains open.

The next pass completed `[4000000,5000000)` at this bridge with visits `1, 8242, 358817, 2303655, 157257, 25, 0`. The [second-block series patch](w8d6-second-block-series.patch), applied after the split patch, accepts a sorted list of disjoint half-open ranges through `SECOND_SERIES` and reuses one bank load. In the control at bridge 3:3, it matched both individual slices byte for byte, including the accepted second indices and exact visit counts. Using the series patch, five adjacent 200,000-index slices covered `[5000000,6000000)` at bridge 3:0, with aggregate visits `1, 15371, 667765, 5218791, 602317, 637, 0` counting the common root once. Both completed ranges also transfer to bridge 3:1 by the same verified relabeling. Total exact coverage of this pair is now `[0,6000000)`; broad attempts after index 6,000,000 timed out and do not count.

Two further exact series at 6400, two-T4 first bridge 3:0 (target 864), finished 19 slices: seventeen across `[6000000,8500000)` with aggregate visits `1, 42625, 2051862, 17228813, 1881709, 2850, 0`, and two across `[10000000,11200000)` with `1, 16044, 1380841, 16736869, 2220453, 5399, 0`. Each aggregate counts the common root once. The matching swap mate 3:1 is covered on those same bank indices. Their exact union is now `[0,8500000) ∪ [10000000,11200000)`. The interrupted slice starting at 11,200,000 is not counted. The [portable slice checker](audit-u54-6400-splits.py) verifies the pinned census, target IDs, swap and completed markers. It reproduced the previous control and omitted a deliberately truncated tail. Neither the 6400 root nor the overall length range is resolved by these checks.

The next root-6400 series finished eleven exact slices across `[8500000,9875000)`, aggregate visits `1, 38690, 1559443, 13033336, 1737169, 2303, 0`, and nine across `[11200000,13900000)`, aggregate `1, 52478, 2459834, 19746580, 2143181, 1513, 0`. Both apply to first bridges 3:0 and 3:1 by the checked swap. The exact union after these series is `[0,9875000) ∪ [10000000,13900000)`. Interrupted slices at 9,875,000 and 13,900,000 are not counted. The selected-root replay runs used a local native compilation of the same bank-memory source; for both patterns, complete roots `[0,16)` reproduced the exact visit records from the regular build before use. No case-count credit was taken for those controls.

Two narrower gap checks subsequently completed `[9875000,9975000)` at 3:0 with aggregate visits `1, 6030, 330980, 3959014, 996752, 2325, 0`, counting the root once. The same swap covers 3:1. The new union is `[0,9975000) ∪ [10000000,13900000)`. The final 25,000-index gap `[9975000,10000000)` was interrupted and remains uncredited.

The remaining 25,000-index early gap `[9975000,10000000)` closed in five exact slices, aggregate visits `1, 582, 123064, 2054464, 649811, 2823, 0`. Seven later 200,000-index slices closed `[13900000,15300000)`, aggregate `1, 50513, 2417737, 27495749, 6150473, 18793, 0`. Each aggregate counts the common root once. The verified swap transfers these intervals from 3:0 to 3:1. Continuous exact coverage for the pair is now `[0,15300000)`; the next interval was interrupted and is not credited. The pair and root remain open.

The next native series finished `[15300000,18600000)` in 33 exact slices (aggregate visits `1, 78361, 3218103, 30283020, 5417032, 11914, 0`) and `[20000000,20671735)` in seven (aggregate `1, 1297, 71488, 340216, 11754, 2, 0`). Two subsequent 25,000-index slices closed `[18600000,18650000)` (aggregate `1, 2293, 194997, 2762526, 853251, 4345, 0`). The aggregate vectors count the root once per range. The checked swap covers the same indices at bridge 3:1. The remaining gap for this pair is `[18650000,20000000)`; the interrupted slice beginning at 18,650,000 is uncredited. Native series controls matched both earlier exact slice records before use.

At two-T4 root 6400, first bridge 3:0, 65 further exact slices covered `[18650000,18975000)` with aggregate visits `1, 7394, 742179, 12005180, 3836478, 22191, 0`. Ten slices covered `[19750000,20000000)` with aggregate `1, 932, 33518, 96585, 1653, 0, 0`. The verified swap applies both intervals to bridge 3:1. The exact union for this pair is now `[0,18975000) ∪ [19750000,20671735)`; the interrupted slice beginning at 18,975,000 is uncredited. The pair remains open on `[18975000,19750000)`.

The next audited series closed `[18975000,19100000)` in 125 exact slices with aggregate visits `1, 1305, 584599, 11128647, 2768264, 10892, 0`, and `[19375000,19695000)` in 64 exact slices with `1, 4547, 190401, 1061702, 43339, 2, 0`. These are for two-T4 root 6400, first bridge 3:0, and also apply to its checked swap mate 3:1. This leaves two gaps for that pair: `[19100000,19375000)` and `[19695000,19750000)`. The unfinished slice starting at 19,695,000 is not counted.

The next checked replay closed `[19100000,19375000)` in 275 slices (aggregate visits `1, 2961, 99966, 403541, 10372, 0, 0`). At the other gap, two slices covered `[19695000,19697000)` (`1, 50, 1392, 4289, 107, 0, 0`) and 52 covered `[19698000,19750000)` (`1, 101, 3202, 8004, 242, 0, 0`). Retrying the intervening interval with 25-index slices closed `[19697000,19697500)` (`1, 2, 278, 972, 14, 0, 0`) and `[19697500,19697550)` (`1, 2, 4127, 25320, 351, 0, 0`). Thus the only unchecked second indices for this bridge pair are `[19697550,19698000)`. Neither bridge nor the root is credited as complete.

The second-index replay of two-T4 root 6400 bridge 3:0 closed `[19697575,19698000)` in 17 slices (aggregate visits `1, 0, 0, 0, 0, 0, 0`) and `[19697550,19697574)` in 24 singleton slices (aggregate `1, 1, 148481, 2204558, 161573, 24, 0`). Only second block index **19697574** remains, for 3:0 and its swap mate 3:1. Its singleton replay hit the process cap.

The [third-block split patch](w8d6-third-block-split.patch), applied after the second-block series patch, restricts the third bank index with half-open `THIRD_LO` and `THIRD_HI` for an exact second singleton. Both DFS candidate loops apply the same index filter only at the third block. For the neighboring exact second singleton 19697573, the disjoint third ranges `[0,10000000)` and `[10000000,20671735)` gave `1, 1, 90164, 986592, 51562, 6, 0` and `1, 1, 58317, 1217966, 110011, 18, 0`. Counting the common root and second block once reproduces the original full vector. This control does not close the final second singleton.

On the final second singleton 19697574, the first exact third-index slices covered `[0,100000)` with visits `1, 1, 2640, 10550, 206, 0, 0`, and `[20000000,20671735)` with `1, 1, 20490, 268252, 11246, 2, 0`. Both finished with no terminal, and the checked relabeling transfers the result to 3:1. The remaining third-index interval is `[100000,20000000)`; the singleton and root remain open.

The [third-block series patch](w8d6-third-block-series.patch) reuses the initialized bank for a sorted sequence of disjoint third-index intervals at one fixed second block. The [third-slice audit](audit-u54-6400-third-slices.py) checks the ordered census, independent bridge target and swap, fixed second index, both interval markers, and agreement of the zero-terminal replay summaries. At second index 19697573 it reproduced both earlier control vectors exactly, omitted a truncated interval, and rejected a mismatched second index.

For the hard second singleton 19697574, the next exact third-index replays covered `[100000,6000000)` (59 slices, visits `1, 1, 372240, 6142422, 715478, 356, 0`), `[6000000,9600000)` (36, `1, 1, 407966, 7026298, 1141052, 2702, 0`), `[11000000,14900000)` (39, `1, 1, 332442, 6276084, 1281306, 1998, 0`), and `[16000000,20000000)` (40, `1, 1, 256424, 9960176, 3530418, 16324, 0`). Each vector counts the common root and second block once. This leaves `[9600000,11000000)` and `[14900000,16000000)` for first bridges 3:0 and 3:1. Neither the singleton nor the root is credited as closed.

## Completed bridge pair 3:0/1 for the two-T4 pattern

The last third-index gaps closed in 28 exact slices across `[9600000,11000000)` with visits `1, 1, 123278, 3821528, 946962, 3562, 0`, and 22 across `[14900000,16000000)` with `1, 1, 64248, 1829698, 710108, 4696, 0`. The [coverage ledger](weight-eight-six-joins-u54-6400-two-t4-bridge-3-0.tsv) partitions the complete third-index domain for second block 19697574, and then the complete second-index domain using that verified singleton. Both contiguous partitions were checked for gaps, overlaps and terminal counts. The singleton vector is `1, 1, 1579728, 35335008, 8336776, 29640, 0`, counting the common root and second block once. The full bridge-3:0 vector is `1, 339315, 18709927, 206308063, 38128916, 115685, 0`, counting the common root once. The verified swap of 5 and 6 preserves the fixed occupied classes and all subsequent choices, so bridge 3:1 has the same exclusion.

A separate exact full sweep of two-T4 bridge 4:2 (target 1682) gave visits `1, 41814, 2033242, 4869820, 293404, 67, 0`; its checked mate is 4:4. Full sweeps of 3:2 and 4:0 hit the process cap; neither counts. Six of the 26 two-T4 bridge representatives at root 6400 are now excluded. The root remains open in both patterns, and the unrestricted range is unchanged.

At the same two-T4 root, the full second-index sweep of 4:3 (target 1683) finished with visits `1, 27, 185, 20, 0, 0, 0`, excluding both it and its checked swap mate 4:5. This brings the count to seven of 26 excluded bridge representatives.

For 3:2 (target 866, mate 3:4), exact second slices now cover `[0,2800000)` with aggregate visits `1, 32447, 1366840, 9658470, 863206, 238, 0`. For 4:0 (target 1680, mate 4:1), exact slices covered `[0,12950000)` with `1, 144362, 7034892, 19200992, 1505962, 2067, 0` and `[12950000,18200000)` with `1, 104873, 5157263, 16960336, 2094805, 5223, 0`. The aggregates count the root once per range. Both bridges remain open beyond those intervals; the final interrupted slices count for neither.

The two-T4 sweep of bridge 4:0 (target 1680) completed its last second-index interval, `[18200000,20671735)`, in 30 exact slices with aggregate visits `1, 42275, 3731646, 19086540, 3075372, 9392, 0`. Combining it with the two preceding disjoint ranges covers the complete bank, yielding `1, 291510, 15923801, 55247868, 6676139, 16682, 0` with the root counted once. The checked swap gives the same exclusion for 4:1. The full sweep of 4:8 (target 1692, mate 4:10) also completed, with visits `1, 40604, 1814291, 4100332, 263952, 65, 0`. Nine of 26 representatives are now excluded. The 4:6 sweep was interrupted and is uncredited.

The two-T4 3:2 replay added `[2800000,6040000)` (27 exact slices, aggregate visits `1, 28446, 1542924, 12809165, 1375344, 659, 0`) and `[16000000,20671735)` (38, `1, 42, 1079, 1084, 3, 0, 0`). The checked swap also covers 3:4 on those intervals. The only remaining second-index interval for that pair is `[6040000,16000000)`; no root-level closure follows.

## All T3-first choices at root 6400, two-T4 pattern

The final two second-index groups at 3:2 covered `[6040000,11000000)` (62 exact slices, visits `1, 727, 193932, 2286016, 228396, 245, 0`) and `[11000000,16000000)` (50, `1, 0, 0, 0, 0, 0, 0`). Together with the preceding audited slices they partition `[0,20671735)`. The full vector is `1, 61662, 3104775, 24754735, 2466949, 1142, 0`, with the root counted once, and the checked relabeling covers bridge 3:4.

The independent bridge enumeration partitions all eight T3 choices into the four pairs 3:0/1, 3:2/4, 3:3/5, and 3:6/7, all now excluded for this root and join multiset. Doubling the suffix visits for each orbit and counting the fixed root only once gives `1, 802142, 43634060, 462127514, 81191732, 233654, 0`, with no terminal. Only T4-first choices remain for this root in the two-T4 pattern.

A full sweep of 4:9 (target 1693, mate 4:11) also finished, with visits `1, 29, 241, 34, 0, 0, 0`. This brings the count to eleven of 26 representatives, leaving 15 T4-first representatives open. The attempted full sweeps at 4:12, 4:14, 4:15 and 4:18 were interrupted and are not credited. Neither the root nor the unrestricted length range is closed.

At two-T4 root 6400, second-index slices covered `[0,10500000)` for bridge 4:6 (target 1686, mate 4:7) with aggregate visits `1, 148707, 6912755, 18536071, 1534248, 2018, 0`, and `[0,14250000)` for 4:12 (target 1704, mate 4:13) with `1, 178742, 7483385, 18662456, 1231318, 1126, 0`. The vectors count the root once. Their suffixes are still open and the full-bank attempts for 4:20 and 4:21 were interrupted without credit.

For the separate one-T5 pattern, the independently enumerated T5 bridge 5:252 (target 2520) and its mate 5:253 enter a rotation class already occupied by the first block. No disjoint second block can start in that class. The exact full-bank replay confirmed visits `1, 0, 0, 0, 0, 0, 0`. Neither root is closed.

Two more T4-first representatives at two-T4 root 6400 are excluded:

- 4:6 (target 1686, mate 4:7): 57 exact second slices closed `[10500000,20671735)` with aggregate visits `1, 38164, 3835166, 16613600, 1860393, 3248, 0`. Together with `[0,10500000)` the full vector is `1, 186871, 10747921, 35149671, 3394641, 5266, 0`.
- 4:12 (target 1704, mate 4:13): 30 exact slices covered `[14250000,19650000)` (`1, 113180, 5470519, 18967817, 2602252, 8899, 0`); 41 finer slices closed `[19650000,20671735)` (`1, 7960, 1311117, 5960466, 718029, 1838, 0`). Combined with the preceding prefix, the full vector is `1, 299882, 14265021, 43590739, 4551599, 11863, 0`.

The full vectors count the root once and cover the complete second-index bank. The checked swap excludes the two mates. Thirteen of 26 representatives are now excluded. Full attempts for 4:24 and 4:25 were interrupted and do not count. Both root entries and the unrestricted range remain open.

At two-T4 root 6400, bridge 4:14 (target 1706, mate 4:16) completed both second-index groups: `[0,17760000)` in 74 exact slices (`1, 200064, 8595740, 21435935, 1430077, 1793, 0`), and `[17760000,20671735)` in 42 (`1, 46111, 3217976, 13624570, 1844789, 5611, 0`). The auditor found matching completion records for every interval in the final series. Together the groups partition the full bank; counting the root once gives `1, 246175, 11813716, 35060505, 3274866, 7404, 0`. The checked swap excludes its mate.

Bridge 4:15 (target 1707, mate 4:17) finished all 87 second-index slices over the full bank, with `1, 68849, 3545124, 9178826, 700518, 1617, 0`. Fifteen of 26 bridge representatives are now excluded in this pattern. Single full sweeps for 4:26 and 4:27 were interrupted and not credited. The root and the overall length range remain open.

Four more first-bridge pairs at two-T4 root 6400 are excluded:

| Representative | Target | Swap mate | Exact visits |
| --- | ---: | --- | --- |
| 4:18 | 1710 | 4:19 | `1, 189750, 10485190, 31246348, 2512316, 3448, 0` |
| 4:20 | 1712 | 4:22 | `1, 168542, 8288262, 22399042, 1770495, 2516, 0` |
| 4:28 | 1720 | 4:34 | `1, 19693, 842436, 1558386, 50277, 2, 0` |
| 4:29 | 1721 | 4:35 | `1, 18703, 772454, 1331415, 36133, 2, 0` |

For 4:18, 60 audited slices covered `[0,13200000)` (`1, 178271, 8562821, 22384749, 1623172, 1678, 0`) and 50 covered `[13200000,20671735)` (`1, 11479, 1922369, 8861599, 889144, 1770, 0`); the full vector counts the shared root once. Bridge 4:20 used 94 exact slices covering the full bank. The 4:28 and 4:29 runs each covered the full bank directly. Nineteen of 26 representatives are now excluded; the seven remaining T4 keys are 21, 24, 25, 26, 27, 38 and 40. Neither root is closed.

At two-T4 root 6400, 4:21 (target 1713, swap mate 4:23) closed in 104 exact second-index slices with full vector `1, 66420, 3686899, 9509803, 695971, 1496, 0`. Bridge 4:24 (target 1716, mate 4:30) closed in two groups: `[0,19600000)` in 98 slices with visits `1, 156282, 7098034, 17809821, 1261931, 1398, 0`, and `[19600000,20671735)` in 36 with `1, 844, 706439, 3784083, 424811, 1190, 0`. Together these groups partition the bank and give `1, 157126, 7804473, 21593904, 1686742, 2588, 0`, counting the common root once.

Twenty-one of 26 representatives are excluded. The five remaining T4 keys are 25, 26, 27, 38 and 40; the last two full-bank attempts hit the process cap and were not credited. Both roots and the unrestricted range remain open.

At the two-T4 root 6400, three more T4-first representatives are excluded:

| Representative | Target | Swap mate | Exact visits over the full bank |
| --- | ---: | --- | --- |
| 4:25 | 1717 | 4:31 | `1, 60582, 3346243, 9079057, 624196, 1362, 0` |
| 4:26 | 1718 | 4:32 | `1, 263111, 12711606, 38215825, 3894404, 9112, 0` |
| 4:27 | 1719 | 4:33 | `1, 66984, 3474859, 8782681, 542750, 1002, 0` |

The 4:25 and 4:27 runs each finished 115 exact second-index slices. Bridge 4:26 finished 84 slices over `[0,15120000)` with visits `1, 181018, 7766342, 19330779, 1368019, 1617, 0` and 56 slices over `[15120000,20671735)` with `1, 82093, 4945264, 18885046, 2526385, 7495, 0`; the full bank vector counts the root once. The checked relabeling transfers each result to its mate. Twenty-four of 26 representatives are excluded, leaving just 4:38 and 4:40 in this root and join pattern. The unrestricted range is unchanged.

At two-T4 root 6400, bridge 4:40 (target 1736, mate 4:42) completed all 109 second-index slices across the bank with visits `1, 61662, 3104775, 7875878, 528585, 167, 0`, ruling out both keys. The last pair, 4:38 (target 1734) and its mate 4:39, now has three audited groups:

| Second-index interval | Exact slices | Visits |
| --- | ---: | --- |
| `[0,15010000)` | 79 | `1, 233905, 11273378, 32608512, 3151521, 5224, 0` |
| `[15010000,19610000)` | 46 | `1, 101836, 5542789, 21985878, 3381402, 10515, 0` |
| `[19610000,19690000)` | 4 | `1, 1169, 49682, 85047, 2344, 0, 0` |

The common root is counted once per group. Only `[19690000,20671735)` remains for this pair; the interrupted slice at 19,690,000 is uncredited. Twenty-five of 26 representatives are excluded, but both root entries remain open.

## Two-T4 root 6400 closed

The final two second-index groups for bridge 4:38 were `[19690000,19710000)` (80 exact slices, visits `1, 75, 1735870, 11271524, 1900753, 5060, 0`) and `[19710000,20671735)` (39 exact slices, `1, 2330, 108208, 156822, 3092, 0, 0`). Combined with the three preceding groups, they partition the full second-index bank. The full vector is `1, 339315, 18709927, 66107783, 8439112, 20799, 0`, with the root counted once, and the checked swap excludes 4:39.

The [orbit ledger](weight-eight-six-joins-u54-6400-two-t4-orbits.tsv) records the exact vectors for all 26 representatives. The [independent coverage checker](audit-u54-6400-two-t4-orbits.py) reconstructs the occupied mask, all 52 admissible first bridges, and the swap orbits from the pinned census and permutation geometry. It rejects missing or duplicated keys or an incorrect mate. Doubling each suffix's visits and counting the fixed root once gives `1, 5977628, 310380048, 1271924058, 161063934, 404570, 0`, with no terminal. This is one completed normalized start, ordinal 6400 and bank row 19697574, in the two-T4 join pattern only. The separate one-T5 start at that ordinal remains open. The result does not rule out any unrestricted length.

## One-T5 first-bridge replay at root 6400

The [first-bridge series patch](w8d6-first-bridge-series.patch), applied after the third-index series patch, reuses the loaded bank across selected first bridges. `FIRST_SERIES` supplies one weight/key pair per line, and `FIRST_SERIES_SECONDS` limits each bridge. Each replay starts with the same root and full second-index bank. A capped replay is discarded before the next bridge. The [auditor](audit-u54-6400-first-series.py) independently reconstructs the target and swap mate, checks both marker streams and exact visit summaries, and rejects terminal paths. It reproduced the published controls for 3:3, 3:6 and 5:252, excluded the budget-capped control for 3:0, omitted a deliberately truncated replay and rejected a wrong target.

A six-second batch closed 10 new T5 representatives and capped nine selections, including T3:2. A second, three-second batch closed 10 more T5 representatives and capped 22. The [one-T5 orbit ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now lists 23 of 152 representatives: two T3 and 21 T5, each covering its checked mate. The two unclosed T3 representatives are 3:0 and 3:2. No capped or partial bridge is credited. The one-T5 root and unrestricted range remain open.

The next budgeted one-T5 series tested 35 fresh T5 first-bridge representatives. It completed 17 with no terminal and left 18 capped. The [one-T5 ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now accounts for 40 of 152 representatives, including the two previously closed T3 pairs.

The remaining T3 choices were split by second-block index. At root 6400, 3:0 (target 864, mate 3:1) completed 26 slices covering `[0,5200000)`, with aggregate visits `1, 21346, 8574651, 19659387, 963188, 492, 0`. Bridge 3:2 (target 866, mate 3:4) completed 13 slices covering `[0,2600000)`, with `1, 26189, 8863013, 21687783, 1087545, 206, 0`. Both vectors count the common root once, and the checked swap applies to the corresponding mate. No interrupted slices count. Neither T3 pair nor the one-T5 root is closed.

A four-second first-bridge batch at the one-T5 start tested 35 fresh T5 representatives. It excluded 21 and capped 14, so the [one-T5 orbit ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now records 61 of 152 representatives. No root was excluded by the separate selected-root retries.

For 3:0 (and checked swap mate 3:1), 11 exact second-index slices covered `[17000000,18100000)` with visits `1, 16499, 4746693, 16881904, 2112188, 3473, 0`. This adds a disjoint interval to the existing prefix `[0,5200000)`. For 3:2 (and mate 3:4), 37 exact slices covered `[17000000,20671735)` with visits `1, 42, 12547, 5273, 13, 0, 0`, leaving the gap `[2600000,17000000)` after the earlier prefix. Each aggregate counts the common root once. Neither pair is complete.

The last fresh T5 first-bridge batch tested 27 representatives and ruled out 18. The [one-T5 ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now records 79 of 152 representatives. An independent enumeration and reconciliation of the replay markers accounts for all 148 T5 representatives: 77 excluded, 71 capped and still open. The two remaining T3 representatives also remain open.

For 3:0/1, exact slices covered `[19800000,20671735)` (35 slices, visits `1, 2229, 875205, 1484737, 29154, 9, 0`) and `[18100000,18580000)` (12 slices, `1, 21878, 4446190, 13542318, 1940022, 2377, 0`). Together with earlier coverage, its gaps are `[5200000,17000000)` and `[18580000,19800000)`. For 3:2/4, eight further slices covered `[2600000,3400000)` with `1, 11744, 6146398, 20416261, 1803405, 689, 0`, leaving `[3400000,17000000)`. The aggregate vectors count the common root once; no interrupted slice was credited.

Replaying the first 16 capped T5 representatives with nine seconds each completed keys 36 (target 2208, mate 37) and 47 (target 2239, mate 55), with per-bridge visit vectors in the [one-T5 orbit ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv). Fourteen remained capped and uncredited. This brings the exact total to 81 of 152 representatives.

At the same one-T5 start, ten exact second-index slices for 3:0/1 covered `[5200000,6150000)` with aggregate visits `1, 12599, 4521862, 12602094, 945145, 986, 0`. The remaining gaps for this pair are `[6150000,17000000)` and `[18580000,19800000)`. For 3:2/4, the two audited series totaling 60 slices cover `[8000000,17000000)`; neither had any eligible second block, giving the aggregate `1, 0, 0, 0, 0, 0, 0`. Joining the already checked prefix and suffix leaves just `[3400000,8000000)` for 3:2/4. Neither bridge pair is yet complete.

A nine-second retry of 18 capped T5 representatives excluded six more and left 12 capped. The [one-T5 orbit ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now records 87 of 152 representatives.

For 3:0/1, two exact second-index slices advanced the later interval to 18,630,000 with visits `1, 1941, 1143399, 7013355, 1936155, 9030, 0` over `[18580000,18630000)`. The remaining gaps are `[6150000,17000000)` and `[18630000,19800000)`. For 3:2/4, 33 exact slices covered `[3400000,6040000)` with `1, 22960, 8210682, 18836854, 1051268, 423, 0`, leaving only `[6040000,8000000)`. Both vectors count the common root once. No capped bridge or incomplete slice was credited.

A longer-budget retry of 18 T5 representatives yielded four exact exclusions, 13 capped attempts and one incomplete attempt. The interrupted representative, 5:186, remains open.

At one-T5 root 6400, the last gap for 3:2/4 closed in two audited groups: `[6040000,7000000)` (24 slices, visits `1, 727, 1733284, 7156551, 452677, 333, 0`) and `[7000000,8000000)` (25, `1, 0, 0, 0, 0, 0, 0`). The combined checked groups partition the entire second-index bank, and their full vector with the root counted once is `1, 61662, 24965924, 68102722, 4394908, 1651, 0`. The independently checked swap gives the same exclusion for 3:4. The [one-T5 ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now records 92 of 152 exact representatives. Only 3:0/1 remains among the four T3 pairs; there are also 59 open T5 representatives. The one-T5 root and overall length range remain open.

An eight-second replay of 20 capped T5 representatives, including the previously interrupted key 186, closed three: 5:217/241, 5:274/276 and 5:286/292. The other 17 again capped and were not credited. The [one-T5 ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now records 95 of 152 representatives, and every T5 representative has had an initial run and, if needed, a longer retry.

For the last T3 pair, 3:0/1, 18 exact second-index slices covered `[6150000,7500000)` with visits `1, 15862, 6273271, 17875614, 905572, 325, 0`, and 19 covered `[19200000,19675000)` with `1, 6336, 1957814, 3455304, 84780, 7, 0`. The remaining gaps are `[7500000,17000000)`, `[18630000,19200000)` and `[19675000,19800000)`. Both vectors count the common root once. No selected full-root retry completed in this pass.

A 15-second pass over ten previously capped T5 representatives ruled out eight. The [one-T5 orbit ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now records 103 of 152 exact representatives. The other two and all capped whole-root attempts remain uncredited.

At the final T3 pair 3:0/1, six exact second-index slices covered `[13500000,14100000)` with visits `1, 14092, 5303405, 17294808, 1371577, 689, 0`. Four finer slices covered `[19675000,19695000)` with `1, 276, 84847, 164861, 5004, 0, 0`. The remaining second-index gaps are now `[7500000,13500000)`, `[14100000,17000000)`, `[18630000,19200000)` and `[19695000,19800000)`. No open start was excluded by this pass.

A 15-second retry excluded nine of ten previously capped T5 representatives. The [one-T5 orbit ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now covers 112 of 152 exact representatives.

For 3:0/1, exact second-index slices covered `[19695000,19697550)` (51, with visits `1, 54, 31998, 40598, 368, 0, 0`), `[19697550,19697574)` (24 singleton slices, `1, 1, 1320235, 3745135, 187540, 52, 0`), and `[19697575,19800000)` (38, `1, 101, 38517, 28975, 379, 0, 0`). The two right-hand groups combine without overlap and count the root once. The singleton at 19,697,574 hit the cap, so only that singleton remains in the final gap. Earlier gaps `[7500000,13500000)`, `[14100000,17000000)` and `[18630000,19200000)` still need replay. Neither this bridge pair nor the one-T5 root is yet closed.

All ten T5 representatives in the latest 15-second retry completed exactly. The [one-T5 orbit ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now records 122 of 152 exact representatives, leaving 29 T5 pairs and the final T3 pair.

For 3:0/1 at the remaining second singleton 19697574, the checked third-index groups covered `[0,8000000)` (80 slices, visits `1, 1, 2845648, 15786614, 1447362, 932, 0`), `[18000000,19600000)` (16, `1, 1, 762672, 11502142, 3525632, 16628, 0`), and `[19900000,20671735)` (26, `1, 1, 191956, 393392, 9762, 0, 0`). Each aggregate counts the common first two blocks once. The singleton still needs third-index checks on `[8000000,18000000)` and `[19600000,19900000)`. Separate second-index gaps from the prior checkpoint also remain. No whole-start exclusion or unrestricted length change follows.

All ten representatives in the latest 15-second T5 batch completed with no terminal. The [one-T5 orbit ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now contains 132 of 152 representatives. Nineteen T5 pairs and the last T3 pair remain open.

For the hard second singleton 19697574 at 3:0/1, three exact third-index groups closed `[8000000,12000000)` (40 slices, visits `1, 1, 1606932, 15324894, 2498020, 7406, 0`), `[15000000,18000000)` (38, `1, 1, 1857368, 13219354, 2232214, 5336, 0`), and `[19600000,19900000)` (38, `1, 1, 81718, 5439850, 1809554, 7948, 0`). The vectors count both fixed blocks once. With the earlier ranges, only `[12000000,15000000)` remains on the third-index partition for this singleton. Separate second-index gaps still remain, and the whole-root retries were capped.

Nine of ten T5 retries finished exactly at the 15-second budget; the [one-T5 orbit ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now records 141 of 152 exact representatives. Ten T5 representatives and T3:0 remain open.

For 3:0/1, the hard second singleton 19697574 is now fully excluded. The final third-index gap `[12000000,15000000)` finished in 75 exact slices with `1, 1, 1701472, 12614070, 2556832, 6604, 0`. The checked groups form a gap-free third-index partition and give `1, 1, 9047766, 74280316, 14079376, 44854, 0` counting the common first two blocks once. This completes the singleton, not the whole bridge. Exact second-index slices also advanced coverage over `[7500000,8050000)` (11 slices, `1, 16072, 4520902, 12420722, 1016014, 914, 0`) and `[18630000,18646000)` (two, `1, 703, 735817, 5369517, 1293769, 5761, 0`). The remaining second-index gaps are `[8050000,13500000)`, `[14100000,17000000)` and `[18646000,19200000)`.

All seven representatives in the latest 20-second T5 retry finished with no terminal. The [one-T5 orbit ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv) now contains 148 of 152 exact representatives. Only T5 keys 0, 6 and 78, and T3 key 0, remain; each represents a checked swap pair.

For T3:0/1, the following second-index ranges finished exactly: `[10500000,11085000)` (nine slices, visits `1, 8381, 6607910, 18629931, 1139573, 1160, 0`), `[14100000,14520000)` (six, `1, 17447, 4241486, 14087026, 2099840, 2683, 0`), and `[19000000,19200000)` (40, `1, 1905, 459039, 575856, 4359, 0, 0`). Each vector counts the common root once. The remaining second-index gaps are `[8050000,10500000)`, `[11085000,13500000)`, `[14520000,17000000)` and `[18646000,19000000)`. No unrestricted length changes.

The final three T5 representatives (keys 0, 6 and 78) completed exactly at the longer budget and are in the [one-T5 ledger](weight-eight-six-joins-u54-6400-one-t5-orbits.tsv). An independent reconstruction of the first-bridge targets and checked swap pairs verifies coverage of all 296 T5 keys and six of eight T3 keys. Only 3:0/1 remains.

For that pair, the audited second-index replays added `[8050000,8258000)` with visits `1, 5423, 2841893, 11214542, 1188364, 2773, 0`; `[11085000,11850000)` with `1, 16979, 5060216, 13495686, 779100, 119, 0`; `[16500000,16800000)` with `1, 8306, 2506035, 6632182, 500891, 327, 0`; and `[18646000,18650000)` with `1, 60, 8059, 5401, 9, 0, 0`. Each aggregate counts the root once. Remaining gaps: `[8258000,10500000)`, `[11850000,13500000)`, `[14520000,16500000)`, `[16800000,17000000)`, and `[18650000,19000000)`. Neither the last pair nor the root is closed.

The last one-T5 bridge pair, 3:0/1, gained four disjoint exact second-index groups:

| Interval | Finished slices | Aggregate visits |
| --- | ---: | --- |
| `[10300000,10500000)` | 8 | `1, 1860, 524685, 743238, 13682, 0, 0` |
| `[13000000,13500000)` | 20 | `1, 8067, 2866055, 10148271, 797018, 756, 0` |
| `[16800000,17000000)` | 40 | `1, 4218, 1497935, 4789431, 373778, 343, 0` |
| `[18800000,18975000)` | 35 | `1, 4253, 1339010, 3045834, 122648, 1, 0` |

Remaining gaps: `[8258000,10300000)`, `[11850000,13000000)`, `[14520000,16500000)`, `[18650000,18800000)`, and `[18975000,19000000)`. A finer attempt at the last gap did not finish its first 1,000-index slice and is not credited. The checked swap transfers each exact result to the mate. Neither the whole start nor an unrestricted length is ruled out by these splits.

The last one-T5 bridge pair at root 6400, 3:0/1, gained six exact second-index groups. Each visit vector counts the root once.

| Interval | Finished slices | Aggregate visits |
| --- | ---: | --- |
| `[8258000,8898000)` | 16 | `1, 10644, 3523379, 9073451, 433179, 118, 0` |
| `[11850000,12290000)` | 11 | `1, 6375, 3011291, 11233467, 1075664, 570, 0` |
| `[14520000,14840000)` | 8 | `1, 13995, 2950385, 9437018, 1242350, 1147, 0` |
| `[18975000,18975320)` | 16 | `1, 6, 14130, 60383, 2622, 0, 0` |
| `[18976000,18980000)` | 40 | `1, 28, 4538, 337, 0, 0, 0` |
| `[18980000,19000000)` | 40 | `1, 259, 36349, 34788, 164, 0, 0` |

The [second-index ledger](weight-eight-six-joins-u54-6400-one-t5-second-coverage.tsv) consolidates 593 disjoint, audited intervals for this pair. One is the exact singleton 19697574; its [third-index ledger](weight-eight-six-joins-u54-6400-one-t5-third-coverage.tsv) covers the entire third-index bank in 313 slices. The second-index union covers 16,749,055 of 20,671,735 bank positions (not the number of admissible second blocks). Counting the common root once, the covered representative visits are `1, 238196, 91114967, 319066487, 36643472, 78966, 0`.

Remaining second-index gaps: `[8898000,10300000)`, `[12290000,13000000)`, `[14840000,16500000)`, `[18650000,18800000)` and `[18975320,18976000)`. The unfinished slice `[18975320,18975340)` reached second index 18975325; it is not counted. These ledgers record checked subtrees, not a whole-root or unrestricted length exclusion.

The narrow gap `[18975320,18976000)` at one-T5 root 6400, bridge pair 3:0/1, is fully accounted for. Exact second-index replays completed `[18975320,18975325)` (five slices, visits `1, 1, 446996, 2458764, 184113, 49, 0`) and `[18975326,18976000)` (337 slices, `1, 1, 3241, 7645, 101, 0, 0`). The intervening singleton 18975325 needed an independent third-index replay. Its [197 exact slices](weight-eight-six-joins-u54-6400-one-t5-third-18975325-coverage.tsv) partition the complete filtered bank `[0,20671735)`; their aggregate, counting the common first two blocks once, is `1, 1, 4392743, 30191030, 5071653, 16730, 0`. The [third-slice auditor](audit-u54-6400-third-slices.py) checks the specified second index against the trace, not just the selected interval.

Exact second-index checks also advanced `[8898000,9298000)` (ten slices, `1, 12960, 3218648, 8406263, 641436, 379, 0`). The [updated second-index ledger](weight-eight-six-joins-u54-6400-one-t5-second-coverage.tsv) gives 946 disjoint rows spanning 17,149,735 bank positions. With the root counted once, the representative visits across credited positions are `1, 251159, 99176595, 360130189, 42540775, 96124, 0`. The remaining gaps are `[9298000,10300000)`, `[12290000,13000000)`, `[14840000,16500000)`, and `[18650000,18800000)`. The attempt starting at 18650000 did not finish its first slice. The bridge mate follows by the checked swap; neither this whole root nor any unrestricted length is ruled out by the partial partition.

Exact second-index replay advanced the last one-T5 bridge pair at root 6400, 3:0/1. Each visit vector counts the root once.

| Interval | Finished slices | Aggregate visits |
| --- | ---: | --- |
| `[9298000,9378000)` | 4 | `1, 3125, 1626470, 6518948, 889106, 1893, 0` |
| `[12290000,12890000)` | 24 | `1, 11845, 3416328, 7593355, 533133, 272, 0` |
| `[14840000,14880000)` | 1 | `1, 2519, 423967, 1435604, 219158, 380, 0` |
| `[18653893,18660000)` | 34 | `1, 120, 22736, 19664, 279, 0, 0` |
| `[18660000,18800000)` | 40 | `1, 2999, 826676, 1820289, 38736, 3, 0` |

The [updated second-index ledger](weight-eight-six-joins-u54-6400-one-t5-second-coverage.tsv) records 1,049 disjoint rows covering 18,015,842 bank positions, with aggregate visits `1, 271767, 105492772, 377518049, 44221187, 98672, 0`. Remaining gaps: `[9378000,10300000)`, `[12890000,13000000)`, `[14880000,16500000)`, `[18650000,18653893)`. A [separate third-index replay](weight-eight-six-joins-u54-6400-one-t5-third-18653892-coverage.tsv) fixed second index 18653892 and finished 172 disjoint exact slices covering `[0,19640000)`, with visits `1, 1, 2884156, 20128710, 4662398, 22688, 0` counting the first two blocks once. The tail at third index 19640000 and above is still open, so the singleton has not been credited in the second-index ledger. No whole start or unrestricted playlist length is excluded by these splits.

At root 6400, one-T5 bridge pair 3:0/1, the final third-index tail `[19640000,20671735)` for second index 18653892 finished in 104 exact slices. The [complete partition](weight-eight-six-joins-u54-6400-one-t5-third-18653892-coverage.tsv) has 276 disjoint slices, with visits `1, 1, 3015706, 22884318, 5913601, 33549, 0` counting the common first two blocks once. The singleton is now credited as a third-partition row in the second-index ledger.

Additional exact second-index groups (root counted once):

| Interval | Finished slices | Aggregate visits |
| --- | ---: | --- |
| `[10200000,10300000)` | 4 | `1, 489, 102224, 90621, 305, 0, 0` |
| `[12890000,13000000)` | 37 | `1, 1667, 1143911, 3879341, 266777, 163, 0` |
| `[14880000,14918000)` | 19 | `1, 2217, 946380, 3799013, 867838, 3404, 0` |
| `[15700000,15975000)` | 11 | `1, 9357, 2149746, 6491611, 594068, 280, 0` |
| `[16300000,16500000)` | 20 | `1, 3721, 806904, 1643254, 60111, 0, 0` |
| `[18650000,18653892)` | 49 | `1, 21, 469446, 2435205, 294412, 102, 0` |

With the singleton and the contiguous lower slice, the late gap `[18650000,18800000)` is closed. The central gap `[12890000,13000000)` is also closed. The [second-index ledger](weight-eight-six-joins-u54-6400-one-t5-second-coverage.tsv) now records 1,190 disjoint rows covering 18,742,735 bank positions; aggregate representative visits are `1, 289240, 114127089, 418741412, 52218299, 136170, 0`. The only remaining gaps are `[9378000,10200000)`, `[14918000,15700000)`, `[15975000,16300000)`. The representative and its checked mate remain open until those gaps are exactly settled. The unrestricted length range is unchanged.

At root 6400, one-T5 bridge pair 3:0/1, second index 14918223 was isolated between exact second-index slices. Its [173 audited third-index slices](weight-eight-six-joins-u54-6400-one-t5-third-14918223-coverage.tsv) partition all `[0,20671735)` bank positions. Counting the common first two blocks once, exact visits are `1, 1, 498671, 3622510, 1124051, 9061, 0`. The cap at that second index is resolved and the singleton is now credited in the second-index ledger.

The separate singleton 9389318 is also exact: its [complete third-index replay](weight-eight-six-joins-u54-6400-one-t5-third-9389318-coverage.tsv) covers the bank in 173 disjoint slices, vector `1, 1, 362653, 2384254, 300541, 465, 0`. It is credited separately, counting the common first two blocks once.

Other exact second-index replays (root counted once):

| Interval | Finished slices | Aggregate visits |
| --- | ---: | --- |
| `[9378000,9389318)` | 91 | `1, 233, 95701, 373535, 15799, 0, 0` |
| `[9389319,9500000)` | 32 | `1, 3667, 757577, 1674594, 126447, 34, 0` |
| `[9650000,9750000)` | 20 | `1, 2784, 655544, 1453700, 94137, 39, 0` |
| `[9750000,9930000)` | 18 | `1, 8272, 1662835, 4739478, 633515, 849, 0` |
| `[14918000,14918223)` | 23 | `1, 12, 86787, 546550, 107199, 132, 0` |
| `[14918224,15033224)` | 23 | `1, 3915, 1334958, 4090109, 452047, 1085, 0` |
| `[15300000,15700000)` | 27 | `1, 8328, 2195657, 4748385, 279474, 123, 0` |
| `[16100000,16300000)` | 34 | `1, 3266, 899036, 1718797, 45108, 0, 0` |

The [updated second-index ledger](weight-eight-six-joins-u54-6400-one-t5-second-coverage.tsv) has 1,460 disjoint rows covering 19,859,959 bank positions. Covered representative visits are `1, 319719, 122676508, 444093324, 55396617, 147958, 0` with the root counted once. Remaining gaps: `[9500000,9650000)`, `[9930000,10200000)`, `[15033224,15300000)`, `[15975000,16100000)`. The representative and its mate are not yet excluded in full. No new whole-root retry was counted and no unrestricted length bound changed.

Exact second-index replays for one-T5 root 6400, bridge pair 3:0/1 (root counted once):

| Interval | Finished slices | Aggregate visits |
| --- | ---: | --- |
| `[9500000,9650000)` | 19 | `1, 5358, 1156811, 2860053, 214431, 29, 0` |
| `[9930000,9966000)` | 20 | `1, 1790, 1063439, 4694958, 881326, 2726, 0` |
| `[15033224,15037425)` | 43 | `1, 60, 310036, 1531020, 110933, 8, 0` |
| `[15037426,15285426)` | 31 | `1, 5170, 1309262, 2598798, 81091, 2, 0` |
| `[15975000,15999863)` | 63 | `1, 977, 193900, 485397, 65965, 20, 0` |
| `[15999864,16100000)` | 41 | `1, 1399, 961223, 4452681, 524406, 244, 0` |

The [third-index ledger for second index 15999863](weight-eight-six-joins-u54-6400-one-t5-third-15999863-coverage.tsv) covers all 173 slices (visits `1, 1, 11471, 85572, 12608, 2, 0`). The singleton is credited and the entire second-index gap `[15975000,16100000)` is closed. At second index 15037425, the [third-index replay](weight-eight-six-joins-u54-6400-one-t5-third-15037425-coverage.tsv) covered `[0,19680000)` in 184 slices (visits `1, 1, 2344879, 16807804, 3252093, 9306, 0`). The remaining third-index tail is open, so this singleton is not credited.

The [second-index ledger](weight-eight-six-joins-u54-6400-one-t5-second-coverage.tsv) contains 1,678 rows covering 20,423,160 bank positions (representative visits `1, 334474, 127682650, 460801803, 57287377, 150989, 0`). The remaining gaps are `[9966000,10200000)`, `[15037425,15037426)`, `[15285426,15300000)`. The [combined coverage checker](audit-u54-6400-one-t5-coverage.py) independently rebuilds all first-bridge targets and verifies that each credited singleton matches a complete third partition. It refuses to emit a whole-root row while any gap remains. No whole root or unrestricted length is excluded here.

Three exact third-index partitions are now fully credited at root 6400, one-T5 pair 3:0/1 (each vector counts the common first two blocks once):

- [Second index 15037425](weight-eight-six-joins-u54-6400-one-t5-third-15037425-coverage.tsv): 284 disjoint slices, visits `1, 1, 2432384, 18462454, 3693910, 10492, 0`.
- [Second index 9967586](weight-eight-six-joins-u54-6400-one-t5-third-9967586-coverage.tsv): 173 disjoint slices, visits `1, 1, 202082, 1506936, 265113, 1182, 0`.
- [Second index 15291919](weight-eight-six-joins-u54-6400-one-t5-third-15291919-coverage.tsv): 173 disjoint slices, visits `1, 1, 1187636, 7714538, 915094, 2348, 0`.

Additional exact second-index replays (common root counted once):

| Interval | Slices | Visits |
| --- | ---: | --- |
| `[9966000,9967586)` | 40 | `1, 83, 54703, 121223, 5142, 0, 0` |
| `[9967587,9982587)` | 3 | `1, 448, 69057, 111896, 6931, 0, 0` |
| `[10060000,10184000)` | 31 | `1, 2021, 574795, 960585, 13254, 0, 0` |
| `[10184000,10187600)` | 30 | `1, 43, 24138, 46258, 1087, 0, 0` |
| `[15285426,15291826)` | 32 | `1, 92, 37440, 68891, 686, 0, 0` |
| `[15291826,15291919)` | 12 | `1, 2, 160827, 1501383, 105254, 16, 0` |
| `[15291920,15300000)` | 51 | `1, 75, 13952, 3102, 8, 0, 0` |

The [second-index ledger](weight-eight-six-joins-u54-6400-one-t5-second-coverage.tsv) now contains 1,880 exact rows, covering 20,581,922 bank positions with representative visits `1, 337241, 132439664, 491299069, 62293856, 165027, 0`. Remaining gaps: `[9982587,10060000)`, `[10187600,10200000)`. This credits partial subtrees only; no whole start or unrestricted length is excluded by this update.

Exact second-index replays for one-T5 root 6400, bridge pair 3:0/1 (root counted once):

| Interval | Finished slices | Aggregate visits |
| --- | ---: | --- |
| `[9982587,9985380)` | 112 | `1, 112, 166813, 821382, 112729, 72, 0` |
| `[9985381,10025000)` | 80 | `1, 833, 195693, 262769, 7658, 0, 0` |
| `[10025000,10055800)` | 88 | `1, 915, 141238, 193930, 5698, 0, 0` |
| `[10187600,10187687)` | 18 | `1, 2, 177256, 801869, 32754, 2, 0` |
| `[10187688,10200000)` | 50 | `1, 132, 32974, 40410, 787, 0, 0` |

The hard second index 10187687 is closed by a [complete third-index partition](weight-eight-six-joins-u54-6400-one-t5-third-10187687-coverage.tsv) of 173 exact slices, visits `1, 1, 1300416, 8797285, 1008638, 2192, 0`. It closes the gap that ended at 10200000. Second index 9985380 has a [third-index replay](weight-eight-six-joins-u54-6400-one-t5-third-9985380-coverage.tsv) of 173 exact slices covering `[0,20671735)`, visits `1, 1, 646864, 4477840, 1025489, 4701, 0`. It is fully credited.

Additional second-index checks:

| Interval | Finished slices | Aggregate visits |
| --- | ---: | --- |
| `[10055800,10055935)` | 9 | `1, 3, 883, 1118, 3, 0, 0` |
| `[10055945,10060000)` | 102 | `1, 71, 14808, 22093, 88, 0, 0` |
| `[10055935,10055944)` | 9 | `1, 3, 159172, 858995, 70724, 3, 0` |

The [second-index ledger](weight-eight-six-joins-u54-6400-one-t5-second-coverage.tsv) now records 2,350 disjoint rows covering 20,671,734 bank positions, with representative visits `1, 339314, 135275781, 507576760, 64558424, 171997, 0`. The remaining gaps are `[10055944,10055945)`. The last pair remains open until all of them are audited. The unrestricted length range is unchanged.

#### One-T5 root 6400 closed

The last second index, 10055944, now has a [complete third-index partition](weight-eight-six-joins-u54-6400-one-t5-third-10055944-coverage.tsv): 228 exact slices spanning `[0,20671735)`, with visits `1, 1, 1282725, 7630912, 1143035, 4292, 0` counting the common first two blocks once. Its final 74 slices cover `[18480000,20671735)`. There are no terminal paths.

The [second-index ledger](weight-eight-six-joins-u54-6400-one-t5-second-coverage.tsv) is now gap-free: 2,351 disjoint rows cover all 20,671,735 bank positions. The remaining representative 3:0 has exact visits `1, 339315, 136558506, 515207672, 65701459, 176289, 0`; the checked swap gives its mate 3:1. The [coverage checker](audit-u54-6400-one-t5-coverage.py), run against the ledgers read back from main, validated coverage of all 304 first-bridge keys and each nested partition. The whole-root vector is `1, 42501464, 666135692, 1772667712, 188630360, 457102, 0` with the root counted only once. The normalized start at bank offset 19697574 is now ruled out in **both** U54 patterns (the two-T4 case was already closed). The unrestricted range remains 5,901–5,905 plays.

Two selected U54 batches were replayed from a clean rebuild of the pinned bank and ordered census. Completed with no terminal: two-t4 start 2724 (bank offset 12411086); two-t4 start 2848 (bank offset 12927317); two-t4 start 3784 (bank offset 14894319); one-t5 start 3771 (bank offset 14890195). The [replay ledger](weight-eight-six-joins-u54-replayed-roots.tsv) records only matched, zero-terminal completions. Roots that hit the per-start budget or the overall cap remain in the frontier. This does not settle an unrestricted playlist length.

Two selected U54 batches were replayed against the pinned bank and ordered census. Completed with no terminal: two-t4 start 4117 (bank offset 15882689); two-t4 start 4121 (bank offset 15888450); two-t4 start 4124 (bank offset 15899505); one-t5 start 3890 (bank offset 15211240); one-t5 start 4121 (bank offset 15888450); two-t4 start 4782 (bank offset 17456687); one-t5 start 4390 (bank offset 16654769). The [replay ledger](weight-eight-six-joins-u54-replayed-roots.tsv) records only matched, zero-terminal completions. Roots that hit the per-start budget or the overall cap remain in the frontier. This does not settle an unrestricted playlist length.

Two selected U54 batches were replayed against the pinned bank and ordered census. Completed with no terminal: one-t5 start 4782 (bank offset 17456687); one-t5 start 4906 (bank offset 17497452); one-t5 start 4910 (bank offset 17498530); one-t5 start 4924 (bank offset 17503370); two-t4 start 5474 (bank offset 18032901); two-t4 start 5476 (bank offset 18035495); two-t4 start 5478 (bank offset 18049363); one-t5 start 5273 (bank offset 17678167). The [replay ledger](weight-eight-six-joins-u54-replayed-roots.tsv) records only matched, zero-terminal completions. Roots that hit the per-start budget or the overall cap remain in the frontier. This does not settle an unrestricted playlist length.

Two selected U54 batches were replayed against the pinned bank and ordered census. Completed with no terminal: two-t4 start 5318 (bank offset 17798459); one-t5 start 5478 (bank offset 18049363). The [replay ledger](weight-eight-six-joins-u54-replayed-roots.tsv) records only matched, zero-terminal completions. Roots that hit the per-start budget or the overall cap remain in the frontier. This does not settle an unrestricted playlist length.

Two selected U54 batches were replayed against the pinned bank and ordered census. Completed with no terminal: two-t4 start 6466 (bank offset 20327689); one-t5 start 199 (bank offset 1511567); two-t4 start 2259 (bank offset 10055943); one-t5 start 2185 (bank offset 9931055); one-t5 start 2188 (bank offset 9931062); one-t5 start 2656 (bank offset 12001203). The [replay ledger](weight-eight-six-joins-u54-replayed-roots.tsv) records only matched, zero-terminal completions. Roots that hit the per-start budget or the overall cap remain in the frontier. This does not settle an unrestricted playlist length.

The [relabeling census](audit-u54-frontier-relabelings.py) tested every pure symbol relabeling that fixes a given root's occupied classes as a set and preserves each weight's first-bridge target set. Every weight-3 target begins with the same three distinct symbols, so a relabeling preserving that nonempty target set fixes those three symbols pointwise. The checker exhausts all `4!` assignments of the other symbols and tests each against the mask and both target arrays. On the [input frontier of 246 patterns and starts](https://github.com/xgirls-dev/seven-episode-haruhi-problem/blob/6695fb51330ddfffced63258e2e27e00888a3d3b/continuation/weight-eight-six-joins-u54-frontier.tsv), no nonidentity relabeling passed. As a control, both completed root-6400 patterns recovered the checked 5↔6 swap. This rules out reusing that same within-root relabeling shortcut on those open starts. A second check normalized each ending permutation to identity and compared the occupied-class mask, resources, and minimum rank. The 6,511 census roots have 6,511 distinct signatures, so there is no direct endpoint-and-mask relabeling that preserves these search parameters between different roots. Neither test rules out reversal or other search reductions.

Capped whole-start retries did not produce another exact root. Splitting root 6399 (bank offset 19697573) by its first long join did produce reproducible exclusions without relying on any relabeling. The [first-bridge ledger](weight-eight-six-joins-u54-6399-first-coverage.tsv) records 12 of 52 checked exact keys for two-T4 (4 weight-3 and 8 weight-4), and 72 of 304 for one-T5 (3 weight-3 and 69 weight-5). The [generic series auditor](audit-u54-first-series.py) verifies the pinned census, actual root and first-bridge target, consistent markers, and zero terminal count. It gave no credit to capped or unfinished keys and rejected deliberately mismatched root and target controls. Neither whole start is closed. The unrestricted length range is unchanged.

At root 6399 (bank offset 19697573), every one of the 296 weight-5 first joins is now exactly excluded in the one-T5 pattern. A 15-second retry also excluded weight-3 key 6. Only four first-bridge keys remain in that pattern: weight-3 keys 0, 1, 2, and 4. The separate two-T4 replay excluded 16 additional weight-4 keys, taking its exact total to 28 of 52. The [first-bridge ledger](weight-eight-six-joins-u54-6399-first-coverage.tsv) contains 300 of 304 one-T5 keys and 28 of 52 two-T4 keys; neither whole root is credited. The four capped one-T5 keys can now be split by second-block index. No unrestricted playlist length is ruled out by this update.

Root 6399 one-T5 weight-3 keys 2 and 4 are now exactly excluded by gap-free second-index partitions. The [direct root checker](audit-u54-direct-root-coverage.py) independently checked every target and allowed only complete, nonoverlapping second-index series to supply a first-bridge result. This brings the [first-bridge ledger](weight-eight-six-joins-u54-6399-first-coverage.tsv) to 302 of 304 one-T5 keys. The two surviving first-bridge checks are keys 0 and 1; each has a partial exact second-index ledger below.

| First bridge | Audited prefix | Exact slices | Aggregate visits |
| --- | --- | ---: | --- |
| [3:0](weight-eight-six-joins-u54-6399-one-t5-3-0-second.tsv) | `[0,18950000)` | 235 | `1, 36587, 12904858, 33261660, 2160136, 601, 0` |
| [3:1](weight-eight-six-joins-u54-6399-one-t5-3-1-second.tsv) | `[0,18550000)` | 221 | `1, 35483, 11863319, 28376381, 1512333, 294, 0` |
| [3:2](weight-eight-six-joins-u54-6399-one-t5-3-2-second.tsv) | `[0,20671735)` | 207 | `1, 6098, 2471879, 4583775, 174614, 12, 0` |
| [3:4](weight-eight-six-joins-u54-6399-one-t5-3-4-second.tsv) | `[0,20671735)` | 207 | `1, 6110, 2471055, 4587503, 174909, 12, 0` |

Each vector counts the common root once. Unfinished slices supply no exclusion. Neither the whole root nor an unrestricted length is ruled out.

#### One-T5 root 6399 closed

The final two first joins have complete, gap-free second partitions. [Weight-3 key 0](weight-eight-six-joins-u54-6399-one-t5-3-0-second.tsv) finishes in 379 slices, visits `1, 37778, 15123937, 44270688, 3105542, 788, 0`; [weight-3 key 1](weight-eight-six-joins-u54-6399-one-t5-3-1-second.tsv) finishes in 398, visits `1, 37787, 15129901, 44295786, 3107974, 788, 0`. Both cover all 20,671,735 bank positions with no terminal. The seam between overlapping replay ranges for key 1 was checked separately at `[18550000,18560000)`; overlapping slices were not double-counted.

All 304 first keys in the [root 6399 ledger](weight-eight-six-joins-u54-6399-first-coverage.tsv) are now exact for one-T5. The [direct root checker](audit-u54-direct-root-coverage.py) reconstructed their identities, independently credited the two full second partitions, and summed the normalized root vector `1, 5128379, 72867614, 148189322, 8747326, 1838, 0` with the common root counted once. Two-T4 at this start is still open. The unrestricted range remains 5,901–5,905 plays.

#### Two-T4 root 6399: 38 of 52 first joins checked

A ten-second cap per previously unresolved first join produced ten exact zero-terminal replays: weight-3 keys 2 and 4, and weight-4 keys 0, 1, 2, 4, 14, 20, 37 and 39. The [first-bridge ledger](weight-eight-six-joins-u54-6399-first-coverage.tsv) now records 38 of 52 exact checks for two-T4 at normalized start 6399 (bank offset 19697573). The 14 capped keys remain open: weight-3 keys 0 and 1, and weight-4 keys 6, 7, 8, 10, 12, 18, 24, 25, 30, 31, 36 and 38. No whole-root exclusion or unrestricted length improvement follows; the global U54 frontier remains 239 starts.

Two-T4 root 6399 (bank offset 19697573), weight-3 key 0, is exactly excluded: the [second-block ledger](weight-eight-six-joins-u54-6399-two-t4-3-0-second.tsv) covers all 20,671,735 bank positions in 207 nonoverlapping intervals. The direct checker independently matched the target and summed the vector `1, 37778, 1932717, 16145610, 1695138, 675, 0`, counting the common root once. The first-bridge ledger now has 39 of 52 two-T4 keys. Thirteen keys remain here; the global U54 frontier and unrestricted length range are unchanged.

All eight weight-3 first joins are now excluded at two-T4 root 6399. The [key 1 ledger](weight-eight-six-joins-u54-6399-two-t4-3-1-second.tsv) replays a gap-free 207-interval partition ending at 20,671,735 and sums to `1, 37787, 1933389, 16156959, 1695828, 675, 0` with the common root counted once. This brings the root to 40 of 52 exact first joins. Only weight-4 keys 6, 7, 8, 10, 12, 18, 24, 25, 30, 31, 36 and 38 remain. No whole-root or unrestricted length claim follows.

The [weight-4 key 6 replay](weight-eight-six-joins-u54-6399-two-t4-4-6-second.tsv) is complete at two-T4 root 6399. It covers all 20,671,735 second-block indices in 207 nonoverlapping slices, with normalized visits `1, 36328, 1502132, 3439336, 208105, 85, 0` and no terminal. The direct checker credits 41 of 52 first joins; 11 weight-4 keys remain. The U54 root frontier and overall length range are unchanged.

The [weight-4 key 7 replay](weight-eight-six-joins-u54-6399-two-t4-4-7-second.tsv) is complete at two-T4 root 6399. The direct checker credited 207 contiguous second-index slices covering all 20,671,735 positions, with vector `1, 36342, 1502376, 3441278, 208095, 85, 0` and no terminal. The first-bridge ledger is now 42 of 52 exact. The whole-root frontier and unrestricted length range are unchanged.

The [weight-4 key 8 replay](weight-eight-six-joins-u54-6399-two-t4-4-8-second.tsv) is complete at two-T4 root 6399. The direct checker credited 207 contiguous second-index slices covering all 20,671,735 positions, with vector `1, 30092, 1244244, 2787251, 151835, 31, 0` and no terminal. The first-bridge ledger is now 43 of 52 exact. The whole-root frontier and unrestricted length range are unchanged.

The [weight-4 key 10 replay](weight-eight-six-joins-u54-6399-two-t4-4-10-second.tsv) is complete at two-T4 root 6399. The direct checker credited 207 contiguous second-index slices covering all 20,671,735 positions, with vector `1, 30031, 1242920, 2784571, 151564, 31, 0` and no terminal. The first-bridge ledger is now 44 of 52 exact. The whole-root frontier and unrestricted length range are unchanged.

Two-T4 root 6399: audited weight-4 keys [12](weight-eight-six-joins-u54-6399-two-t4-4-12-second.tsv) (207 exact slices, full coverage) and [18](weight-eight-six-joins-u54-6399-two-t4-4-18-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 46 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 6399: audited weight-4 keys [24](weight-eight-six-joins-u54-6399-two-t4-4-24-second.tsv) (207 exact slices, full coverage) and [25](weight-eight-six-joins-u54-6399-two-t4-4-25-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 48 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 6399: audited weight-4 keys [30](weight-eight-six-joins-u54-6399-two-t4-4-30-second.tsv) (207 exact slices, full coverage) and [31](weight-eight-six-joins-u54-6399-two-t4-4-31-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 50 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 6399: audited weight-4 keys [36](weight-eight-six-joins-u54-6399-two-t4-4-36-second.tsv) (207 exact slices, full coverage) and [38](weight-eight-six-joins-u54-6399-two-t4-4-38-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 52 of 52 exact. The global U54 frontier and overall length range are unchanged.

#### Two-T4 root 6399 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6399-first-coverage.tsv) contains all 52 two-T4 first joins, and the [direct checker](audit-u54-direct-root-coverage.py) independently reproduced the root and targets, rechecking both final partitions against their aggregate rows. The normalized root visits are `1, 708485, 32043409, 96318202, 6846821, 1924, 0`, counting the common root once. No terminal remains for this root in either pattern. This removes one start from the U54 frontier; it does not rule out an unrestricted playlist length.

#### Two-T4 root 112 closed

The [first-bridge ledger](weight-eight-six-joins-u54-112-first-coverage.tsv) covers all 52 first keys. Fifty-one finished under the initial five-second per-key cap; the remaining weight-3 key 2 replayed exactly under a 35-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed all target identities and returned normalized root visits `1, 76874, 3112509, 5612450, 127334, 0, 0`, counting the common root once. This removes root 112 in the two-T4 pattern only; the one-T5 case at the same root remains open. The unrestricted length range is unchanged.

#### Two-T4 root 208 first-join split

The [first-bridge ledger](weight-eight-six-joins-u54-208-two-t4-first-coverage.tsv) records 41 exact zero-terminal replays at normalized root 208 (bank offset 1590569). With a five-second cap per key, the other 11 timed out and remain open: `3:2`, `3:3`, `4:2`, `4:3`, `4:12`, `4:13`, `4:20`, `4:26`, `4:27`, `4:32`, `4:38`. The [series auditor](audit-u54-first-series.py) validated scope and counters. The root itself remains open; the U54 frontier still has 237 starts and the unrestricted length range is unchanged.

#### Two-T4 root 208 closed

All 52 first joins are now exact in the [root 208 ledger](weight-eight-six-joins-u54-208-two-t4-first-coverage.tsv). Nine weight-4 keys replayed with the 15-second per-key cap; both remaining weight-3 keys, 2 and 3, completed under 42 seconds per key. The [direct checker](audit-u54-direct-root-coverage.py) recomputed all target identities and the normalized root visits `1, 209687, 9167872, 22222231, 957189, 84, 0`, with the common root counted once. No terminal occurred. Only the two-T4 case closes here; one-T5 at root 208 remains open. The unrestricted length range did not change.

#### Two-T4 root 1046 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1046-two-t4-first-coverage.tsv) covers all 52 keys. Every replay completed within its five-second per-key cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed their identities and the normalized root vector `1, 89848, 3514627, 5965186, 126664, 0, 0` with the common root counted once. This closes only the two-T4 case here; neither the one-T5 case nor any unrestricted playlist length is excluded by this replay.

#### Two-T4 root 1047 first-join split

The [first-bridge ledger](weight-eight-six-joins-u54-1047-two-t4-first-coverage.tsv) records 24 exact zero-terminal replays at root 1047 (bank offset 6210006). The remaining 28 joins have no exclusion credit: 23 hit the five-second per-key cap, and five were incomplete when the overall cap was reached. The uncredited keys are `3:2`, `3:3`, `3:4`, `3:5`, `3:6`, `4:2`, `4:3`, `4:8`, `4:9`, `4:10`, `4:11`, `4:16`, `4:20`, `4:21`, `4:22`, `4:24`, `4:26`, `4:27`, `4:28`, `4:30`, `4:32`, `4:34`, `4:38`, `4:39`, `4:40`, `4:41`, `4:42`, `4:43`. The root frontier and the unrestricted length range did not change.

A selected nine-second-per-key retry at two-T4 root 1047 excluded 11 more weight-4 joins; the [first-bridge ledger](weight-eight-six-joins-u54-1047-two-t4-first-coverage.tsv) is now 35 of 52 exact. Uncredited keys: `3:2`, `3:3`, `3:4`, `3:5`, `3:6`, `4:2`, `4:3`, `4:8`, `4:10`, `4:11`, `4:20`, `4:26`, `4:27`, `4:28`, `4:30`, `4:32`, `4:38`. The root remains open, and the unrestricted length range did not change.

A 17-second-per-key retry at two-T4 root 1047 excluded seven more weight-4 joins; the [first-bridge ledger](weight-eight-six-joins-u54-1047-two-t4-first-coverage.tsv) is now 42 of 52 exact. The five capped weight-4 keys and five untried-in-this-pass weight-3 keys remain open: `3:2`, `3:3`, `3:4`, `3:5`, `3:6`, `4:2`, `4:3`, `4:8`, `4:10`, `4:20`. The root frontier and unrestricted length range did not change.

The remaining five weight-4 joins at two-T4 root 1047 replayed exactly under a 34-second per-key cap. Weight-3 keys 5 and 6 also replayed exactly under a 32-second cap. The [first-bridge ledger](weight-eight-six-joins-u54-1047-two-t4-first-coverage.tsv) is now 49 of 52 exact; only weight-3 keys 2, 3, and 4 remain. No whole-root exclusion or unrestricted length improvement follows.

Two-T4 root 1047: audited weight-3 keys [2](weight-eight-six-joins-u54-1047-two-t4-3-2-second.tsv) (207 exact slices, full coverage). Completed partitions add 1 first-join exclusions. The first-bridge ledger is now 50 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 1047: audited weight-3 keys [3](weight-eight-six-joins-u54-1047-two-t4-3-3-second.tsv) (207 exact slices, full coverage). Completed partitions add 1 first-join exclusions. The first-bridge ledger is now 51 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 1047: audited weight-3 keys [4](weight-eight-six-joins-u54-1047-two-t4-3-4-second.tsv) (207 exact slices, full coverage). Completed partitions add 1 first-join exclusions. The first-bridge ledger is now 52 of 52 exact. The global U54 frontier and overall length range are unchanged.

#### Two-T4 root 1047 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1047-two-t4-first-coverage.tsv) has all 52 exact joins. The [direct checker](audit-u54-direct-root-coverage.py) reconciled the final gap-free second partition with its first-bridge row and counted the common root once. Normalized visits: `1, 785000, 37162341, 108659635, 6522870, 3972, 0`. There is no terminal. This removes the two-T4 case at root 1047; one-T5 at the same root remains open. The unrestricted length range is unchanged.

#### Two-T4 root 2313 first-join split

The [first-bridge ledger](weight-eight-six-joins-u54-2313-two-t4-first-coverage.tsv) records 40 exact zero-terminal replays at normalized root 2313 (bank offset 10527271). The [series auditor](audit-u54-first-series.py) verified the completed rows. The five-second per-key cap left `3:0`, `3:1`, `3:2`, `3:3`, `4:2`, `4:3`, `4:18`, `4:19`, `4:20`, `4:24`, `4:38`, `4:40` open. These partial exclusions do not change the root frontier or unrestricted length range.

#### Two-T4 root 2313 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2313-two-t4-first-coverage.tsv) covers all 52 keys. Forty keys were previously exact. Ten more completed within the 19-second per-key cap, and the two final weight-3 keys 0 and 1 completed with a 42-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed their identities and the normalized root vector `1, 245734, 10454589, 26454427, 1079282, 78, 0` with the common root counted once. This closes only the two-T4 case here; neither the one-T5 case nor any unrestricted playlist length is excluded by this replay.

#### Two-T4 root 2314 first-join split

The [first-bridge ledger](weight-eight-six-joins-u54-2314-two-t4-first-coverage.tsv) records six exact zero-terminal replays at normalized root 2314 (bank offset 10527272): `3:0`, `3:1`, `3:5`, `3:7`, `4:16`, `4:17`. Twenty-four keys hit the five-second per-key cap and 22 were incomplete when the overall cap stopped the run. The other 46 keys and the whole root remain open. The unrestricted length range did not change.

A targeted eight-second replay of weight-4 keys 22–43 at two-T4 root 2314 excluded 14 more joins. The [first-bridge ledger](weight-eight-six-joins-u54-2314-two-t4-first-coverage.tsv) is now 20 of 52 exact. Uncredited keys: `3:2`, `3:3`, `3:4`, `3:6`, `4:0`, `4:1`, `4:2`, `4:3`, `4:4`, `4:5`, `4:6`, `4:7`, `4:8`, `4:9`, `4:10`, `4:11`, `4:12`, `4:13`, `4:14`, `4:15`, `4:18`, `4:19`, `4:20`, `4:21`, `4:24`, `4:25`, `4:26`, `4:28`, `4:32`, `4:33`, `4:38`, `4:39`. The whole root remains open; the U54 frontier and unrestricted length range are unchanged.

A selected 13-second-per-key replay at two-T4 root 2314 added five weight-4 exclusions (keys 3, 5, 9, 11 and 13). The [first-bridge ledger](weight-eight-six-joins-u54-2314-two-t4-first-coverage.tsv) is now 25 of 52 exact. Nine additional retries hit the cap and supply no exclusion. The whole root, global frontier and unrestricted length range are unchanged.

A selected 18-second-per-key replay at two-T4 root 2314 added four weight-4 exclusions (keys 19, 21, 26 and 28). The [first-bridge ledger](weight-eight-six-joins-u54-2314-two-t4-first-coverage.tsv) is now 29 of 52 exact. Eight retries hit the cap and supply no exclusion. The whole root remains open and the overall length range is unchanged.

Two-T4 root 2314: audited weight-4 keys [18](weight-eight-six-joins-u54-2314-two-t4-4-18-second.tsv) (207 exact slices, full coverage). Completed partitions add 1 first-join exclusions. The first-bridge ledger is now 30 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: audited weight-4 keys [20](weight-eight-six-joins-u54-2314-two-t4-4-20-second.tsv) (207 exact slices, full coverage). Completed partitions add 1 first-join exclusions. The first-bridge ledger is now 31 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: audited weight-4 keys [24](weight-eight-six-joins-u54-2314-two-t4-4-24-second.tsv) (207 exact slices, full coverage) and [25](weight-eight-six-joins-u54-2314-two-t4-4-25-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 33 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: audited weight-4 keys [32](weight-eight-six-joins-u54-2314-two-t4-4-32-second.tsv) (207 exact slices, full coverage) and [33](weight-eight-six-joins-u54-2314-two-t4-4-33-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 35 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: audited weight-4 keys [38](weight-eight-six-joins-u54-2314-two-t4-4-38-second.tsv) (207 exact slices, full coverage) and [39](weight-eight-six-joins-u54-2314-two-t4-4-39-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 37 of 52 exact. The global U54 frontier and overall length range are unchanged.

A selected 29-second-per-key retry excluded weight-4 keys 2 and 4 at two-T4 root 2314, taking the [first-bridge ledger](weight-eight-six-joins-u54-2314-two-t4-first-coverage.tsv) to 39 of 52 exact. Five keys capped and one was incomplete; those supply no exclusion. The root is still open and the unrestricted length range did not change.

Two-T4 root 2314: audited weight-4 keys [0](weight-eight-six-joins-u54-2314-two-t4-4-0-second.tsv) (207 exact slices, full coverage) and [1](weight-eight-six-joins-u54-2314-two-t4-4-1-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 41 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: audited weight-4 keys [6](weight-eight-six-joins-u54-2314-two-t4-4-6-second.tsv) (207 exact slices, full coverage) and [7](weight-eight-six-joins-u54-2314-two-t4-4-7-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 43 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: audited weight-4 keys [8](weight-eight-six-joins-u54-2314-two-t4-4-8-second.tsv) (207 exact slices, full coverage) and [10](weight-eight-six-joins-u54-2314-two-t4-4-10-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 45 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: audited weight-4 keys [12](weight-eight-six-joins-u54-2314-two-t4-4-12-second.tsv) (207 exact slices, full coverage) and [14](weight-eight-six-joins-u54-2314-two-t4-4-14-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 47 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: audited weight-4 keys [15](weight-eight-six-joins-u54-2314-two-t4-4-15-second.tsv) (207 exact slices, full coverage). Completed partitions add 1 first-join exclusions. The first-bridge ledger is now 48 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: audited weight-3 keys [2](weight-eight-six-joins-u54-2314-two-t4-3-2-second.tsv) (184 exact slices, partial coverage). Incomplete partitions do not rule out the join. The first-bridge ledger is now 48 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: audited weight-3 keys [2](weight-eight-six-joins-u54-2314-two-t4-3-2-second.tsv) (196 exact slices, partial coverage) and [3](weight-eight-six-joins-u54-2314-two-t4-3-3-second.tsv) (189 exact slices, partial coverage). Incomplete partitions do not rule out the join. The first-bridge ledger is now 48 of 52 exact. The global U54 frontier and overall length range are unchanged.

Two-T4 root 2314: completed the last 11 slices for [weight-3 key 2](weight-eight-six-joins-u54-2314-two-t4-3-2-second.tsv) and last 18 slices for [weight-3 key 3](weight-eight-six-joins-u54-2314-two-t4-3-3-second.tsv). The full partitions contain 207 exact slices each; the direct auditor credits both joins. The first-bridge ledger is now 50 of 52 exact, with keys 3:4 and 3:6 open. The global frontier and length range are unchanged.

Two-T4 root 2314: audited weight-3 keys [4](weight-eight-six-joins-u54-2314-two-t4-3-4-second.tsv) (207 exact slices, full coverage) and [6](weight-eight-six-joins-u54-2314-two-t4-3-6-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 52 of 52 exact. The global U54 frontier and overall length range are unchanged.

#### Two-T4 root 2314 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2314-two-t4-first-coverage.tsv) covers all 52 keys. The four remaining weight-three keys each have complete exact second-index partitions. The [direct checker](audit-u54-direct-root-coverage.py) verified their sums against the first-bridge ledger and reconstructed the normalized root vector `1, 2029499, 100615477, 342202438, 29871175, 44877, 0`, counting the common root once. This excludes 2314 only in the two-T4 pattern; the one-T5 case and unrestricted length range remain open.

#### Two-T4 root 529 closed

The [first-bridge ledger](weight-eight-six-joins-u54-529-two-t4-first-coverage.tsv) covers all 52 keys. The bounded first-bridge series completed every key without a timeout, and the independent series auditor verified the terminal counts and the corresponding bridge targets. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed their identities and the normalized root vector `1, 103902, 4217811, 7747196, 220062, 0, 0` with the common root counted once. This closes only the two-T4 case here; neither the one-T5 case nor any unrestricted playlist length is excluded by this replay.

Two-T4 root 658: the [first-bridge ledger](weight-eight-six-joins-u54-658-two-t4-first-coverage.tsv) records 48 of 52 audited exact exclusions. All 44 weight-four keys are covered. Only weight-three keys 2, 3, 4 and 5 reached the seven-second cap; none counts as an exclusion. The global frontier and length range are unchanged.

#### Two-T4 root 658 closed

The [first-bridge ledger](weight-eight-six-joins-u54-658-two-t4-first-coverage.tsv) covers all 52 keys. The restricted first-bridge series completed all four previously capped keys within the 45-second per-key cap. The series auditor verified the terminal counts and bridge targets. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed their identities and the normalized root vector `1, 329068, 14312313, 31065382, 1261726, 145, 0` with the common root counted once. This closes only the two-T4 case here; neither the one-T5 case nor any unrestricted playlist length is excluded by this replay.

#### Two-T4 root 518 closed

The [first-bridge ledger](weight-eight-six-joins-u54-518-two-t4-first-coverage.tsv) covers all 52 keys. The bounded first-bridge series completed every key under the seven-second per-key cap; the series auditor verified all bridge targets and terminal counts. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed their identities and the normalized root vector `1, 74828, 2390390, 5033643, 246125, 32, 0` with the common root counted once. This closes only the two-T4 case here; neither the one-T5 case nor any unrestricted playlist length is excluded by this replay.

Two-T4 root 519: the [first-bridge ledger](weight-eight-six-joins-u54-519-two-t4-first-coverage.tsv) records 34 of 52 audited exact exclusions. The 18 remaining keys reached the seven-second cap: `3:2`, `3:3`, `3:4`, `3:6`, `4:2`, `4:3`, `4:6`, `4:12`, `4:13`, `4:14`, `4:16`, `4:19`, `4:26`, `4:27`, `4:32`, `4:33`, `4:38`, `4:39`. Timeouts do not count as exclusions. The global frontier and length range are unchanged.

Two-T4 root 519: the 18-second restricted first series added 10 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-519-two-t4-first-coverage.tsv) now covers 44 of 52 keys. The remaining eight timed out: `3:2`, `3:3`, `4:12`, `4:13`, `4:26`, `4:27`, `4:32`, `4:33`. The root, global frontier, and overall length range remain open or unchanged as before.

Two-T4 root 519: the 39-second restricted first series closed all six remaining weight-four keys. The [first-bridge ledger](weight-eight-six-joins-u54-519-two-t4-first-coverage.tsv) is now 50 of 52 exact. Weight-three keys `3:2` and `3:3` timed out and still need exact partitions. The global frontier and length range are unchanged.

Two-T4 root 519: audited weight-3 keys [2](weight-eight-six-joins-u54-519-two-t4-3-2-second.tsv) (207 exact slices, full coverage) and [3](weight-eight-six-joins-u54-519-two-t4-3-3-second.tsv) (207 exact slices, full coverage). Completed partitions add 2 first-join exclusions. The first-bridge ledger is now 52 of 52 exact. The global U54 frontier and overall length range are unchanged.

#### Two-T4 root 519 closed

The [first-bridge ledger](weight-eight-six-joins-u54-519-two-t4-first-coverage.tsv) covers all 52 keys. The final two weight-three keys each have complete exact second-index partitions. The [direct checker](audit-u54-direct-root-coverage.py) verified their sums against the first-bridge ledger and reconstructed the normalized root vector `1, 683731, 31553532, 96942647, 7080513, 1976, 0`, counting the common root once. This excludes 519 only in the two-T4 pattern; the one-T5 case and unrestricted length range remain open.

#### Two-T4 root 649 closed

The [first-bridge ledger](weight-eight-six-joins-u54-649-two-t4-first-coverage.tsv) covers all 52 keys. The first series completed 51 keys under a seven-second per-key cap. A targeted 55-second replay completed the remaining weight-three key (3:0), and the series auditor verified all bridge targets and terminal counts. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed their identities and the normalized root vector `1, 161774, 6028407, 15229978, 856897, 445, 0` with the common root counted once. This closes only the two-T4 case here; neither the one-T5 case nor any unrestricted playlist length is excluded by this replay.

#### Two-T4 root 204 closed

The [first-bridge ledger](weight-eight-six-joins-u54-204-two-t4-first-coverage.tsv) covers all 52 keys. The first series completed 51 keys under a seven-second per-key cap. A targeted 55-second replay completed the remaining weight-three key (3:2), and the series auditor verified all bridge targets and terminal counts. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed their identities and the normalized root vector `1, 120477, 4243203, 11745025, 608814, 136, 0` with the common root counted once. This closes only the two-T4 case here; neither the one-T5 case nor any unrestricted playlist length is excluded by this replay.

#### Two-T4 root 321 closed

The [first-bridge ledger](weight-eight-six-joins-u54-321-two-t4-first-coverage.tsv) covers all 52 keys. All 52 keys finished under the seven-second per-key cap. The series auditor verified every bridge target and terminal count. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed their identities and the normalized root vector `1, 128392, 4511192, 10646249, 500990, 55, 0` with the common root counted once. This closes only the two-T4 case here; neither the one-T5 case nor any unrestricted playlist length is excluded by this replay.

#### Two-T4 root 511 closed

The [first-bridge ledger](weight-eight-six-joins-u54-511-two-t4-first-coverage.tsv) covers all 52 keys. The first series completed 47 keys under a seven-second cap. Targeted passes completed four more at 28 seconds per key and the last key (3:2) under a 95-second cap. The series auditor verified all bridge targets and terminal counts. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed their identities and the normalized root vector `1, 284615, 11122118, 36999364, 2947172, 1217, 0` with the common root counted once. This closes only the two-T4 case here; neither the one-T5 case nor any unrestricted playlist length is excluded by this replay.

#### Two-T4 root 795 closed

The [first-bridge ledger](weight-eight-six-joins-u54-795-two-t4-first-coverage.tsv) covers all 52 keys. The first series completed 51 keys under a seven-second per-key cap. A targeted 70-second pass completed the remaining weight-three key (3:4). The series auditor verified all bridge targets and terminal counts. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed their identities and the normalized root vector `1, 168270, 6604914, 16147584, 925366, 545, 0` with the common root counted once. This closes only the two-T4 case here; neither the one-T5 case nor any unrestricted playlist length is excluded by this replay.

Two-T4 root 1037: the [first-bridge ledger](weight-eight-six-joins-u54-1037-two-t4-first-coverage.tsv) records 41 of 52 audited exact exclusions. The remaining keys reached the seven-second cap: `3:2`, `3:3`, `4:2`, `4:6`, `4:7`, `4:22`, `4:26`, `4:28`, `4:29`, `4:34`, `4:43`. Timeouts do not count as exclusions. The global frontier and length range are unchanged.

#### Two-T4 root 1037 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1037-two-t4-first-coverage.tsv) covers all 52 keys. The 24-second targeted series completed nine keys; a 90-second targeted series completed the two remaining weight-three keys. Both series passed the marker and terminal-count audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 466772, 20217726, 66198083, 5296261, 5605, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1200 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1200-two-t4-first-coverage.tsv) covers all 52 keys. All 52 keys finished under the seven-second per-key cap. The series auditor verified every bridge target and terminal count. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 77579, 2435069, 4944403, 189253, 14, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1210 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1210-two-t4-first-coverage.tsv) covers all 52 keys. The seven-second series finished 50 keys, and a targeted 75-second pass completed the remaining two. Both passed the bridge-target and terminal-count audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 181426, 6642561, 16538378, 922256, 348, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1143 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1143-two-t4-first-coverage.tsv) covers all 52 keys. The seven-second series finished 51 keys, and a targeted 75-second pass completed the remaining key (3:2). Both passed the bridge-target and terminal-count audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 133439, 4825758, 11782384, 492275, 57, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1140 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1140-two-t4-first-coverage.tsv) covers all 52 keys. All 52 keys finished under the seven-second per-key cap. The series auditor verified every bridge target and terminal count. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 96242, 2877427, 7940614, 649841, 277, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1244 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1244-two-t4-first-coverage.tsv) covers all 52 keys. All 52 keys finished under the seven-second per-key cap. The series auditor verified every bridge target and terminal count. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 140859, 4416033, 9996862, 645500, 448, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 792 closed

The [first-bridge ledger](weight-eight-six-joins-u54-792-two-t4-first-coverage.tsv) covers all 52 keys. All 52 keys finished under the seven-second per-key cap. The series auditor verified every bridge target and terminal count. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 94028, 2749943, 7859576, 626932, 710, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1033 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1033-two-t4-first-coverage.tsv) covers all 52 keys. The seven-second series completed 47 keys, and all five remaining keys completed in the targeted 37-second pass. Both passed the bridge-target and terminal-count audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 207726, 7822295, 25996503, 2792157, 5187, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1026 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1026-two-t4-first-coverage.tsv) covers all 52 keys. The seven-second series finished 51 keys, and a targeted 80-second pass completed the remaining key (3:2). Both passed the bridge-target and terminal-count audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 144026, 5258439, 20412972, 3559575, 9190, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 903 closed

The [first-bridge ledger](weight-eight-six-joins-u54-903-two-t4-first-coverage.tsv) covers all 52 keys. All 52 keys finished under the seven-second per-key cap. The series auditor verified every bridge target and terminal count. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 72316, 1804750, 5802006, 639082, 752, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 898 closed

The [first-bridge ledger](weight-eight-six-joins-u54-898-two-t4-first-coverage.tsv) covers all 52 keys. All 52 keys finished under the seven-second per-key cap. The series auditor verified every bridge target and terminal count. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 44586, 1126751, 3865902, 1050038, 3319, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 427 closed

The [first-bridge ledger](weight-eight-six-joins-u54-427-two-t4-first-coverage.tsv) covers all 52 keys. All 52 keys finished under the seven-second per-key cap. The series auditor verified every bridge target and terminal count. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 96685, 2576171, 5977103, 457775, 71, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 507 closed

The [first-bridge ledger](weight-eight-six-joins-u54-507-two-t4-first-coverage.tsv) covers all 52 keys. The seven-second series completed 48 keys; all four remaining keys finished in the targeted 44-second pass. Both passed the bridge-target and terminal-count audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 167867, 6597766, 24340926, 3213560, 2559, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 318 closed

The [first-bridge ledger](weight-eight-six-joins-u54-318-two-t4-first-coverage.tsv) covers all 52 keys. All 52 keys finished under the seven-second per-key cap. The series auditor verified every bridge target and terminal count. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 88541, 2631196, 8781793, 822486, 267, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 2856 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2856-two-t4-first-coverage.tsv) covers all 52 keys. The seven-second series completed 50 keys; both remaining weight-three keys finished in the targeted 70-second pass. Both series passed the bridge-target and terminal-count audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 215785, 8061977, 18948436, 1056429, 400, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 6354 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6354-two-t4-first-coverage.tsv) covers all 52 keys. The fixed-root replay finished every first bridge within the seven-second per-key cap, and the coverage auditor verified all 52 exact rows. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 128403, 4264457, 6861894, 213076, 40, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 6508 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6508-two-t4-first-coverage.tsv) covers all 52 keys. The replay completed all first bridges under a seven-second per-key cap; the coverage auditor accepted every row as exact. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 130412, 4434037, 10045936, 420120, 192, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 1477: The seven-second per-key replay and coverage auditor verified 44 first-bridge exclusions; capped keys were left open. The [first-bridge ledger](weight-eight-six-joins-u54-1477-two-t4-first-coverage.tsv) covers 44 of 52 keys. `3:2`, `3:3`, `4:4`, `4:12`, `4:14`, `4:20`, `4:24`, `4:38` remain open. The global frontier and length range are unchanged.

Two-T4 root 1477: A targeted 20-second-per-key replay verified six further exclusions; the two capped keys remain open. The [first-bridge ledger](weight-eight-six-joins-u54-1477-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 1477 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1477-two-t4-first-coverage.tsv) covers all 52 keys. The initial seven-second pass and targeted 20-second pass covered 50 keys. A targeted 70-second-per-key replay completed the last two, with both counted exactly by the coverage auditor. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 414519, 17560387, 48859894, 3118850, 2716, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 2891: The seven-second per-key replay verified 41 exclusions. Eleven keys reached the cap and remain open. The [first-bridge ledger](weight-eight-six-joins-u54-2891-two-t4-first-coverage.tsv) covers 41 of 52 keys. `3:0`, `3:1`, `3:2`, `3:3`, `4:2`, `4:8`, `4:12`, `4:14`, `4:20`, `4:24`, `4:38` remain open. The global frontier and length range are unchanged.

Two-T4 root 2891: In a targeted rerun at 22 seconds per key, the auditor verified all seven remaining weight-four exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-2891-two-t4-first-coverage.tsv) covers 48 of 52 keys. `3:0`, `3:1`, `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 2891 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2891-two-t4-first-coverage.tsv) covers all 52 keys. The seven- and 22-second passes covered 48 keys; the remaining four all completed exactly in a targeted 70-second-per-key pass. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 513388, 21561649, 68250416, 5510281, 6006, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 2280 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2280-two-t4-first-coverage.tsv) covers all 52 keys. All 52 first joins completed in the seven-second-per-key replay and passed the coverage audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 142838, 5250763, 12474530, 572457, 51, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 2281: The seven-second-per-key pass verified 37 first-join exclusions; the 15 capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2281-two-t4-first-coverage.tsv) covers 37 of 52 keys. `3:2`, `3:3`, `3:4`, `3:6`, `4:8`, `4:9`, `4:12`, `4:13`, `4:22`, `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 2281: The 20-second-per-key replay of the eleven pending weight-four joins verified five additional exclusions; six targeted keys reached the cap. The [first-bridge ledger](weight-eight-six-joins-u54-2281-two-t4-first-coverage.tsv) covers 42 of 52 keys. `3:2`, `3:3`, `3:4`, `3:6`, `4:8`, `4:12`, `4:26`, `4:32`, `4:33`, `4:34` remain open. The global frontier and length range are unchanged.

Two-T4 root 2281: The 40-second-per-key replay verified three additional weight-four exclusions. The three capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2281-two-t4-first-coverage.tsv) covers 45 of 52 keys. `3:2`, `3:3`, `3:4`, `3:6`, `4:12`, `4:32`, `4:34` remain open. The global frontier and length range are unchanged.

Two-T4 root 2281: The three remaining weight-four joins completed exactly within 80 seconds per key. Only the weight-three joins below remain. The [first-bridge ledger](weight-eight-six-joins-u54-2281-two-t4-first-coverage.tsv) covers 48 of 52 keys. `3:2`, `3:3`, `3:4`, `3:6` remain open. The global frontier and length range are unchanged.

Two-T4 root 2281: The 70-second-per-key pass verified two additional weight-three exclusions. The two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2281-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

Two-T4 root 2281, first join `3:2`: every second-bank interval in `[0, 13600000)` completed exactly with zero terminal survivors. The [audited ledger](weight-eight-six-joins-u54-2281-two-t4-3-2-second-coverage.tsv) covers 136 of 207 intervals; the remaining tail and first join `3:3` are open. No start is removed from the frontier by this partial result.

Two-T4 root 2281: The [second-index ledger](weight-eight-six-joins-u54-2281-two-t4-3-2-second-coverage.tsv) now covers all 207 contiguous intervals for `3:2`; summing the independently audited exact counters, with the common root counted once, excludes this key. The [first-bridge ledger](weight-eight-six-joins-u54-2281-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:3` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 2281 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2281-two-t4-first-coverage.tsv) covers all 52 keys. Both slow keys close by full contiguous second-index audits: [`3:2`](weight-eight-six-joins-u54-2281-two-t4-3-2-second-coverage.tsv) and [`3:3`](weight-eight-six-joins-u54-2281-two-t4-3-3-second-coverage.tsv), each with 207 exact intervals and zero terminal paths. The other 50 joins were audited directly. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 886435, 38282361, 151224292, 15764006, 32545, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 2515 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2515-two-t4-first-coverage.tsv) covers all 52 keys. All 52 first joins completed within the seven-second per-key limits and passed the exact coverage audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 140862, 4615950, 10079538, 396046, 81, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 3906: Fifty first joins completed within seven seconds per key and passed the coverage audit. The two capped joins were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-3906-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:0`, `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 3906 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3906-two-t4-first-coverage.tsv) covers all 52 keys. Fifty joins passed the seven-second audit; the two remaining joins completed exactly in the targeted 70-second-per-key replay. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 178989, 6001274, 15605310, 832189, 170, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1611 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1611-two-t4-first-coverage.tsv) covers all 52 keys. All 52 first joins completed within the seven-second per-key limits and passed the exact coverage audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 110401, 3404982, 8814222, 787500, 739, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 1881: Fifty of 52 joins completed within seven seconds per key and passed the exact coverage audit; the two capped joins remain open. The [first-bridge ledger](weight-eight-six-joins-u54-1881-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 1881 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1881-two-t4-first-coverage.tsv) covers all 52 keys. Fifty joins completed in the seven-second pass, and the last two in the targeted 70-second-per-key pass. All passed the coverage audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 259134, 9264283, 28162721, 2725157, 3698, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 2657: The seven-second pass verified 47 first joins; the five capped joins remain open. The [first-bridge ledger](weight-eight-six-joins-u54-2657-two-t4-first-coverage.tsv) covers 47 of 52 keys. `3:2`, `3:3`, `4:4`, `4:12`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 2657: The targeted 50-second-per-key pass verified four more exclusions. The remaining capped join was not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2657-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 2657 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2657-two-t4-first-coverage.tsv) covers all 52 keys. The seven-second and 50-second passes covered 51 joins. The last join completed exactly within the targeted 105-second pass; all 52 rows passed audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 361417, 13875055, 40462654, 2712315, 894, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 3018 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3018-two-t4-first-coverage.tsv) covers all 52 keys. All 52 first joins completed within the seven-second per-key limits and passed the exact coverage audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 192615, 5631074, 13812691, 1026790, 864, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 3050: The first pass verified 43 joins at seven seconds per key; nine capped joins remain open. The [first-bridge ledger](weight-eight-six-joins-u54-3050-two-t4-first-coverage.tsv) covers 43 of 52 keys. `3:2`, `3:3`, `4:2`, `4:3`, `4:10`, `4:11`, `4:20`, `4:28`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3050: The targeted 20-second-per-key pass verified all seven pending weight-four joins. Two weight-three joins remain. The [first-bridge ledger](weight-eight-six-joins-u54-3050-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 3050 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3050-two-t4-first-coverage.tsv) covers all 52 keys. The initial passes verified 50 joins. The last two completed exactly within 80 seconds per key, and the aggregate passed the root audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 420276, 17184402, 56357004, 5090103, 8012, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 1470: The seven-second pass audited 47 exact joins; five capped joins remain open. The [first-bridge ledger](weight-eight-six-joins-u54-1470-two-t4-first-coverage.tsv) covers 47 of 52 keys. `3:2`, `3:3`, `4:6`, `4:7`, `4:8` remain open. The global frontier and length range are unchanged.

Two-T4 root 1470: The targeted 48-second-per-key replay audited four further joins. One capped join remains open. The [first-bridge ledger](weight-eight-six-joins-u54-1470-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 1470 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1470-two-t4-first-coverage.tsv) covers all 52 keys. The initial passes verified 51 joins. The final join completed exactly in the targeted 110-second pass, and the combined rows passed the root audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 277533, 10687017, 42444828, 4352079, 7326, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 2260: The seven-second initial pass audited 42 joins; ten capped joins remain open. The [first-bridge ledger](weight-eight-six-joins-u54-2260-two-t4-first-coverage.tsv) records the exact rows. `3:0`, `3:2`, `3:3`, `4:2`, `4:6`, `4:8`, `4:14`, `4:26`, `4:27`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 2260: The targeted 23-second-per-key pass verified five more weight-four joins. The other two tested joins capped and were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2260-two-t4-first-coverage.tsv) covers 47 of 52 keys. `3:0`, `3:2`, `3:3`, `4:8`, `4:26` remain open. The global frontier and length range are unchanged.

Two-T4 root 2260: The targeted 58-second-per-key pass verified four more joins, leaving one capped join open. The [first-bridge ledger](weight-eight-six-joins-u54-2260-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

Two-T4 root 2260, first join `3:2`: every second-bank interval in `[0, 19600000)` completed exactly with zero terminal survivors. The [audited ledger](weight-eight-six-joins-u54-2260-two-t4-3-2-second-coverage.tsv) covers 196 of 207 intervals; the final eleven intervals remain open. The total frontier is unchanged.

#### Two-T4 root 2260 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2260-two-t4-first-coverage.tsv) covers all 52 keys. The remaining join `3:2` was excluded by a [complete second-index ledger](weight-eight-six-joins-u54-2260-two-t4-3-2-second-coverage.tsv) covering 207 contiguous exact intervals with no terminal paths. The other 51 joins were audited directly. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 434477, 18125126, 72688634, 10455221, 29471, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1541 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1541-two-t4-first-coverage.tsv) covers all 52 keys. All 52 joins completed at seven seconds per key and passed the exact coverage audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 135794, 3907756, 9869838, 685998, 95, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 2568 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2568-two-t4-first-coverage.tsv) covers all 52 keys. All 52 joins completed within seven seconds per key and passed the exact coverage audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 133460, 3833107, 9301548, 632213, 105, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 2648: The first pass audited 45 exact joins at seven seconds per key; seven capped joins remain open. The [first-bridge ledger](weight-eight-six-joins-u54-2648-two-t4-first-coverage.tsv) covers 45 of 52 keys. `3:2`, `3:3`, `4:6`, `4:7`, `4:8`, `4:12`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 2648: All five pending weight-four joins completed within 30 seconds per key and passed the exact audit. Two weight-three joins remain. The [first-bridge ledger](weight-eight-six-joins-u54-2648-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 2648 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2648-two-t4-first-coverage.tsv) covers all 52 keys. The initial passes verified 50 joins, and a targeted 85-second-per-key replay verified the last two. The full ledger passed root audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 268594, 10413142, 40745903, 4859229, 3645, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 2961 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2961-two-t4-first-coverage.tsv) covers all 52 keys. All 52 joins completed within seven seconds per key and passed the exact audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 108682, 3344816, 8319596, 589541, 112, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1466 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1466-two-t4-first-coverage.tsv) covers all 52 keys. All 52 joins completed within seven seconds per key and passed the exact audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 71242, 2395376, 6502265, 544943, 656, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 1874: The seven-second pass audited 50 exact joins. The two capped joins were left open. The [first-bridge ledger](weight-eight-six-joins-u54-1874-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 1874 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1874-two-t4-first-coverage.tsv) covers all 52 keys. The seven-second pass verified 50 joins. The remaining two passed the exact audit in the targeted 85-second-per-key pass. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 145672, 4497292, 18008566, 2278083, 4072, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 2216: The seven-second pass audited 51 exact joins. The one capped join was left open. The [first-bridge ledger](weight-eight-six-joins-u54-2216-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 2216 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2216-two-t4-first-coverage.tsv) covers all 52 keys. The seven-second pass audited 51 exact joins; the final join `3:2` passed the audit in the targeted 90-second pass. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 212554, 6749808, 22321836, 3332049, 7427, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 2233: The first pass audited 44 exact joins in the seven-second-per-key replay; eight capped joins remain open. The [first-bridge ledger](weight-eight-six-joins-u54-2233-two-t4-first-coverage.tsv) covers 44 of 52 keys. `3:2`, `3:4`, `3:5`, `4:10`, `4:14`, `4:20`, `4:32`, `4:34` remain open. The global frontier and length range are unchanged.

Two-T4 root 2233: The targeted 30-second-per-key replay verified all five outstanding weight-four joins. Three weight-three joins remain. The [first-bridge ledger](weight-eight-six-joins-u54-2233-two-t4-first-coverage.tsv) covers 49 of 52 keys. `3:2`, `3:4`, `3:5` remain open. The global frontier and length range are unchanged.

Two-T4 root 2233: The 85-second-per-key pass verified two further joins. One capped join remains open. The [first-bridge ledger](weight-eight-six-joins-u54-2233-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:4` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 2233 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2233-two-t4-first-coverage.tsv) covers all 52 keys. The final first join `3:4` passed a [complete second-index audit](weight-eight-six-joins-u54-2233-two-t4-3-4-second-coverage.tsv) with 207 contiguous intervals and zero terminal paths. The other 51 joins were audited directly. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 350614, 13346681, 59100847, 13793210, 58372, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 3391: The seven-second pass audited 51 exact joins. The capped join remains open. The [first-bridge ledger](weight-eight-six-joins-u54-3391-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 3391 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3391-two-t4-first-coverage.tsv) covers all 52 keys. The first pass verified 51 joins; the final join `3:2` completed exactly in the targeted 90-second pass. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 206991, 6809546, 23310216, 2822725, 4855, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 1454: The seven-second pass audited 51 exact joins. The capped join remains open. The [first-bridge ledger](weight-eight-six-joins-u54-1454-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 1454 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1454-two-t4-first-coverage.tsv) covers all 52 keys. The first pass verified 51 joins; the final join `3:2` completed exactly in the targeted 90-second pass. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 125440, 3876220, 15184715, 3352182, 11567, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 1862 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1862-two-t4-first-coverage.tsv) covers all 52 keys. All 52 first joins completed within seven seconds per key and passed the exact coverage audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 83817, 2287732, 6516402, 1313776, 3459, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 2201: The seven-second pass audited 51 exact joins; the capped join remains open. The [first-bridge ledger](weight-eight-six-joins-u54-2201-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 2201 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2201-two-t4-first-coverage.tsv) covers all 52 keys. The initial seven-second pass verified 51 joins. The final join `3:2` passed audit in the targeted 100-second pass. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 90750, 2809475, 12293065, 2182883, 4189, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 3374: The seven-second pass audited 50 exact joins; two capped joins remain open. The [first-bridge ledger](weight-eight-six-joins-u54-3374-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 3374 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3374-two-t4-first-coverage.tsv) covers all 52 keys. A targeted 80-second-per-key replay audited the newly completed joins. Only exact rows count. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 147180, 4436499, 19753570, 3893578, 10956, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 3496 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3496-two-t4-first-coverage.tsv) covers all 52 keys. All 52 first joins completed in the seven-second-per-key replay and passed the coverage audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 121630, 3217668, 9723630, 1507152, 830, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 2188 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2188-two-t4-first-coverage.tsv) covers all 52 keys. All 52 first joins completed in the seven-second-per-key replay and passed the exact coverage audit. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 74766, 2029014, 5882675, 1473178, 5215, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 3907: bounded first-bridge audit (7 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 31 of 52 keys. `3:2`, `3:3`, `3:4`, `3:6`, `4:2`, `4:3`, `4:8`, `4:9`, `4:12`, `4:13`, `4:20`, `4:21`, `4:22`, `4:24`, `4:26`, `4:27`, `4:28`, `4:30`, `4:32`, `4:34`, `4:38` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: bounded rerun of missing first bridges (14 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 38 of 52 keys. `3:2`, `3:3`, `3:4`, `4:2`, `4:3`, `4:8`, `4:12`, `4:13`, `4:20`, `4:22`, `4:26`, `4:28`, `4:32`, `4:34` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: bounded rerun of missing first bridges (20 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 42 of 52 keys. `3:2`, `3:3`, `3:4`, `4:2`, `4:8`, `4:12`, `4:20`, `4:26`, `4:28`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: bounded rerun of missing first bridges (28 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 43 of 52 keys. `3:2`, `3:3`, `3:4`, `4:2`, `4:12`, `4:20`, `4:26`, `4:28`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: independently audited all 207 second-index slices for first bridge 3:2 The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 44 of 52 keys. `3:3`, `3:4`, `4:2`, `4:12`, `4:20`, `4:26`, `4:28`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: independently audited all 207 second-index slices for first bridge 3:3 The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 45 of 52 keys. `3:4`, `4:2`, `4:12`, `4:20`, `4:26`, `4:28`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: independently audited all 207 second-index slices for first bridge 3:4 The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 46 of 52 keys. `4:2`, `4:12`, `4:20`, `4:26`, `4:28`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: independently audited all 207 second-index slices for first bridge 4:2 The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 47 of 52 keys. `4:12`, `4:20`, `4:26`, `4:28`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: independently audited all 207 second-index slices for first bridge 4:12 The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 48 of 52 keys. `4:20`, `4:26`, `4:28`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: independently audited all 207 second-index slices for first bridge 4:20 The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 49 of 52 keys. `4:26`, `4:28`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: independently audited all 207 second-index slices for first bridge 4:26 The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 50 of 52 keys. `4:28`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3907: independently audited all 207 second-index slices for first bridge 4:28 The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers 51 of 52 keys. `4:32` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 3907 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3907-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 4:32 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1067118, 46186493, 153622008, 14284423, 26163, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 3866 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3866-two-t4-first-coverage.tsv) covers all 52 keys. bounded first-bridge audit (7 seconds per key) The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 150533, 4936438, 12829172, 1040333, 236, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 3867: bounded first-bridge audit (7 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers 42 of 52 keys. `3:2`, `3:3`, `3:4`, `3:6`, `4:6`, `4:7`, `4:32`, `4:33`, `4:38`, `4:39` remain open. The global frontier and length range are unchanged.

Two-T4 root 3867: independently audited all 207 second-index slices for first bridge 3:2 The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers 43 of 52 keys. `3:3`, `3:4`, `3:6`, `4:6`, `4:7`, `4:32`, `4:33`, `4:38`, `4:39` remain open. The global frontier and length range are unchanged.

Two-T4 root 3867: independently audited all 207 second-index slices for first bridge 3:3 The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers 44 of 52 keys. `3:4`, `3:6`, `4:6`, `4:7`, `4:32`, `4:33`, `4:38`, `4:39` remain open. The global frontier and length range are unchanged.

Two-T4 root 3867: independently audited all 207 second-index slices for first bridge 3:4 The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers 45 of 52 keys. `3:6`, `4:6`, `4:7`, `4:32`, `4:33`, `4:38`, `4:39` remain open. The global frontier and length range are unchanged.

Two-T4 root 3867: independently audited all 207 second-index slices for first bridge 3:6 The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers 46 of 52 keys. `4:6`, `4:7`, `4:32`, `4:33`, `4:38`, `4:39` remain open. The global frontier and length range are unchanged.

Two-T4 root 3867: independently audited all 207 second-index slices for first bridge 4:6 The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers 47 of 52 keys. `4:7`, `4:32`, `4:33`, `4:38`, `4:39` remain open. The global frontier and length range are unchanged.

Two-T4 root 3867: independently audited all 207 second-index slices for first bridge 4:7 The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers 48 of 52 keys. `4:32`, `4:33`, `4:38`, `4:39` remain open. The global frontier and length range are unchanged.

Two-T4 root 3867: independently audited all 207 second-index slices for first bridge 4:32 The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers 49 of 52 keys. `4:33`, `4:38`, `4:39` remain open. The global frontier and length range are unchanged.

Two-T4 root 3867: independently audited all 207 second-index slices for first bridge 4:33 The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers 50 of 52 keys. `4:38`, `4:39` remain open. The global frontier and length range are unchanged.

Two-T4 root 3867: independently audited all 207 second-index slices for first bridge 4:38 The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers 51 of 52 keys. `4:39` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 3867 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3867-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 4:39 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 707189, 29265369, 149754379, 23847752, 60075, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 4126 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4126-two-t4-first-coverage.tsv) covers all 52 keys. bounded first-bridge audit (7 seconds per key) The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 168023, 4756735, 11177227, 772635, 252, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 4442: bounded first-bridge audit (7 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-4442-two-t4-first-coverage.tsv) covers 47 of 52 keys. `3:2`, `3:3`, `4:2`, `4:8`, `4:20` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 4442 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4442-two-t4-first-coverage.tsv) covers all 52 keys. bounded rerun of remaining first bridges (35 seconds per key) The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 264280, 10301239, 31864463, 3176864, 4764, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 3771 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3771-two-t4-first-coverage.tsv) covers all 52 keys. bounded first-bridge audit (7 seconds per key) The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 62377, 1549852, 4244165, 1079370, 2676, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 3790: bounded first-bridge audit (7 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-3790-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 3790 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3790-two-t4-first-coverage.tsv) covers all 52 keys. bounded rerun of final first bridge 3:2 (45 seconds) The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 68053, 1862869, 8900659, 2030183, 4308, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 3793: bounded first-bridge audit (7 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-3793-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 3793 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3793-two-t4-first-coverage.tsv) covers all 52 keys. bounded rerun of final first bridge 3:2 (45 seconds) The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 174325, 5324094, 18272140, 3079868, 7897, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 3808: bounded first-bridge audit (7 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-3808-two-t4-first-coverage.tsv) covers 44 of 52 keys. `3:0`, `3:2`, `3:3`, `4:2`, `4:6`, `4:8`, `4:26`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 3808: bounded rerun of missing first bridges (27 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-3808-two-t4-first-coverage.tsv) covers 49 of 52 keys. `3:2`, `3:3`, `4:26` remain open. The global frontier and length range are unchanged.

Two-T4 root 3808: bounded rerun of missing first bridges (65 seconds per key) The [first-bridge ledger](weight-eight-six-joins-u54-3808-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 3808 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3808-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 293336, 10227570, 48143714, 14672459, 79950, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 3851: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-3851-two-t4-first-coverage.tsv) covers 46 of 52 keys. `3:0`, `3:2`, `4:22`, `4:26`, `4:27`, `4:34` remain open. The global frontier and length range are unchanged.

Two-T4 root 3851: bounded 27-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-3851-two-t4-first-coverage.tsv) covers 51 of 52 keys. `4:26` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 3851 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3851-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 4:26 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 172823, 6331087, 21368310, 2654067, 5576, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 4176: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-4176-two-t4-first-coverage.tsv) covers 41 of 52 keys. `3:2`, `3:3`, `3:4`, `4:0`, `4:6`, `4:8`, `4:24`, `4:25`, `4:32`, `4:33`, `4:38` remain open. The global frontier and length range are unchanged.

Two-T4 root 4176: bounded 16-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-4176-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 4176 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4176-two-t4-first-coverage.tsv) covers all 52 keys. bounded 60-second per-key follow-up The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 408988, 15273990, 53036698, 5699382, 3022, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 4593 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4593-two-t4-first-coverage.tsv) covers all 52 keys. bounded seven-second per-key pass The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 130340, 3541009, 9222894, 851803, 1339, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 4642: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-4642-two-t4-first-coverage.tsv) covers 48 of 52 keys. `3:2`, `3:3`, `4:2`, `4:20` remain open. The global frontier and length range are unchanged.

Two-T4 root 4642: bounded 24-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-4642-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 4642 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4642-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 256008, 8707670, 30331318, 3804966, 9315, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 4942: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-4942-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 4942 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4942-two-t4-first-coverage.tsv) covers all 52 keys. bounded 60-second per-key follow-up The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 92770, 2756719, 12461437, 3132516, 8808, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 4962: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-4962-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 4962 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4962-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 147971, 4646135, 17581121, 2983502, 6811, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 5221: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-5221-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 5221 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5221-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 57220, 1518169, 7610094, 2407492, 6617, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 5224: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-5224-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 5224 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5224-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 101073, 3028497, 12380490, 2951094, 9308, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 5229: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-5229-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:4` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 5229 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5229-two-t4-first-coverage.tsv) covers all 52 keys. bounded 60-second per-key follow-up The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 45267, 1219871, 4616700, 1016621, 1002, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 5230: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-5230-two-t4-first-coverage.tsv) covers 47 of 52 keys. `3:0`, `4:6`, `4:22`, `4:26`, `4:28` remain open. The global frontier and length range are unchanged.

Two-T4 root 5230: bounded 30-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-5230-two-t4-first-coverage.tsv) covers 51 of 52 keys. `4:6` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 5230 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5230-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 4:6 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 206069, 6414427, 22066680, 5924896, 26104, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 5274: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-5274-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:4` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 5274 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5274-two-t4-first-coverage.tsv) covers all 52 keys. bounded 60-second per-key follow-up The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 33949, 1258688, 6464512, 1134375, 1835, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 5283 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5283-two-t4-first-coverage.tsv) covers all 52 keys. bounded seven-second per-key pass The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 104860, 2827097, 7676581, 827367, 469, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 5284: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-5284-two-t4-first-coverage.tsv) covers 43 of 52 keys. `3:2`, `3:3`, `3:4`, `4:8`, `4:9`, `4:12`, `4:13`, `4:26`, `4:27` remain open. The global frontier and length range are unchanged.

Two-T4 root 5284: bounded 20-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-5284-two-t4-first-coverage.tsv) covers 49 of 52 keys. `3:2`, `3:3`, `4:26` remain open. The global frontier and length range are unchanged.

Two-T4 root 5284: bounded 60-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-5284-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 5284 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5284-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 347876, 12350362, 57153640, 9860317, 27730, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 5319: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-5319-two-t4-first-coverage.tsv) covers 39 of 52 keys. `3:2`, `3:3`, `3:4`, `4:0`, `4:2`, `4:6`, `4:8`, `4:12`, `4:14`, `4:26`, `4:27`, `4:32`, `4:38` remain open. The global frontier and length range are unchanged.

Two-T4 root 5319: bounded 14-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-5319-two-t4-first-coverage.tsv) covers 44 of 52 keys. `3:2`, `3:3`, `3:4`, `4:2`, `4:6`, `4:14`, `4:26`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 5319: bounded 30-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-5319-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:3` remain open. The global frontier and length range are unchanged.

Two-T4 root 5319: bounded 60-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-5319-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 5319 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5319-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 696327, 26727688, 96985517, 12660875, 31814, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 5535 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5535-two-t4-first-coverage.tsv) covers all 52 keys. bounded seven-second per-key pass The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 136263, 4761770, 12401452, 1511395, 3106, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 5813: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-5813-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 5813 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5813-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 187164, 5871093, 21247888, 3717691, 10653, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 5941: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-5941-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 5941 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5941-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 121311, 3529266, 13445255, 3075558, 12317, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 6129 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6129-two-t4-first-coverage.tsv) covers all 52 keys. bounded seven-second per-key pass The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 35956, 883040, 3337498, 1062832, 2757, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 6132: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-6132-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 6132 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6132-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 36561, 1014602, 5201333, 1974519, 6562, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 6136: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-6136-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 6136 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6136-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 75580, 2167933, 10246623, 3500558, 12033, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 6137 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6137-two-t4-first-coverage.tsv) covers all 52 keys. bounded seven-second per-key pass The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 61135, 1640313, 5718198, 1244478, 1805, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 6138: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-6138-two-t4-first-coverage.tsv) covers 50 of 52 keys. `3:2`, `3:4` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 6138 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6138-two-t4-first-coverage.tsv) covers all 52 keys. bounded 60-second per-key follow-up The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 33661, 1144723, 5959233, 1433877, 2124, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 6155 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6155-two-t4-first-coverage.tsv) covers all 52 keys. bounded seven-second per-key pass The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 80339, 2013931, 5663680, 887745, 554, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 6156: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-6156-two-t4-first-coverage.tsv) covers 46 of 52 keys. `3:2`, `3:3`, `3:4`, `4:12`, `4:32`, `4:38` remain open. The global frontier and length range are unchanged.

Two-T4 root 6156: bounded 30-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-6156-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 6156 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6156-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 236782, 8307948, 43675146, 11205291, 37712, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 6198: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-6198-two-t4-first-coverage.tsv) covers 40 of 52 keys. `3:2`, `3:3`, `3:4`, `4:4`, `4:8`, `4:12`, `4:20`, `4:22`, `4:26`, `4:28`, `4:32`, `4:34` remain open. The global frontier and length range are unchanged.

Two-T4 root 6198: bounded 15-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-6198-two-t4-first-coverage.tsv) covers 49 of 52 keys. `3:2`, `3:3`, `4:4` remain open. The global frontier and length range are unchanged.

Two-T4 root 6198: bounded 60-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-6198-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:2` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 6198 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6198-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 562155, 20117606, 80466978, 16926257, 63152, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 6201: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-6201-two-t4-first-coverage.tsv) covers 49 of 52 keys. `3:2`, `3:3`, `4:26` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 6201 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6201-two-t4-first-coverage.tsv) covers all 52 keys. bounded 53-second per-key follow-up The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 321905, 11031128, 35302110, 4198434, 2535, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 6202: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers 33 of 52 keys. `3:0`, `3:2`, `3:3`, `3:5`, `4:0`, `4:2`, `4:3`, `4:6`, `4:8`, `4:9`, `4:12`, `4:13`, `4:14`, `4:15`, `4:18`, `4:20`, `4:21`, `4:24`, `4:38` remain open. The global frontier and length range are unchanged.

Two-T4 root 6202: bounded 13-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers 39 of 52 keys. `3:0`, `3:2`, `3:3`, `4:2`, `4:3`, `4:8`, `4:9`, `4:12`, `4:13`, `4:14`, `4:15`, `4:20`, `4:24` remain open. The global frontier and length range are unchanged.

Two-T4 root 6202: bounded 23-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers 44 of 52 keys. `3:0`, `3:2`, `3:3`, `4:2`, `4:8`, `4:12`, `4:14`, `4:20` remain open. The global frontier and length range are unchanged.

Two-T4 root 6202: independently audited all 207 second-index slices for first bridge 3:0 The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers 45 of 52 keys. `3:2`, `3:3`, `4:2`, `4:8`, `4:12`, `4:14`, `4:20` remain open. The global frontier and length range are unchanged.

Two-T4 root 6202: independently audited all 207 second-index slices for first bridge 3:2 The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers 46 of 52 keys. `3:3`, `4:2`, `4:8`, `4:12`, `4:14`, `4:20` remain open. The global frontier and length range are unchanged.

Two-T4 root 6202: independently audited all 207 second-index slices for first bridge 3:3 The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers 47 of 52 keys. `4:2`, `4:8`, `4:12`, `4:14`, `4:20` remain open. The global frontier and length range are unchanged.

Two-T4 root 6202: independently audited all 207 second-index slices for first bridge 4:2 The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers 48 of 52 keys. `4:8`, `4:12`, `4:14`, `4:20` remain open. The global frontier and length range are unchanged.

Two-T4 root 6202: independently audited all 207 second-index slices for first bridge 4:8 The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers 49 of 52 keys. `4:12`, `4:14`, `4:20` remain open. The global frontier and length range are unchanged.

Two-T4 root 6202: independently audited all 207 second-index slices for first bridge 4:12 The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers 50 of 52 keys. `4:14`, `4:20` remain open. The global frontier and length range are unchanged.

Two-T4 root 6202: independently audited all 207 second-index slices for first bridge 4:14 The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers 51 of 52 keys. `4:20` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 6202 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6202-two-t4-first-coverage.tsv) covers all 52 keys. independently audited all 207 second-index slices for first bridge 4:20 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1185030, 52497196, 251017252, 51993974, 224195, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 6278: bounded seven-second per-key pass The [first-bridge ledger](weight-eight-six-joins-u54-6278-two-t4-first-coverage.tsv) covers 46 of 52 keys. `3:0`, `3:1`, `4:4`, `4:14`, `4:16`, `4:32` remain open. The global frontier and length range are unchanged.

Two-T4 root 6278: bounded 32-second per-key follow-up The [first-bridge ledger](weight-eight-six-joins-u54-6278-two-t4-first-coverage.tsv) covers 51 of 52 keys. `3:0` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 6278 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6278-two-t4-first-coverage.tsv) covers all 52 keys. The final key 3:0 had all 207 [second-offset slices](weight-eight-six-joins-u54-6278-two-t4-3-0-second-coverage.tsv) audited. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 400364, 15456220, 44142054, 3233104, 1146, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

Two-T4 root 6279: A bounded seven-second pass per key gave 33 exact exclusions with no terminal path. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 33 of 52 keys. `3:2`, `3:3`, `3:4`, `3:6`, `4:4`, `4:8`, `4:9`, `4:10`, `4:12`, `4:13`, `4:14`, `4:22`, `4:26`, `4:27`, `4:28`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: A bounded 14-second follow-up per key verified four more exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 37 of 52 keys. `3:2`, `3:3`, `3:4`, `3:6`, `4:8`, `4:9`, `4:12`, `4:13`, `4:22`, `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 38 of 52 keys. `3:3`, `3:4`, `3:6`, `4:8`, `4:9`, `4:12`, `4:13`, `4:22`, `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-3-3-second-coverage.tsv) passed audit for key 3:3. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 39 of 52 keys. `3:4`, `3:6`, `4:8`, `4:9`, `4:12`, `4:13`, `4:22`, `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-3-4-second-coverage.tsv) passed audit for key 3:4. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 40 of 52 keys. `3:6`, `4:8`, `4:9`, `4:12`, `4:13`, `4:22`, `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-3-6-second-coverage.tsv) passed audit for key 3:6. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 41 of 52 keys. `4:8`, `4:9`, `4:12`, `4:13`, `4:22`, `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-8-second-coverage.tsv) passed audit for key 4:8. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 42 of 52 keys. `4:9`, `4:12`, `4:13`, `4:22`, `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-9-second-coverage.tsv) passed audit for key 4:9. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 43 of 52 keys. `4:12`, `4:13`, `4:22`, `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-12-second-coverage.tsv) passed audit for key 4:12. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 44 of 52 keys. `4:13`, `4:22`, `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-13-second-coverage.tsv) passed audit for key 4:13. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 45 of 52 keys. `4:22`, `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-22-second-coverage.tsv) passed audit for key 4:22. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 46 of 52 keys. `4:26`, `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-26-second-coverage.tsv) passed audit for key 4:26. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 47 of 52 keys. `4:27`, `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-27-second-coverage.tsv) passed audit for key 4:27. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 48 of 52 keys. `4:32`, `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-32-second-coverage.tsv) passed audit for key 4:32. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 49 of 52 keys. `4:33`, `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-33-second-coverage.tsv) passed audit for key 4:33. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 50 of 52 keys. `4:34`, `4:35` remain open. The global frontier and length range are unchanged.

Two-T4 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-34-second-coverage.tsv) passed audit for key 4:34. The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers 51 of 52 keys. `4:35` remain open. The global frontier and length range are unchanged.

#### Two-T4 root 6279 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6279-two-t4-first-coverage.tsv) covers all 52 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-6279-two-t4-4-35-second-coverage.tsv) passed audit for key 4:35. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2134039, 95446204, 422863972, 58238363, 171234, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

#### Two-T4 root 6505 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6505-two-t4-first-coverage.tsv) covers all 52 keys. All 52 first-join keys completed under the seven-second per-key cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 61356, 1721075, 3795207, 234263, 216, 0`, counting the common root once. This excludes only the two-T4 case at this root, not its one-T5 case or any unrestricted length.

One-T5 root 48: A bounded two-second pass per key verified 302 exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-48-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 48 closed

The [first-bridge ledger](weight-eight-six-joins-u54-48-one-t5-first-coverage.tsv) covers all 304 keys. The last two keys completed under a 95-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 567898, 5710601, 8642850, 351867, 16, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 112: A two-second cap per key yielded 300 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-112-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

#### One-T5 root 112 closed

The [first-bridge ledger](weight-eight-six-joins-u54-112-one-t5-first-coverage.tsv) covers all 304 keys. The four remaining keys completed under a 45-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 547267, 8650770, 10186091, 164835, 0, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 201: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-201-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 201 closed

The [first-bridge ledger](weight-eight-six-joins-u54-201-one-t5-first-coverage.tsv) covers all 304 keys. The final two keys completed under a 55-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 643171, 5334794, 8080785, 538540, 138, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 204: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-204-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 204 closed

The [first-bridge ledger](weight-eight-six-joins-u54-204-one-t5-first-coverage.tsv) covers all 304 keys. The final two keys completed under a 55-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1217973, 13301444, 21860436, 857860, 63, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 208: A two-second cap per key yielded 300 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-208-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

#### One-T5 root 208 closed

The [first-bridge ledger](weight-eight-six-joins-u54-208-one-t5-first-coverage.tsv) covers all 304 keys. The four remaining keys completed under a 45-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1644440, 21925052, 35510019, 1208270, 54, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 313: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-313-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 313 closed

The [first-bridge ledger](weight-eight-six-joins-u54-313-one-t5-first-coverage.tsv) covers all 304 keys. The final two keys completed under a 55-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 324040, 2777310, 5740520, 1028945, 1328, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 318: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-318-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 318 closed

The [first-bridge ledger](weight-eight-six-joins-u54-318-one-t5-first-coverage.tsv) covers all 304 keys. The final two keys completed under a 65-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1303272, 12188518, 20059232, 1317771, 128, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 321: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-321-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 321 closed

The [first-bridge ledger](weight-eight-six-joins-u54-321-one-t5-first-coverage.tsv) covers all 304 keys. The remaining two keys completed under a 60-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 853428, 9727616, 15371117, 600249, 67, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 425: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-425-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 425 closed

The [first-bridge ledger](weight-eight-six-joins-u54-425-one-t5-first-coverage.tsv) covers all 304 keys. The final two keys completed under a 55-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 518200, 4809786, 7887020, 615307, 321, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 427: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-427-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 427 closed

The [first-bridge ledger](weight-eight-six-joins-u54-427-one-t5-first-coverage.tsv) covers all 304 keys. The remaining two keys completed under a 65-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 484340, 4978109, 7904992, 528319, 107, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 507: A two-second cap per key yielded 301 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-507-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

One-T5 root 507: The 50-second follow-up verified two more keys. The [first-bridge ledger](weight-eight-six-joins-u54-507-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 507 closed

The [first-bridge ledger](weight-eight-six-joins-u54-507-one-t5-first-coverage.tsv) covers all 304 keys. The remaining key 3:4 completed under a 130-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1810500, 19073506, 40697273, 4101096, 3068, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 511: A two-second per-key sweep verified 300 exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-511-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 511: A bounded 40-second follow-up verified two additional keys. The [first-bridge ledger](weight-eight-six-joins-u54-511-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 511 closed

The [first-bridge ledger](weight-eight-six-joins-u54-511-one-t5-first-coverage.tsv) covers all 304 keys. The remaining two keys completed under a 115-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2967381, 35441695, 68007732, 4077756, 1260, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 518: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-518-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 518 closed

The [first-bridge ledger](weight-eight-six-joins-u54-518-one-t5-first-coverage.tsv) covers all 304 keys. The last two keys completed under a 65-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 576067, 5832834, 8686303, 349828, 16, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 519: A two-second per-key sweep verified 300 exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-519-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 519: A bounded 41-second follow-up verified two more keys. The [first-bridge ledger](weight-eight-six-joins-u54-519-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 519: All 207 [second-offset slices](weight-eight-six-joins-u54-519-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-519-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 519 closed

The [first-bridge ledger](weight-eight-six-joins-u54-519-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-519-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 5120332, 72054458, 147988139, 8824486, 1842, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 529: A two-second per-key sweep verified 300 exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-529-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

#### One-T5 root 529 closed

The [first-bridge ledger](weight-eight-six-joins-u54-529-one-t5-first-coverage.tsv) covers all 304 keys. The four remaining keys completed under a 40-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 760963, 10803978, 13539830, 289783, 1, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 583: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-583-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 583 closed

The [first-bridge ledger](weight-eight-six-joins-u54-583-one-t5-first-coverage.tsv) covers all 304 keys. The last two keys completed under a 65-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 441450, 4079223, 5545475, 186325, 8, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 644: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-644-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 644 closed

The [first-bridge ledger](weight-eight-six-joins-u54-644-one-t5-first-coverage.tsv) covers all 304 keys. The last two keys completed under a 65-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 577008, 4590373, 7592395, 774660, 1095, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 646: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-646-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 646 closed

The [first-bridge ledger](weight-eight-six-joins-u54-646-one-t5-first-coverage.tsv) covers all 304 keys. The last two keys completed under a 65-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 824019, 7548029, 11075959, 727899, 466, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 649: A two-second per-key sweep verified 301 exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-649-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 649 closed

The [first-bridge ledger](weight-eight-six-joins-u54-649-one-t5-first-coverage.tsv) covers all 304 keys. The last three keys completed under a 47-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1455789, 16627448, 27494053, 1259165, 428, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 658: A two-second per-key sweep verified 299 exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-658-one-t5-first-coverage.tsv) covers 299 of 304 keys. 5 remain open. The global frontier and length range are unchanged.

#### One-T5 root 658 closed

The [first-bridge ledger](weight-eight-six-joins-u54-658-one-t5-first-coverage.tsv) covers all 304 keys. The remaining five keys completed under a 45-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1993346, 32681879, 49679302, 1615384, 222, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

#### One-T5 root 686 closed

The [first-bridge ledger](weight-eight-six-joins-u54-686-one-t5-first-coverage.tsv) covers all 304 keys. All keys completed under a two-second per-key cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 369169, 2233376, 2124172, 70424, 12, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

#### One-T5 root 688 closed

The [first-bridge ledger](weight-eight-six-joins-u54-688-one-t5-first-coverage.tsv) covers all 304 keys. All keys completed under a two-second per-key cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 359133, 2925143, 3096990, 61083, 1, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 706: A two-second per-key sweep verified 301 exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-706-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 706 closed

The [first-bridge ledger](weight-eight-six-joins-u54-706-one-t5-first-coverage.tsv) covers all 304 keys. The last three keys completed under a 55-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 380003, 5307486, 7715107, 243408, 3, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 792: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-792-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 792 closed

The [first-bridge ledger](weight-eight-six-joins-u54-792-one-t5-first-coverage.tsv) covers all 304 keys. The last two keys completed under a 65-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1264806, 11415970, 17082861, 989580, 496, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 795: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-795-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 795 closed

The [first-bridge ledger](weight-eight-six-joins-u54-795-one-t5-first-coverage.tsv) covers all 304 keys. The last two keys completed under a 70-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1333954, 14975723, 24801557, 1183367, 442, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 903: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-903-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 903 closed

The [first-bridge ledger](weight-eight-six-joins-u54-903-one-t5-first-coverage.tsv) covers all 304 keys. The last two keys completed under a 65-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 772831, 7223698, 12039436, 991569, 1362, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 905: A two-second cap per key yielded 302 audited exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-905-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 905 closed

The [first-bridge ledger](weight-eight-six-joins-u54-905-one-t5-first-coverage.tsv) covers all 304 keys. The last two keys completed under a 65-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 637728, 6256167, 9687956, 649706, 443, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1026: A two-second cap per key verified 301 exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-1026-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1026 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1026-one-t5-first-coverage.tsv) covers all 304 keys. The last three keys completed under a 52-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1392768, 13737718, 30344177, 4170534, 11450, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1033: A two-second cap per key verified 301 exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-1033-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

One-T5 root 1033: A bounded 42-second follow-up verified two additional keys. The [first-bridge ledger](weight-eight-six-joins-u54-1033-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1033 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1033-one-t5-first-coverage.tsv) covers all 304 keys. The final key 3:2 completed under a 125-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2007661, 21725124, 42017253, 3593197, 6918, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1037: A bounded two-second sweep verified 232 exclusions; aggregate timeout left a suffix untested. The [first-bridge ledger](weight-eight-six-joins-u54-1037-one-t5-first-coverage.tsv) covers 232 of 304 keys. 72 remain open. The global frontier and length range are unchanged.

One-T5 root 1037: The untested weight-five suffix completed under a three-second per-key cap. The [first-bridge ledger](weight-eight-six-joins-u54-1037-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 1037: A bounded 55-second follow-up verified two additional keys. The [first-bridge ledger](weight-eight-six-joins-u54-1037-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 1037: All 207 [second-offset slices](weight-eight-six-joins-u54-1037-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-1037-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1037 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1037-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-1037-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 4217551, 55996956, 114777991, 7537568, 8011, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1046: A two-second cap per key verified 300 exclusions. The [first-bridge ledger](weight-eight-six-joins-u54-1046-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1046 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1046-one-t5-first-coverage.tsv) covers all 304 keys. The remaining four keys completed under a 52-second cap. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 591584, 9078513, 10781365, 171958, 0, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1047: A two-second per-key pass verified 154 exclusions; seven capped and the aggregate limit left 143 incomplete. The [first-bridge ledger](weight-eight-six-joins-u54-1047-one-t5-first-coverage.tsv) covers 154 of 304 keys. 150 remain open. The global frontier and length range are unchanged.

One-T5 root 1047: A three-second cap per key verified the full weight-five suffix. The [first-bridge ledger](weight-eight-six-joins-u54-1047-one-t5-first-coverage.tsv) covers 297 of 304 keys. 7 remain open. The global frontier and length range are unchanged.

One-T5 root 1047: A bounded 35-second follow-up verified three additional weight-three keys. The [first-bridge ledger](weight-eight-six-joins-u54-1047-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 1047: A 75-second-per-key replay completed key 3:5; capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1047-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

One-T5 root 1047: All 207 [second-offset slices](weight-eight-six-joins-u54-1047-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-1047-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 1047: All 207 [second-offset slices](weight-eight-six-joins-u54-1047-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [first-bridge ledger](weight-eight-six-joins-u54-1047-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1047 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1047-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-1047-one-t5-3-4-second-coverage.tsv) passed audit for key 3:4. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 5384376, 94040270, 175572376, 8300306, 5074, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1140: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1140-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1140 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1140-one-t5-first-coverage.tsv) covers all 304 keys. The 55-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1047389, 9353773, 14971278, 893070, 223, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1143: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1143-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1143 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1143-one-t5-first-coverage.tsv) covers all 304 keys. The 55-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 964236, 10862940, 17896426, 663011, 52, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1200: The two-second-per-key first pass verified 300 keys; four capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1200-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1200 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1200-one-t5-first-coverage.tsv) covers all 304 keys. The 55-second-per-key replay verified the last four keys, 3:0 through 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 398076, 5814382, 8522722, 261883, 4, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1210: The two-second-per-key first pass verified 300 keys; four capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1210-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1210 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1210-one-t5-first-coverage.tsv) covers all 304 keys. The 53-second-per-key replay verified the last four keys, 3:2 through 3:5. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 938936, 15765707, 26800036, 1169346, 382, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1244: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1244-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1244 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1244-one-t5-first-coverage.tsv) covers all 304 keys. The 55-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1011978, 9083997, 13769611, 743180, 514, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1454: The two-second-per-key first pass verified 301 keys; three capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1454-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1454 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1454-one-t5-first-coverage.tsv) covers all 304 keys. The 60-second-per-key replay verified the last three keys, 3:0, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 842169, 8372713, 20229246, 3680825, 15236, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1466: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1466-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1466 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1466-one-t5-first-coverage.tsv) covers all 304 keys. The 55-second-per-key replay verified the last two keys, 3:0 and 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1607797, 10101651, 15220414, 1185011, 1842, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1470: The two-second-per-key first pass verified 300 keys; four capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1470-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 1470: A 35-second retry verified keys 3:4 and 3:6; 3:2 and 3:3 remained capped. The [first-bridge ledger](weight-eight-six-joins-u54-1470-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1470 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1470-one-t5-first-coverage.tsv) covers all 304 keys. The 90-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 3506300, 42000901, 87248966, 6634521, 9152, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1477: The two-second-per-key first pass verified 300 keys; four capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1477-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 1477: The 40-second retry verified keys 3:0 and 3:5. The [first-bridge ledger](weight-eight-six-joins-u54-1477-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 1477: The 90-second retry verified key 3:3. Key 3:2 was capped and was not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1477-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1477 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1477-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-1477-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2983640, 37579443, 68486547, 3656543, 3584, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1541: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1541-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1541 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1541-one-t5-first-coverage.tsv) covers all 304 keys. The 90-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 743997, 8248708, 14261967, 820602, 155, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1611: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1611-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1611 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1611-one-t5-first-coverage.tsv) covers all 304 keys. The 95-second-per-key replay verified the last two keys, 3:2 and 3:4. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 541810, 7921518, 13412253, 955229, 856, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1651: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1651-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1651 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1651-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 484899, 4923560, 8724698, 684867, 772, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1862: The two-second-per-key first pass verified 303 keys; one capped key was not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1862-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1862 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1862-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second replay verified the last key, 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 541820, 3031009, 4861946, 664507, 1500, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1871: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1871-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1871 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1871-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last two keys, 3:2 and 3:4. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1044853, 6092733, 9520352, 929555, 1724, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1874: The two-second-per-key first pass verified 300 keys; four capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1874-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1874 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1874-one-t5-first-coverage.tsv) covers all 304 keys. The 50-second-per-key replay verified the remaining keys 3:0, 3:2, 3:3 and 3:5. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1428992, 16725348, 35438006, 3530093, 6493, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1881: The two-second-per-key first pass verified 301 keys; three capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1881-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1881 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1881-one-t5-first-coverage.tsv) covers all 304 keys. The 60-second-per-key replay verified the remaining keys 3:2, 3:3 and 3:4. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1343798, 17706656, 36885239, 3100807, 5224, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 1967: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-1967-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 1967 closed

The [first-bridge ledger](weight-eight-six-joins-u54-1967-one-t5-first-coverage.tsv) covers all 304 keys. The 55-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 450830, 4834559, 8781701, 712741, 237, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2197: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2197-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2197 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2197-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last two keys, 3:2 and 3:4. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 646451, 3678476, 6200772, 820379, 1916, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2201: The two-second-per-key first pass verified 301 keys; three capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2201-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2201 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2201-one-t5-first-coverage.tsv) covers all 304 keys. The 60-second-per-key replay verified the remaining keys 3:2, 3:3 and 3:4. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 837783, 9319153, 21091449, 2964542, 6996, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2216: The two-second-per-key first pass verified 301 keys; three capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2216-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2216 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2216-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last three keys, 3:0, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 889747, 11362140, 26201010, 3497053, 9391, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2233: The two-second-per-key first pass verified 291 keys; thirteen capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2233-one-t5-first-coverage.tsv) covers 291 of 304 keys. 13 remain open. The global frontier and length range are unchanged.

One-T5 root 2233: The seven-second-per-key retry verified all nine remaining weight-five keys. The [first-bridge ledger](weight-eight-six-joins-u54-2233-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 2233: An 85-second-per-key replay verified 3:2, 3:5 and 3:7; key 3:4 remained capped. The [first-bridge ledger](weight-eight-six-joins-u54-2233-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2233 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2233-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-2233-one-t5-3-4-second-coverage.tsv) passed audit for key 3:4. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2818276, 31923032, 82817815, 14996585, 65174, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2259: The two-second-per-key first pass verified 303 keys; one capped key was not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2259-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2259 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2259-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second replay verified the last key, 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 548971, 5420397, 8313300, 548787, 128, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2260: The first pass verified 270 keys. Sixteen capped and eighteen incomplete keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2260-one-t5-first-coverage.tsv) covers 270 of 304 keys. 34 remain open. The global frontier and length range are unchanged.

One-T5 root 2260: The eight-second-per-key retry verified all 30 remaining weight-five keys. The [first-bridge ledger](weight-eight-six-joins-u54-2260-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 2260: The 40-second-per-key replay verified 3:0 and 3:5. Keys 3:2 and 3:3 remained capped. The [first-bridge ledger](weight-eight-six-joins-u54-2260-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 2260: The 90-second retry verified key 3:3. Key 3:2 was capped and was not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2260-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2260 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2260-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-2260-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 4388917, 50098834, 115390181, 12749087, 36213, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2280: The two-second-per-key first pass verified 301 keys; three capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2280-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2280 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2280-one-t5-first-coverage.tsv) covers all 304 keys. The 70-second-per-key replay verified the remaining keys 3:0, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1082039, 11723443, 18022649, 658378, 52, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2281: The first pass verified 101 keys. Thirty-five capped and 168 incomplete keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2281-one-t5-first-coverage.tsv) covers 101 of 304 keys. 203 remain open. The global frontier and length range are unchanged.

One-T5 root 2281: The three-second-per-key weight-five pass verified 136 more keys. Capped and incomplete keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2281-one-t5-first-coverage.tsv) covers 237 of 304 keys. 67 remain open. The global frontier and length range are unchanged.

One-T5 root 2281: The seven-second-per-key retry verified 58 more weight-five keys; five were incomplete and were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2281-one-t5-first-coverage.tsv) covers 295 of 304 keys. 9 remain open. The global frontier and length range are unchanged.

One-T5 root 2281: The eight-second retry verified all five remaining weight-five keys. The [first-bridge ledger](weight-eight-six-joins-u54-2281-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 2281: The 65-second-per-key replay verified 3:4 and 3:6. Keys 3:2 and 3:3 remained capped. The [first-bridge ledger](weight-eight-six-joins-u54-2281-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 2281: All 207 [second-offset slices](weight-eight-six-joins-u54-2281-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-2281-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2281 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2281-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-2281-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 9344625, 124324681, 273770840, 21623812, 41581, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2313: The two-second-per-key first pass verified 299 keys; five capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2313-one-t5-first-coverage.tsv) covers 299 of 304 keys. 5 remain open. The global frontier and length range are unchanged.

One-T5 root 2313: The 32-second-per-key retry verified 3:3 and 3:4. Capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2313-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2313 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2313-one-t5-first-coverage.tsv) covers all 304 keys. The 90-second-per-key replay verified the last three keys, 3:0 through 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1688235, 28594657, 47095759, 1474203, 46, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2314: The first pass verified 44 keys. Forty-nine capped and 211 incomplete keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2314-one-t5-first-coverage.tsv) covers 44 of 304 keys. 260 remain open. The global frontier and length range are unchanged.

One-T5 root 2314: The capped-duration weight-five pass verified 18 more keys. Incomplete keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2314-one-t5-first-coverage.tsv) covers 62 of 304 keys. 242 remain open. The global frontier and length range are unchanged.

One-T5 root 2314: The seven-second-per-key weight-five pass verified 134 more keys. Incomplete keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2314-one-t5-first-coverage.tsv) covers 196 of 304 keys. 108 remain open. The global frontier and length range are unchanged.

One-T5 root 2314: A second seven-second-per-key weight-five pass verified 74 more keys. Incomplete keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2314-one-t5-first-coverage.tsv) covers 270 of 304 keys. 34 remain open. The global frontier and length range are unchanged.

One-T5 root 2314: The seven-second-per-key retry verified all 30 remaining weight-five keys. The [first-bridge ledger](weight-eight-six-joins-u54-2314-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 2314: The 80-second-per-key retry verified 3:4 and 3:6. Keys 3:2 and 3:3 remained capped. The [first-bridge ledger](weight-eight-six-joins-u54-2314-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 2314: All 207 [second-offset slices](weight-eight-six-joins-u54-2314-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-2314-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2314 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2314-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-2314-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 14926917, 222291420, 496310756, 36201351, 55998, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2512: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2512-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2512 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2512-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 800592, 7533430, 11214773, 619014, 127, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2515: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2515-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2515 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2515-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 686940, 8514527, 13734159, 429582, 17, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2568: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2568-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2568 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2568-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 723679, 7714004, 12714639, 702425, 100, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2643: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2643-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2643 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2643-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 567123, 5188223, 10116708, 1302800, 769, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2646: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2646-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2646 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2646-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 524583, 5441847, 10106400, 981885, 294, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2648: The two-second-per-key first pass verified 300 keys; four capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2648-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 2648: The 55-second-per-key retry verified 3:4 and 3:6. Keys 3:2 and 3:3 remained capped. The [first-bridge ledger](weight-eight-six-joins-u54-2648-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2648 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2648-one-t5-first-coverage.tsv) covers all 304 keys. The 95-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2973329, 33710757, 75785800, 6672565, 3748, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2657: The two-second-per-key first pass verified 300 keys; four capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2657-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 2657: A 50-second-per-key replay verified 3:3, 3:4 and 3:6. Key 3:2 remained capped. The [first-bridge ledger](weight-eight-six-joins-u54-2657-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2657 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2657-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-2657-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2218740, 29259637, 58992754, 3462738, 883, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2846: The two-second-per-key first pass verified 302 keys; capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2846-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2846 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2846-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 574498, 5555755, 8985023, 614617, 613, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2848: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2848-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2848 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2848-one-t5-first-coverage.tsv) covers all 304 keys. The 80-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 701030, 6840573, 10693727, 713139, 600, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2856: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2856-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2856 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2856-one-t5-first-coverage.tsv) covers all 304 keys. The 65-second-per-key replay verified the last two keys, 3:0 and 3:1. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1206581, 15339546, 26693219, 1283623, 425, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2891: The two-second-per-key first pass verified 298 keys; capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2891-one-t5-first-coverage.tsv) covers 298 of 304 keys. 6 remain open. The global frontier and length range are unchanged.

One-T5 root 2891: A 60-second-per-key retry verified 3:1, 3:3, 3:5 and 3:6. Keys 3:0 and 3:2 remained capped. The [first-bridge ledger](weight-eight-six-joins-u54-2891-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 2891: All 207 [second-offset slices](weight-eight-six-joins-u54-2891-one-t5-3-0-second-coverage.tsv) passed audit for key 3:0. The [first-bridge ledger](weight-eight-six-joins-u54-2891-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2891 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2891-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-2891-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2378540, 49143114, 104521057, 6761023, 7451, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2959: The two-second-per-key first pass verified 302 keys; two capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2959-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2959 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2959-one-t5-first-coverage.tsv) covers all 304 keys. The 70-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 542170, 5148075, 8974293, 715273, 313, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 2961: The two-second-per-key first pass verified 302 keys; capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-2961-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 2961 closed

The [first-bridge ledger](weight-eight-six-joins-u54-2961-one-t5-first-coverage.tsv) covers all 304 keys. The 70-second-per-key replay verified the last two keys, 3:2 and 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 703859, 7050438, 11801398, 736987, 105, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3018: The two-second-per-key first pass verified 301 keys; capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-3018-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3018 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3018-one-t5-first-coverage.tsv) covers all 304 keys. The 50-second-per-key replay verified the last three keys, 3:2 through 3:4. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 836184, 11614553, 19691563, 1151978, 667, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3050: The two-second-per-key first pass verified 300 keys; capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-3050-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3050 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3050-one-t5-first-coverage.tsv) covers all 304 keys. The 80-second-per-key replay verified the last four keys, 3:2, 3:3, 3:4 and 3:6. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2739663, 33937259, 72761687, 5554929, 9200, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3117: The two-second-per-key first pass verified 302 keys; capped keys were not counted. The [first-bridge ledger](weight-eight-six-joins-u54-3117-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3117 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3117-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 446702, 6318888, 11720194, 1053466, 890, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3168: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3168-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3168 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3168-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 499117, 4589816, 9377659, 1248318, 2343, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3280: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3280-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3280 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3280-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 258267, 2462019, 5711299, 1127957, 3887, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3370: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3370-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3370 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3370-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 914200, 5253627, 8790193, 1209334, 2906, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3374: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3374-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3374 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3374-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1231032, 15063729, 36934537, 5654562, 15029, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3391: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3391-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3391 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3391-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1123095, 14285465, 32162617, 3422120, 7113, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3496: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3496-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3496 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3496-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 451784, 5296188, 11836083, 1639077, 897, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3678: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3678-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3678 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3678-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 209348, 1995410, 3745260, 573041, 1484, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3723: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3723-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3723 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3723-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 149937, 1336241, 2604711, 502403, 1405, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3768: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3768-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3768 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3768-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 160968, 1180399, 2555397, 580805, 1337, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3784: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3784-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3784 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3784-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 425682, 2262850, 3881377, 600225, 1565, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3790: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3790-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

One-T5 root 3790: 70-second/key retry, retaining only completed exact rows The [first-bridge ledger](weight-eight-six-joins-u54-3790-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3790 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3790-one-t5-first-coverage.tsv) covers all 304 keys. 95-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 605991, 6715245, 15439245, 2718020, 8405, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3793: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3793-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3793 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3793-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 679089, 7653088, 18198614, 2861674, 8603, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3808: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3808-one-t5-first-coverage.tsv) covers 270 of 304 keys. 34 remain open. The global frontier and length range are unchanged.

One-T5 root 3808: 7-second/key targeted weight-five exact replay The [first-bridge ledger](weight-eight-six-joins-u54-3808-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 3808: 65-second targeted weight-three replay, exact rows only The [first-bridge ledger](weight-eight-six-joins-u54-3808-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3808 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3808-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-3808-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1916918, 21633220, 62779422, 15664794, 95559, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3850: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3850-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3850 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3850-one-t5-first-coverage.tsv) covers all 304 keys. 70-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 493463, 4888412, 8213177, 714973, 223, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3851: 2-second/key first pass, exact rows only The [first-bridge ledger](weight-eight-six-joins-u54-3851-one-t5-first-coverage.tsv) covers 179 of 304 keys. 125 remain open. The global frontier and length range are unchanged.

One-T5 root 3851: 2-second/key continuation on unvisited weight-five keys The [first-bridge ledger](weight-eight-six-joins-u54-3851-one-t5-first-coverage.tsv) covers 264 of 304 keys. 40 remain open. The global frontier and length range are unchanged.

One-T5 root 3851: 7-second/key weight-five exact retry The [first-bridge ledger](weight-eight-six-joins-u54-3851-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3851 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3851-one-t5-first-coverage.tsv) covers all 304 keys. 95-second/key weight-three exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 3950407, 27754032, 50647157, 5396193, 13087, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3866: 2-second/key exact first pass The [first-bridge ledger](weight-eight-six-joins-u54-3866-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3866 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3866-one-t5-first-coverage.tsv) covers all 304 keys. 90-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1094462, 10504702, 17433355, 1128090, 191, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3867: 2-second/key bounded first pass, exact rows only The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers 49 of 304 keys. 255 remain open. The global frontier and length range are unchanged.

One-T5 root 3867: 2-second/key exact high-index continuation The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers 93 of 304 keys. 211 remain open. The global frontier and length range are unchanged.

One-T5 root 3867: 7-second/key targeted weight-five exact retry The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers 138 of 304 keys. 166 remain open. The global frontier and length range are unchanged.

One-T5 root 3867: 7-second/key second targeted weight-five exact retry The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers 181 of 304 keys. 123 remain open. The global frontier and length range are unchanged.

One-T5 root 3867: 7-second/key third targeted weight-five exact retry The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers 229 of 304 keys. 75 remain open. The global frontier and length range are unchanged.

One-T5 root 3867: 7-second/key fourth weight-five batch, exact rows only The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers 253 of 304 keys. 51 remain open. The global frontier and length range are unchanged.

One-T5 root 3867: 14-second/key final weight-five exact retry The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 3867: All 207 [second-offset slices](weight-eight-six-joins-u54-3867-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

One-T5 root 3867: All 207 [second-offset slices](weight-eight-six-joins-u54-3867-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 3867: All 207 [second-offset slices](weight-eight-six-joins-u54-3867-one-t5-3-4-second-coverage.tsv) passed audit for key 3:4. The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3867 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3867-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-3867-one-t5-3-6-second-coverage.tsv) passed audit for key 3:6. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 9683630, 126016391, 318461214, 36808625, 82108, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3906: 2-second/key bounded first pass, exact rows only The [first-bridge ledger](weight-eight-six-joins-u54-3906-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3906 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3906-one-t5-first-coverage.tsv) covers all 304 keys. 85-second/key exact retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 733985, 14014442, 25755346, 1101504, 133, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 3907: 2-second/key bounded first pass The [first-bridge ledger](weight-eight-six-joins-u54-3907-one-t5-first-coverage.tsv) covers 162 of 304 keys. 142 remain open. The global frontier and length range are unchanged.

One-T5 root 3907: 2-second/key high-index continuation The [first-bridge ledger](weight-eight-six-joins-u54-3907-one-t5-first-coverage.tsv) covers 224 of 304 keys. 80 remain open. The global frontier and length range are unchanged.

One-T5 root 3907: 7-second/key targeted weight-five exact replay The [first-bridge ledger](weight-eight-six-joins-u54-3907-one-t5-first-coverage.tsv) covers 272 of 304 keys. 32 remain open. The global frontier and length range are unchanged.

One-T5 root 3907: 10-second/key final weight-five replay The [first-bridge ledger](weight-eight-six-joins-u54-3907-one-t5-first-coverage.tsv) covers 299 of 304 keys. 5 remain open. The global frontier and length range are unchanged.

One-T5 root 3907: All 207 [second-offset slices](weight-eight-six-joins-u54-3907-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-3907-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 3907: All 207 [second-offset slices](weight-eight-six-joins-u54-3907-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [first-bridge ledger](weight-eight-six-joins-u54-3907-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

One-T5 root 3907: All 207 [second-offset slices](weight-eight-six-joins-u54-3907-one-t5-3-4-second-coverage.tsv) passed audit for key 3:4. The [first-bridge ledger](weight-eight-six-joins-u54-3907-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 3907: All 207 [second-offset slices](weight-eight-six-joins-u54-3907-one-t5-3-5-second-coverage.tsv) passed audit for key 3:5. The [first-bridge ledger](weight-eight-six-joins-u54-3907-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 3907 closed

The [first-bridge ledger](weight-eight-six-joins-u54-3907-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-3907-one-t5-3-6-second-coverage.tsv) passed audit for key 3:6. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 6585177, 92889429, 204488057, 16008197, 28632, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4124: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4124-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4124 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4124-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys, with targeted retry of 3:2 The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 721955, 6293492, 10556319, 1020826, 445, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4126: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4126-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4126 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4126-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 and 3:3 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 698253, 8245839, 14707991, 874425, 75, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4176: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4176-one-t5-first-coverage.tsv) covers 299 of 304 keys. 5 remain open. The global frontier and length range are unchanged.

One-T5 root 4176: bounded first-child coverage and targeted retries The [first-bridge ledger](weight-eight-six-joins-u54-4176-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 4176: All 207 [second-offset slices](weight-eight-six-joins-u54-4176-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-4176-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4176 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4176-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-4176-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2178456, 29498769, 71382762, 6438560, 2797, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4393: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4393-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4393 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4393-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 and 3:3 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 467477, 4378781, 8168457, 910576, 2223, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4395: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4395-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4395 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4395-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:0 and 3:1 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 568992, 5641771, 10084111, 928796, 1243, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4404: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4404-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4404 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4404-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 and 3:3 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 573111, 5699449, 7856470, 414097, 244, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4442: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4442-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 4442: bounded first-child coverage and targeted retries The [first-bridge ledger](weight-eight-six-joins-u54-4442-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4442 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4442-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-4442-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1411323, 18195825, 37423370, 3009665, 4344, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4593: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4593-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4593 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4593-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2, 3:4 and 3:5 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 455810, 6046378, 10362128, 813982, 1066, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4642: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4642-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4642 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4642-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:0, 3:2 and 3:3 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1177788, 15259345, 36513927, 4010337, 8492, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4715: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4715-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4715 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4715-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 and 3:4 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 299809, 4506373, 8998382, 1144656, 1734, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4936: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4936-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4936 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4936-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 and 3:4 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 559489, 3160102, 5505866, 860468, 1618, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4942: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4942-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4942 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4942-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:0, 3:2 and 3:3 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 698363, 7853477, 20759774, 3990155, 12681, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 4962: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-4962-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 4962 closed

The [first-bridge ledger](weight-eight-six-joins-u54-4962-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2, 3:3 and 3:4 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 711960, 9213234, 21793568, 3251198, 8857, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5212: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5212-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5212 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5212-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 and 3:4 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 347233, 1816085, 3309010, 619657, 1334, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5221: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5221-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5221 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5221-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2, 3:3 and 3:4 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 412572, 4838117, 12468604, 2896898, 8461, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5224: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5224-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5224 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5224-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:0, 3:2 and 3:3 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 556845, 5718903, 14308402, 2839896, 8123, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5229: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5229-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5229 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5229-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:4 and 3:5 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 240007, 2387828, 5489049, 997228, 967, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5230: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5230-one-t5-first-coverage.tsv) covers 295 of 304 keys. 9 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5230 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5230-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including nine targeted retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1345994, 8585035, 16882393, 3057809, 10571, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5274: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5274-one-t5-first-coverage.tsv) covers 291 of 304 keys. 13 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5274 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5274-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including thirteen targeted retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2603754, 17345230, 33478604, 4655946, 13401, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5283: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5283-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5283 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5283-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 and 3:3 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 510073, 5180629, 9524899, 887278, 235, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5284: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5284-one-t5-first-coverage.tsv) covers 286 of 304 keys. 18 remain open. The global frontier and length range are unchanged.

One-T5 root 5284: bounded first-child coverage and eighteen targeted retries The [first-bridge ledger](weight-eight-six-joins-u54-5284-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

One-T5 root 5284: bounded first-child coverage and targeted retries The [first-bridge ledger](weight-eight-six-joins-u54-5284-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5284 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5284-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-5284-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 3388557, 42374153, 105544238, 13988249, 39630, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5318: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5318-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5318 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5318-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:0 and 3:1 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 430167, 4646661, 7488237, 478392, 105, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5319: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5319-one-t5-first-coverage.tsv) covers 241 of 304 keys. 63 remain open. The global frontier and length range are unchanged.

One-T5 root 5319: bounded first-child coverage and thirty-six exact targeted retries The [first-bridge ledger](weight-eight-six-joins-u54-5319-one-t5-first-coverage.tsv) covers 277 of 304 keys. 27 remain open. The global frontier and length range are unchanged.

One-T5 root 5319: completed all weight-five checks The [first-bridge ledger](weight-eight-six-joins-u54-5319-one-t5-first-coverage.tsv) covers 299 of 304 keys. 5 remain open. The global frontier and length range are unchanged.

One-T5 root 5319: completed 3:5 and 3:6 with bounded targeted retries The [first-bridge ledger](weight-eight-six-joins-u54-5319-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

One-T5 root 5319: All 207 [second-offset slices](weight-eight-six-joins-u54-5319-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-5319-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 5319: All 207 [second-offset slices](weight-eight-six-joins-u54-5319-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [first-bridge ledger](weight-eight-six-joins-u54-5319-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5319 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5319-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-5319-one-t5-3-4-second-coverage.tsv) passed audit for key 3:4. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 3431532, 49103813, 120724800, 13479071, 35541, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5476: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5476-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5476 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5476-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 327996, 3253337, 6415563, 862995, 2564, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

#### One-T5 root 5535 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5535-one-t5-first-coverage.tsv) covers all 304 keys. bounded first-child coverage The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1106247, 5994962, 8499163, 919472, 2375, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5646: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5646-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5646 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5646-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 and 3:3 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 227193, 2154010, 4375808, 556253, 385, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5649: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5649-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5649 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5649-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 retry The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 204960, 2266501, 4123224, 427552, 255, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5747: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5747-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5747 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5747-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 and 3:4 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 311349, 4205300, 7519517, 848857, 1358, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5813: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5813-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5813 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5813-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including three targeted retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 679594, 8824955, 21918492, 3352806, 11346, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 5941: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-5941-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 5941 closed

The [first-bridge ledger](weight-eight-six-joins-u54-5941-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including three targeted retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 470690, 5291736, 13003890, 2787085, 13183, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6129: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-6129-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6129 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6129-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including targeted 3:2 and 3:3 retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 119047, 1163792, 2667016, 765192, 1645, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6132: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-6132-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6132 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6132-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including three targeted retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 362921, 3294000, 8355121, 2095279, 8146, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6136: bounded first-child coverage The [first-bridge ledger](weight-eight-six-joins-u54-6136-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6136 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6136-one-t5-first-coverage.tsv) covers all 304 keys. 304 exact first-child keys including three targeted retries The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 514962, 5249031, 14083213, 3585654, 12400, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6137: direct capped first pass The [first-bridge ledger](weight-eight-six-joins-u54-6137-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6137 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6137-one-t5-first-coverage.tsv) covers all 304 keys. direct replay of two capped weight-three keys The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 260994, 2574987, 5606807, 1089731, 1583, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6138: direct capped first pass The [first-bridge ledger](weight-eight-six-joins-u54-6138-one-t5-first-coverage.tsv) covers 298 of 304 keys. 6 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6138 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6138-one-t5-first-coverage.tsv) covers all 304 keys. direct replay of six capped keys The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1587485, 10307713, 21524873, 3957302, 12895, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6155: direct capped first pass The [first-bridge ledger](weight-eight-six-joins-u54-6155-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6155 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6155-one-t5-first-coverage.tsv) covers all 304 keys. direct replay of two capped weight-three keys The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 318719, 3236229, 6167887, 830492, 775, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6156: direct capped first pass The [first-bridge ledger](weight-eight-six-joins-u54-6156-one-t5-first-coverage.tsv) covers 297 of 304 keys. 7 remain open. The global frontier and length range are unchanged.

One-T5 root 6156: direct retry of capped keys; retain exact rows only The [first-bridge ledger](weight-eight-six-joins-u54-6156-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6156 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6156-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-6156-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2125056, 26541192, 72176632, 14186063, 54816, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6198: direct capped first pass The [first-bridge ledger](weight-eight-six-joins-u54-6198-one-t5-first-coverage.tsv) covers 292 of 304 keys. 12 remain open. The global frontier and length range are unchanged.

One-T5 root 6198: targeted retry of eight capped weight-five keys The [first-bridge ledger](weight-eight-six-joins-u54-6198-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 6198: direct retry of four capped weight-three keys The [first-bridge ledger](weight-eight-six-joins-u54-6198-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6198 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6198-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-6198-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2375810, 33874926, 92885379, 17175540, 70746, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6201: direct capped first pass The [first-bridge ledger](weight-eight-six-joins-u54-6201-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 6201: direct retry of four capped weight-three keys The [first-bridge ledger](weight-eight-six-joins-u54-6201-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6201 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6201-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-6201-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1565839, 20038017, 44352213, 4448717, 3213, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6202: direct capped first pass The [first-bridge ledger](weight-eight-six-joins-u54-6202-one-t5-first-coverage.tsv) covers 90 of 304 keys. 214 remain open. The global frontier and length range are unchanged.

One-T5 root 6202: bounded first pass on higher weight-five keys The [first-bridge ledger](weight-eight-six-joins-u54-6202-one-t5-first-coverage.tsv) covers 213 of 304 keys. 91 remain open. The global frontier and length range are unchanged.

One-T5 root 6202: bounded retry of 48 weight-five keys at 11 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6202-one-t5-first-coverage.tsv) covers 260 of 304 keys. 44 remain open. The global frontier and length range are unchanged.

One-T5 root 6202: bounded retry of next 22 weight-five keys at 14 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6202-one-t5-first-coverage.tsv) covers 282 of 304 keys. 22 remain open. The global frontier and length range are unchanged.

One-T5 root 6202: bounded replay of final 18 weight-five keys The [first-bridge ledger](weight-eight-six-joins-u54-6202-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 6202: All 207 [second-offset slices](weight-eight-six-joins-u54-6202-one-t5-3-0-second-coverage.tsv) passed audit for key 3:0. The [first-bridge ledger](weight-eight-six-joins-u54-6202-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

One-T5 root 6202: All 207 [second-offset slices](weight-eight-six-joins-u54-6202-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-6202-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 6202: All 207 [second-offset slices](weight-eight-six-joins-u54-6202-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [first-bridge ledger](weight-eight-six-joins-u54-6202-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6202 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6202-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-6202-one-t5-3-5-second-coverage.tsv) passed audit for key 3:5. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 11819633, 143967579, 392040581, 61524359, 256593, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6278: direct capped first pass The [first-bridge ledger](weight-eight-six-joins-u54-6278-one-t5-first-coverage.tsv) covers 124 of 304 keys. 180 remain open. The global frontier and length range are unchanged.

One-T5 root 6278: direct capped pass of untouched high weight-five keys The [first-bridge ledger](weight-eight-six-joins-u54-6278-one-t5-first-coverage.tsv) covers 257 of 304 keys. 47 remain open. The global frontier and length range are unchanged.

One-T5 root 6278: targeted weight-five retry at 12 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6278-one-t5-first-coverage.tsv) covers 298 of 304 keys. 6 remain open. The global frontier and length range are unchanged.

One-T5 root 6278: bounded retry of six weight-three keys The [first-bridge ledger](weight-eight-six-joins-u54-6278-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 6278: All 207 [second-offset slices](weight-eight-six-joins-u54-6278-one-t5-3-0-second-coverage.tsv) passed audit for key 3:0. The [first-bridge ledger](weight-eight-six-joins-u54-6278-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6278 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6278-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-6278-one-t5-3-1-second-coverage.tsv) passed audit for key 3:1. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 2487559, 31780282, 60817819, 3605099, 1041, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6279: direct capped first pass The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 29 of 304 keys. 275 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: direct capped pass of untouched higher weight-five keys The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 50 of 304 keys. 254 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded retry of 27 weight-five keys at 12 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 67 of 304 keys. 237 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded next weight-five batch The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 73 of 304 keys. 231 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded higher weight-five batch at 16 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 90 of 304 keys. 214 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded next 12 weight-five keys The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 92 of 304 keys. 212 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded higher weight-five batch at 18 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 110 of 304 keys. 194 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded next high weight-five batch The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 118 of 304 keys. 186 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded higher weight-five batch at 20 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 143 of 304 keys. 161 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded higher weight-five batch at 20 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 171 of 304 keys. 133 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded next higher weight-five batch The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 190 of 304 keys. 114 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded higher weight-five batch at 20 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 215 of 304 keys. 89 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded final higher weight-five batch The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 229 of 304 keys. 75 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded replay of capped weight-five gaps at 30 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 244 of 304 keys. 60 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded next weight-five gaps at 30 seconds/key The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 261 of 304 keys. 43 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded replay of higher capped weight-five keys The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 280 of 304 keys. 24 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: bounded replay of remaining higher weight-five keys The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 295 of 304 keys. 9 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: replay of final five capped weight-five keys The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 300 of 304 keys. 4 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-one-t5-3-6-second-coverage.tsv) passed audit for key 3:6. The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 301 of 304 keys. 3 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-one-t5-3-4-second-coverage.tsv) passed audit for key 3:4. The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 6279: All 207 [second-offset slices](weight-eight-six-joins-u54-6279-one-t5-3-2-second-coverage.tsv) passed audit for key 3:2. The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6279 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6279-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-6279-one-t5-3-3-second-coverage.tsv) passed audit for key 3:3. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 20867840, 285863132, 716923463, 75058517, 205928, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6354: first-key direct 2-second cap The [first-bridge ledger](weight-eight-six-joins-u54-6354-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6354 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6354-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-6354-one-t5-3-0-second-coverage.tsv) passed audit for key 3:0. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1009322, 6871349, 7408277, 194774, 33, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6505: first-key direct 2-second cap The [first-bridge ledger](weight-eight-six-joins-u54-6505-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 6505: All 207 [second-offset slices](weight-eight-six-joins-u54-6505-one-t5-3-4-second-coverage.tsv) passed audit for key 3:4. The [first-bridge ledger](weight-eight-six-joins-u54-6505-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6505 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6505-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-6505-one-t5-3-5-second-coverage.tsv) passed audit for key 3:5. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 706858, 5647892, 7290676, 344668, 204, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.

One-T5 root 6508: first-key direct 2-second cap The [first-bridge ledger](weight-eight-six-joins-u54-6508-one-t5-first-coverage.tsv) covers 302 of 304 keys. 2 remain open. The global frontier and length range are unchanged.

One-T5 root 6508: All 207 [second-offset slices](weight-eight-six-joins-u54-6508-one-t5-3-0-second-coverage.tsv) passed audit for key 3:0. The [first-bridge ledger](weight-eight-six-joins-u54-6508-one-t5-first-coverage.tsv) covers 303 of 304 keys. 1 remain open. The global frontier and length range are unchanged.

#### One-T5 root 6508 closed

The [first-bridge ledger](weight-eight-six-joins-u54-6508-one-t5-first-coverage.tsv) covers all 304 keys. All 207 [second-offset slices](weight-eight-six-joins-u54-6508-one-t5-3-1-second-coverage.tsv) passed audit for key 3:1. The [direct checker](audit-u54-direct-root-coverage.py) reconstructed the normalized root vector `1, 1196663, 12778683, 18416255, 614000, 150, 0`, counting the common root once. This excludes only the one-T5 case at this root, not any unrestricted length.
