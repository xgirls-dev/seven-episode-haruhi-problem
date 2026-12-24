# Deficit 53 search checkpoint: 17 December 2026

This is an **in-progress search record**, not a certificate or a new lower bound. It follows [C999](../certificates/C999-5901-weight-eight-six-joins-u52/STATEMENT.md), which excludes deficit 52 in both join patterns in this branch.

Scope: a 5,901-play candidate with a class-disjoint seven-block open path, six long joins of total weight eight, excess 13, a combined ordinary-cycle and repeated-run budget of one, and no exceptional cycles. The start census was generated independently in Python and C++; both enumerations agreed on 5,885 normalized starts per join pattern.

| Long-join pattern | Recorded exclusions | Open in published frontier |
| --- | ---: | ---: |
| Four T3, two T4 | 5,885 | 0 |
| Five T3, one T5 | 5,885 | 0 |
| Total | 11,770 | 0 |

[Open starts by census ordinal](weight-eight-six-joins-u53-frontier.tsv) records which starts are still outstanding and identifies their first-block spellings. A start is credited only when its entire traversal finishes, or all its first joins are covered. For a first join split further by the spelling of its next block, the audited intervals must cover the entire bank. A timeout or partial traversal does not count toward the exclusion.

The 18:06 UTC pass checked 333 more disjoint second-word intervals for first bridges 4:12, 4:13, and 4:14 at two-T4 start 5732. First bridge 4:12 narrowed to three 10,000-index gaps; 4:13 and 4:14 each have three million-index intervals unchecked. Across both U53 patterns, 51 normalized starts remain open.

At 18:36 UTC, a replay using the C999 runner with a second-block index filter checked `[17320000,17320100)` for first bridge 4:12 at start 5732. That slice completed with zero second-block visits and zero terminal paths. The 18:46 UTC pass checked `[17320100,17325594)` and `[17325594,17330000)` with 48 and 89 second-block visits, respectively, and no terminal paths. These three adjacent slices fully cover `[17320000,17330000)`. The filter restricts only the second block, in both candidate loops; a nonempty control split reproduced the unsplit visit counts. The 18:56 UTC pass checked those two remaining ranges, `[17910000,17920000)` and `[19130000,19140000)`, with 130 and 8 second-block visits and no terminal paths. An independent full replay of first bridge 4:12 with the unmodified C999 runner and the pinned U53 bank also finished with visits `1, 215314, 8350012, 20107457, 1641370, 1129, 0` and zero survivors. The replay selected only that bridge: `FIRST_TYPE=4 FIRST_LO=12 FIRST_HI=13 ./exact bank13-q1.tsv 53 two-t4-bad 5732 5733`, where `exact` is the compiled C999 `w8d6-budget.cpp`. This closes 4:12, leaving 27 first bridges at start 5732; the 51 open-start count is unchanged.

The 19:06 UTC pass ran a complete replay of first bridge 4:13 at start 5732 with the same unmodified C999 runner and pinned bank. It had visits `1, 215314, 8350012, 20107457, 1641370, 1129, 0` and zero survivors. This is a separate traversal from 4:12, not symmetry credit. It leaves 26 unchecked first bridges at start 5732 and 51 open normalized starts overall.

### Paired first bridges at start 5732

The 19:16 UTC pass directly replayed first bridge 4:14 (target 1706) with the unmodified C999 runner. Visits were `1, 175400, 6837605, 16078995, 1203194, 782, 0`, with no survivors. The sibling 4:16 (target 1708) is excluded by the following relabeling, not an additional traversal.

The swap of zero-based symbols 5 and 6 leaves the 30 occupied rotation classes of root spelling `5A5A5A5A5` invariant. Two independently legal first bridges whose targets differ by this swap have bijective continuations: relabel all states after the first join. This preserves overlap and bad-window tests, resources and spelling ranks, and the disjointness check against the fixed root mask. We do not relabel the starting spelling or require the root endpoint to be fixed. To reproduce the mask and bridge-pair check:

```python
from itertools import permutations
P = list(permutations(range(7)))
def rotclass(s):
    i = s.index(0)
    return s[i:] + s[:i]
def swap(s):
    return tuple(11-c if c in (5, 6) else c for c in s)
end = tuple(range(7))
used = {rotclass(end)}
for op in "5A5A5A5A5":
    if op == "A":
        end = end[2:6] + (end[1], end[0], end[6])
        used.add(rotclass(end))
    else:
        for _ in range(int(op)):
            end = end[1:6] + (end[0], end[6])
            used.add(rotclass(end))
assert end == (5, 4, 0, 1, 2, 3, 6)
assert len(used) == 30 and {rotclass(swap(s)) for s in used} == used
def targets(j):
    ans = []
    for t in P:
        if t[:6-j] != end[j:6]:
            continue
        w = end[:6] + t[6-j:6]
        if all(len(set(w[i:i+6])) < 6 for i in range(1, j)):
            ans.append(t)
    return ans
for j, count in [(3, 8), (4, 44)]:
    t = targets(j)
    assert len(t) == count
    mates = [t.index(swap(s)) for s in t]
    assert all(mates[k] != k and mates[mates[k]] == k for k in range(count))
    print(j, [(k, h) for k, h in enumerate(mates) if k < h])
    if j == 4:
        print([(k, P.index(t[k])) for k in (12, 13, 14, 16)])
```

With 4:14/4:16 excluded, 24 first bridges at start 5732 remain, in 12 pairs: T3 `0/1, 2/4`; T4 `15/17, 18/19, 20/22, 21/23, 24/30, 25/31, 26/32, 27/33, 38/39, 40/42`. The 51 open normalized starts and the unrestricted bound are unchanged.

The 19:26 UTC pass directly replayed 4:15 (target 1707; visits `1, 53768, 2122069, 4278164, 251882, 117, 0`) and 4:18 (target 1710; visits `1, 125401, 5664216, 13340216, 831044, 246, 0`) with zero survivors. The checked relabeling excludes their partners 4:17 and 4:19. Ten representative traversals remain at 5732: T3 `0, 2` and T4 `20, 21, 24, 25, 26, 27, 38, 40`. The 51 open-start count is unchanged.

The 19:36 UTC pass directly replayed 4:20 (target 1712; visits `1, 107503, 4390574, 9399231, 591816, 155, 0`) and 4:21 (target 1713; visits `1, 52270, 2236777, 4482460, 248864, 92, 0`) in one run, with zero survivors. The checked relabeling excludes 4:22 and 4:23. Eight representative traversals remain at 5732: T3 `0, 2` and T4 `24, 25, 26, 27, 38, 40`. The 51 open-start count is unchanged.

The 19:46 UTC pass completed a batched replay of T4 bridges 24–27, with zero survivors. The per-bridge visit vectors (counting the common root once per row) were:

| First bridge | Target | Visits |
| --- | ---: | --- |
| 4:24 | 1716 | `1, 99144, 4127747, 9071095, 561535, 186, 0` |
| 4:25 | 1717 | `1, 48454, 1994080, 4171919, 213289, 77, 0` |
| 4:26 | 1718 | `1, 190052, 7366556, 17424981, 1427680, 911, 0` |
| 4:27 | 1719 | `1, 58286, 2216324, 4187481, 184093, 63, 0` |

The relabeling excludes 4:30–4:33 as well. Four representative traversals remain at 5732: T3 `0, 2` and T4 `38, 40`. The 51 open-start count is unchanged.

The 20:06 UTC pass split 4:38 (target 1734) into 21 disjoint second-block intervals covering `[0,20334270)`, using the same two-loop filter and one bank load. The split control again gave 15 + 3 = 18 second-block visits. Every interval logged completion without a terminal path. Summing the verified visits, counting the common root once, gives `1, 241653, 11199088, 31496366, 3094777, 1966, 0`. This excludes 4:38 and its relabeled mate 4:39. The remaining representatives at 5732 are T3 `0, 2` and T4 `40`; the 51 open-start count is unchanged.

The 20:16 UTC pass completed all 21 second-block intervals for 4:40 (target 1736), with visits `1, 36493, 1508650, 3004948, 174229, 63, 0`. This excludes 4:40 and its relabeled mate 4:42, finishing the T4 first bridges at start 5732. In the same pass, 3:0 (target 864) completed `[0,11000000)` with visits `1, 103268, 4242840, 29203585, 3006367, 1471, 0`; the interrupted subsequent interval was not credited. Remaining representatives are T3 `0` on `[11000000,20334270)` and T3 `2` over the full bank. The 51 open-start count is unchanged.

The 20:26 UTC pass completed eight additional exact slices for 3:0, covering `[11000000,19000000)` with visits `1, 134300, 5641966, 46911984, 7517283, 8652, 0`. The uninterrupted coverage for 3:0 is now `[0,19000000)`; nothing from the interrupted next slice was credited. The two outstanding representatives at 5732 are 3:0 on `[19000000,20334270)` and 3:2 over the full bank. The 51 open-start count is unchanged.

The 20:36 UTC pass finished both remaining T3 representatives at start 5732. For 3:0, 14 final slices cover `[19000000,20334270)` with visits `1, 4085, 1314282, 19669047, 3094812, 2768, 0`; the full-bank aggregate is `1, 241653, 11199088, 95784616, 13618462, 12891, 0`. For 3:2 (target 866), 21 slices cover `[0,20334270)` with visits `1, 36493, 1508650, 9258316, 794878, 351, 0`. Their relabeled partners 3:1 and 3:4 are excluded by the checked swap. This clears the last open representatives on the published two-T4 frontier. The table and TSV above are the prior consolidated snapshot; reconciliation and the standalone two-T4 replay certificate are still pending. The 50 one-T5 starts and the unrestricted length range are unchanged.

### One-T5 continuation

The 20:46 UTC pass replayed two first bridges at one-T5 start 1915 (bank offset 9614595, spelling `5A5A5A5`). Both covered the full 20,334,270-index bank in 21 audited intervals each and had zero terminal paths. For 3:4 (target 8), visits were `1, 9870, 3777396, 6294101, 243470, 17, 0`; for 3:6 (target 10), visits were `1, 9312, 3473312, 5530376, 190015, 12, 0`. These are direct bridge exclusions only; no change to the consolidated start totals.

The 20:56 UTC pass completed 3:0 and 3:1 at one-T5 start 1915 (targets 0 and 1), with no second-block visits. At 3:2 (target 6), twelve exact intervals verified `[0,12000000)`, with visits `1, 33981, 11535005, 21440944, 934278, 94, 0`. The interrupted next interval was not credited. No change to the consolidated start totals.

The 21:06 UTC pass finished 3:2 at one-T5 start 1915. Seven exact slices covered `[12000000,19000000)`, and fourteen further exact slices covered `[19000000,20334270)`. Joined with the prior exact prefix, full-bank visits were `1, 75823, 27714900, 68240689, 4453071, 1240, 0`, with no terminal paths. This excludes 3:2; the consolidated start totals are unchanged.

The 21:16 UTC pass completed all 21 slices for each of first bridges 3:5 and 3:7 at one-T5 start 1915. For 3:5 (target 9) the visits were `1, 14, 3581, 483, 0, 0, 0`; for 3:7 (target 11) they were `1, 14, 3489, 408, 0, 0, 0`. For 3:3 (target 7), 14 completed slices covered `[0,14000000)` with visits `1, 46619, 14800364, 28913939, 1332275, 262, 0`. The next interrupted interval was not credited. No consolidated start count changed.

The 21:26 UTC pass completed 3:3 at one-T5 start 1915. Seven exact slices cover `[14000000,20334270)`; combined with the existing prefix, the full first-bridge visits were `1, 71103, 25594836, 61092528, 3581297, 814, 0`, with no terminal paths. All eight T3 first bridges at start 1915 are now ruled out. The T5-first cases and consolidated start totals are not closed by this check.

The 21:36 UTC pass checked T5-first bridges at one-T5 start 1915 with the unmodified C999 runner. The complete bridge ranges and aggregate visits (counting the root once per range) are `[0,32)`: `1, 1346636, 8387115, 9558274, 382766, 58, 0`; `[32,128)`: `1, 3327329, 21751692, 25689774, 1048568, 100, 0`; and `[128,269)`: `1, 4379805, 27353250, 30895783, 1187054, 92, 0`. The ordered target IDs were independently reconstructed from `5A5A5A5` and checked against the matching start/done rows. All 269 completed bridges had zero terminal paths. The interrupted bridge 5:269 (target 1845) is not credited. Replay with `FIRST_LOG=1 FIRST_TYPE=5 FIRST_LO=<lo> FIRST_HI=<hi> ./exact bank13-q1.tsv 53 one-t5-bad 1915 1916`. The remaining range is `[269,296)`; the consolidated start totals and unrestricted range are unchanged.

The 21:46 UTC pass completed the remaining T5-first range `[269,296)` at start 1915, with visits `1, 699264, 4564162, 5370644, 211298, 30, 0`. All start/done rows matched the independently reconstructed target order. The combined T5-first vector across all 296 bridges, counting the root once, is `1, 9753034, 62056219, 71514475, 2829686, 280, 0`. Together with the eight audited T3-first bridges above, this excludes **one-T5 start 1915**. It does not exclude the whole one-T5 family or change the unrestricted bounds.

Two further one-T5 starts finished in the 21:46 UTC pass. At 1914 (offset 9614411, spelling `5A5A5A4`), all eight T3-first bridges gave visits `1, 24894, 8421091, 13708676, 508251, 24, 0` and all 296 T5-first bridges gave `1, 918938, 5090867, 4639140, 121717, 0, 0`. At 2043 (offset 10385553, spelling `5A5A5A5A2A5A5A5`), the complete unsplit run gave `1, 407168, 3953670, 5093133, 156693, 11, 0`. The ordered target IDs matched all 304 bridge start/done pairs per root, with no terminal paths. These exclude both starts; the one-T5 frontier in the table now has 47 entries.

Two runs timed out after verified prefixes. At 2116 (offset 10740462), all eight T3-first bridges and T5-first indices `[0,216)` completed, cumulatively `1, 1604444, 15956391, 29368782, 2225280, 1845, 0`. At 2146 (offset 10874537), T3-first indices `[0,4)` completed, cumulatively `1, 26177, 7245527, 16128741, 948526, 419, 0`. The next interrupted bridge in each run was not credited. All four checks used the pinned bank and unmodified C999 runner in `53 one-t5-bad` mode. Neither the pending two-T4 reconciliation nor the unrestricted bounds changed.

The 21:56 UTC pass completed two more one-T5 starts. At 2116, the audited remainder `5:[216,296)` gave `1, 481981, 2506011, 3513919, 285359, 204, 0`. Combined with the preceding pass, all 304 first bridges now have visits `1, 2086425, 18462402, 32882701, 2510639, 2049, 0`, counting the root once. At 2146, the audited T3 remainder `3:[4,8)` gave `1, 4254, 1097097, 1560119, 38826, 8, 0` and all 296 T5-first bridges gave `1, 1461459, 7238272, 7468800, 316598, 74, 0`. With the earlier T3 prefix, its full aggregate is `1, 1491890, 15580896, 25157660, 1303950, 501, 0`. Both root offsets and each ordered bridge/target in the newly covered ranges were independently audited. The remaining published one-T5 frontier is 45 starts.

A separate whole-root replay with `ROOT_SECONDS=65` interrupted all three selected roots (1824, 3210, 5440). No coverage was credited for these interruptions. The two-T4 reconciliation and overall length bounds are unchanged.

The 22:06 UTC pass excluded nine more one-T5 starts. At 2323 (offset 11869490), all 304 independently matched bridge-start/done pairs completed with visits `1, 665117, 6653288, 8444274, 229229, 0, 0`; no terminal paths.

Two whole-root sweeps used the pinned bank and the unchanged C999 runner with `ROOT_ONLY` (sorted selected ordinals), in `53 one-t5-bad` mode. The first selected `2341 2410 3119 5332 5436 5813 5863` in `[2341,5864)` with `ROOT_SECONDS=32`; the second selected `2634 2654 2955 3969 4002 4231 4239 4889 5029 5042` in `[2634,5043)` with `ROOT_SECONDS=20`. Every completed root had the expected offset and zero survivors. The visits below are differences of consecutive completion vectors (the runner rolls back skipped roots). Replay successful selections without the time limit if necessary.

Start | Bank offset | Exact visit vector
---: | ---: | :---
2410 | 12591525 | `1, 472893, 5022003, 6062126, 219085, 10, 0`
3119 | 13714842 | `1, 678969, 4875311, 6359320, 404532, 78, 0`
5332 | 17730300 | `1, 159222, 1473907, 2576814, 172006, 25, 0`
5436 | 17901731 | `1, 157948, 1451807, 2553589, 174120, 25, 0`
5813 | 19699998 | `1, 380749, 3934621, 4568771, 74628, 0, 0`
5863 | 20187727 | `1, 682727, 5473310, 5617103, 99111, 0, 0`
2634 | 13083929 | `1, 738927, 3074189, 3880473, 445536, 421, 0`
3969 | 16106218 | `1, 467839, 1877120, 2506194, 322080, 170, 0`

At 2341, all 296 T5-first bridges completed in a separate direct replay with visits `1, 1406205, 7548817, 7479377, 286151, 39, 0`, with independently checked target order. Its T3-first case is still open. No timeouts are counted. The published one-T5 frontier has 36 starts, and the unrestricted range is unchanged.

The 22:16 UTC pass closed one-T5 start 2341 by directly replaying all eight T3-first bridges. Their exact visits are `1, 62279, 18055266, 33564591, 1611380, 208, 0`, with zero terminal paths and independently checked endpoints. The T5-first bridges were excluded in the preceding pass.

A separate whole-root sweep used `ROOT_SECONDS=33`, selecting `2429 2669 2962 3209 3388 3633 5206 5439 5731` with `ROOT_ONLY` in `[2429,5732)` using the pinned C999 runner in mode `53 one-t5-bad`. Start 2962 (offset 13491926) finished with visits `1, 486348, 4260446, 8107377, 1054448, 732, 0`; 3209 (offset 14119499) finished with `1, 436701, 6785795, 10036970, 440177, 81, 0` after subtracting the prior exact vector. Both had zero survivors. Other starts produced no completion and are uncredited.

At start 2429 (offset 12722395), an independent filtered replay checked T5-first bridges `[0,231)` with visits `1, 1264477, 6525508, 7431379, 380542, 4, 0` and no terminal paths. Target order was checked independently; the interrupted bridge 5:231 is not credited. The remaining T5 range is `[231,296)`, and the T3-first bridges remain open. The published one-T5 table now has 33 open starts. Unrestricted length bounds are unchanged.

The 22:26 UTC pass closed one-T5 start 2429. The remaining T5 bridges `[231,296)` completed with visits `1, 537257, 2699377, 3006446, 153183, 6, 0`; all eight T3-first bridges completed with `1, 32096, 8684079, 18806126, 1119290, 279, 0`. Each target was checked against an independently decoded endpoint. Together with the previous T5 prefix, every first bridge finished with zero terminal paths.

The unchanged runner also swept `2669 3388 3633 3753 4033 5206 5439 5731` with `ROOT_ONLY` in `[2669,5732)`, `ROOT_SECONDS=46`, mode `53 one-t5-bad`. Three matched completion rows (individual visits after subtracting the previous exact cumulative vector):

Start | Bank offset | Exact visit vector
---: | ---: | :---
2669 | 13150019 | `1, 798692, 7768329, 13499180, 1139012, 310, 0`
3633 | 15563204 | `1, 917078, 9605021, 15400454, 953327, 179, 0`
4033 | 16146231 | `1, 528095, 5152139, 9598554, 1205870, 649, 0`

The remaining roots were interrupted and are not credited. The published one-T5 frontier now lists 29 starts; the unrestricted length interval is unchanged.

The 22:36 UTC pass excluded one-T5 start 5731 (offset 19138634). The uninterrupted T3-first prefix `[0,6)` gave visits `1, 53067, 18276342, 40536240, 2517570, 899, 0`; the direct remainder `[6,8)` gave `1, 1635, 555357, 739837, 23055, 0, 0`. All T5-first indices `[0,296)` gave `1, 3171328, 18438771, 20395368, 848097, 211, 0`. Each ordered bridge target was independently checked; no terminal path appeared in any completed range.

At start 3388 (offset 14726199), all T5-first bridges finished with `1, 1488531, 7412560, 9438203, 684336, 450, 0` and the T3-first prefix `[0,3)` finished with `1, 19207, 4603314, 11931472, 1047936, 726, 0`. These have independently matched target ordering and zero terminal paths. The interrupted T3 bridge 3:3 is not credited, so `[3,8)` remains. The published one-T5 frontier has 28 starts; no overall length bound changed.

The 22:46 UTC pass excluded four more one-T5 starts. At 3388, T3-first indices `[3,8)` gave visits `1, 16535, 4171960, 9618248, 605220, 399, 0`. Combined with the exact T3 prefix and all T5-first keys in the preceding pass, this covers its entire root. The pinned unmodified runner completed the following other roots, with independently verified order of all 304 target IDs and zero terminal paths:

Start | Bank offset | Exact visit vector
---: | ---: | :---
3753 | 15924438 | `1, 829031, 8388552, 15552625, 1326261, 468, 0`
4244 | 16250944 | `1, 1101304, 5245020, 8111331, 1282037, 1967, 0`
5048 | 17171814 | `1, 1322442, 6367485, 10364065, 1608801, 2765, 0`

The verified prefix at 2972 (offset 13499995) covers T3 indices `[0,3)`, visits `1, 32665, 5738662, 18356590, 4389022, 11086, 0`. At 3081 (offset 13591978), all T3 bridges and T5 indices `[0,164)` finished, visits `1, 1770691, 10378684, 15999830, 1441854, 1026, 0`. All these completed bridge pairs had zero terminal paths; the next interrupted bridges are uncredited. The published one-T5 frontier now lists 24 starts. No general length bound changed.

The 22:56 UTC pass excluded four more one-T5 starts. At 2972, T3 indices `[3,8)` gave `1, 5868, 1648997, 5647408, 1399637, 4128, 0` and all T5-first indices gave `1, 1515203, 6453382, 8653282, 1170681, 1770, 0`. At 3081, the T5-first remainder `[164,296)` gave `1, 1395762, 6357207, 7556109, 601845, 466, 0`. Combined with the preceding exact prefixes, both roots had full coverage and no terminal paths.

Two further whole-root traversals with the same pinned runner yielded:

Start | Bank offset | Exact visit vector
---: | ---: | :---
5206 | 17325495 | `1, 1119477, 11046847, 19603835, 1753407, 1818, 0`
5439 | 17911816 | `1, 1684511, 16829195, 25691290, 1393836, 595, 0`

All completed ranges were matched to independently decoded bridge targets. For 5439, the external timeout returned 124 **after** all 304 bridge-done rows, matching root-done row, and final run summary had been written; the audit required all of them and confirmed zero terminals. No interrupted subtree is credited. The published one-T5 frontier has 20 starts. The unrestricted bounds are unchanged.

The 23:06 UTC pass excluded one-T5 start 4368 (offset 16299262), with visits `1, 2173465, 10791989, 16110200, 1853732, 1955, 0`. The independent audit matched all 304 ordered bridge pairs, the root completion and zero terminal paths.

At 3120 (offset 13714954), T3-first indices `[0,2)` matched and completed with no second-block visits. At 4414 (offset 16357385), T3-first indices `[0,3)` finished with `1, 47234, 7800087, 20453737, 2586019, 2665, 0`. A separate replay at 4414 finished T5-first indices `[0,262)` with `1, 2213066, 10826570, 14765046, 1464712, 1476, 0`. Both audits verified target order and zero terminal paths. The remaining bridges in these two roots received no credit. The published one-T5 frontier has 19 starts. The unrestricted bounds are unchanged.

The 23:16 UTC pass excluded one-T5 start 4414. Audited replays of the remaining T5-first range `[262,296)` gave visits `1, 335580, 1467528, 1680695, 128058, 186, 0`, and T3-first range `[3,8)` gave `1, 32933, 5848062, 13670184, 1298540, 1292, 0`. Every ordered target matched the independently decoded endpoint. Together with the preceding exact prefixes, all 304 first bridges are covered with zero terminal paths.

At 3120 the T5-first prefix `[0,105)` completed with visits `1, 2870371, 16342601, 23528906, 1946483, 749, 0`, with independently matched target order and zero terminal paths. Bridge 5:105 was interrupted and is not credited. The published one-T5 frontier has 18 starts. Overall length bounds are unchanged.

The 23:26 UTC pass completed T5-first bridges `[105,296)` at one-T5 start 3120, with visits `1, 4174352, 23309026, 32340639, 2535960, 859, 0`. The pinned bank was regenerated and its checksum matched; all ordered targets were independently checked and there were zero terminal paths. This finishes all 296 T5-first bridges. The separate T3-first replay interrupted bridge 3:2 (target 1446) without any new completion, so T3-first indices `[2,8)` remain. The published start counts and unrestricted length bounds are unchanged.

The 23:36 UTC pass finished T3-first bridge 3:2 (target 1446) at start 3120 with visits `1, 72424, 16332154, 44686025, 4683192, 2401, 0`. A separate replay finished all T3-first bridges `[4,8)` with `1, 18563, 5027746, 10284580, 598066, 135, 0`. The independently generated targets matched, and both exact traces had zero terminal paths. Bridge 3:3 (target 1447) was interrupted and remains the only unchecked bridge at 3120. The published start counts and unrestricted bounds are unchanged.

The 23:46 UTC pass excluded one-T5 start 3120 by completing its final T3-first bridge 3:3 (target 1447). The exact traversal had visits `1, 58781, 13705576, 37087152, 3544582, 1770, 0`, zero terminal paths, and a matching root completion. The target was independently reconstructed. Together with the previously audited ranges, all 304 first bridges are covered. The published one-T5 frontier has 17 starts; the unrestricted length bounds are unchanged.

Further exact prefixes from the 23:46 UTC pass: at 4475 (offset 16516387) T3-first `[0,3)` completed with visits `1, 44566, 11009269, 28865691, 2998934, 2094, 0`; at 5125 (offset 17215816) T3-first `[0,4)` completed with visits `1, 56147, 8349253, 23296588, 4183531, 5956, 0`. Neither had a terminal path. The independently generated bridge order matched both traces; nothing from either next interrupted bridge is credited. The published frontier count is unchanged.

The 23:56 UTC pass excluded both one-T5 starts 4475 and 5125. At 4475, all T5-first bridges gave visits `1, 2491572, 12417176, 14878832, 1108770, 604, 0` and the T3-first remainder `[3,8)` gave `1, 23315, 5722107, 12557997, 858912, 399, 0`. At 5125, all T5-first bridges gave `1, 1667723, 7015536, 9391035, 1277593, 1988, 0` and the T3-first remainder `[4,8)` gave `1, 7376, 1444677, 3411093, 474188, 568, 0`. Every new completion matched the independently reconstructed bridge order; no terminal paths appeared. With the preceding exact prefixes, both roots have full coverage. The published one-T5 frontier now has 15 starts. The unrestricted length range is unchanged.

The 00:06 UTC pass excluded one-T5 start 5201 (offset 17312552): all T3-first bridges gave visits `1, 61384, 12599009, 34203428, 5550119, 8925, 0`; all T5-first bridges gave `1, 1733504, 7949845, 10666071, 1361967, 2679, 0`. Both matched independently reconstructed targets and completed with zero terminal paths. At 5207 (offset 17325594), T5-first indices `[0,83)` were independently audited with visits `1, 2583877, 14702847, 22509305, 2522476, 4426, 0`. Bridge 5:83 (target 2303) interrupted, so it is not credited. The published one-T5 frontier has 14 starts. The unrestricted length range is unchanged.

The 00:16 UTC pass completed T5-first bridges `[83,296)` at start 5207 with visits `1, 7022562, 37728432, 51788394, 4817957, 7777, 0`, completing the T5 side after the prior exact prefix. T3-first `[0,2)` also completed with visits `1, 14470, 4474730, 10838538, 802878, 262, 0`. The pinned bank was regenerated and its checksum matched. The independent target-order audit found zero terminal paths in both completed ranges. T3 bridge 3:2 (target 1586) interrupted, so `[2,8)` is still open. Start counts and overall length bounds are unchanged.

The 00:26 UTC pass completed and independently audited T3-first bridges `[4,8)` at start 5207 with visits `1, 2713, 1290877, 2532507, 92998, 50, 0`. No terminal paths appeared. Bounded direct replays of 3:2 (target 1586) and 3:3 (target 1587) timed out without completion; neither is credited. These are the only two unchecked first bridges at 5207. Start counts and unrestricted length bounds are unchanged.

The 00:46 UTC pass split T3-first bridge 3:2 (target 1586) at start 5207 by second-block bank index, using the previously checked second-block filter. Exact slices `[0,5000000)` and `[5000000,10000000)` completed with visits `1, 14157, 3129526, 6593783, 449313, 90, 0` and `1, 9283, 3490783, 9673373, 819656, 326, 0` respectively. The joined prefix `[0,10000000)` gives `1, 23440, 6620309, 16267156, 1268969, 416, 0`, counting the root once. Both traces matched the independently decoded target and had zero terminal paths. The next slice `[10000000,15000000)` timed out and is not credited. Replay each slice with `FIRST_LOG=1 FIRST_TYPE=3 FIRST_LO=2 FIRST_HI=3 SECOND_LO=<lo> SECOND_HI=<hi> ./exact-second bank13-q1.tsv 53 one-t5-bad 5207 5208`. Bridge 3:3, start counts and overall bounds remain unchanged.

The 00:56 UTC pass extended the exact second-block prefix for 5207 bridge 3:2 (target 1586) from 10 million through 16 million. Slices `[10000000,12000000)`, `[12000000,14000000)`, and `[14000000,16000000)` completed with visits `1, 15089, 2768916, 5963704, 485571, 138, 0`, `1, 25653, 4584139, 13527295, 1954421, 1859, 0`, `1, 20719, 3413846, 9641779, 1335085, 1763, 0` respectively. They were checked against the independently reconstructed target; none produced a terminal path. The pinned bank and slice-source digests matched after rebuilding. The interrupted `[16000000,18000000)` slice is not credited. Exact coverage is now `[0,16000000)`; bridge 3:3 and unrestricted bounds are unchanged.

The 01:06 UTC pass finished bridge 3:2 (target 1586) at start 5207. Its last slices were `[16000000,17000000)`, `[17000000,18000000)`, `[18000000,19000000)`, `[19000000,20334270)` with visits `1, 4426, 859122, 2618304, 420515, 671, 0`; `1, 10719, 3928229, 19317918, 5091896, 16970, 0`; `1, 7435, 1232036, 1916156, 109135, 25, 0`; `1, 2658, 3135626, 16590367, 3219844, 6392, 0` respectively. Their independently audited targets matched and no terminal paths appeared. The full-bank aggregate is `1, 110139, 26542223, 85842679, 13885436, 28234, 0`.

At bridge 3:3 (target 1587), exact slices `[0,5000000)`, `[5000000,10000000)`, `[10000000,14000000)`, `[14000000,17000000)` gave visits `1, 1268, 420420, 650516, 8022, 0, 0`; `1, 2183, 1656180, 4085716, 240301, 62, 0`; `1, 14906, 2470452, 6246630, 564792, 253, 0`; `1, 12238, 1790961, 3237796, 164454, 104, 0`, with independently matched targets and zero terminal paths. The interrupted `[17000000,20334270)` slice is not credited. This is the only remaining first bridge at 5207. Published start counts and unrestricted bounds are unchanged.

The 01:16 UTC pass finished bridge 3:3 (target 1587) at start 5207. Its final second-block slices `[17000000,18000000)`, `[18000000,19000000)`, and `[19000000,20334270)` gave `1, 6107, 1529444, 3886147, 269873, 711, 0`; `1, 3089, 501287, 628226, 15042, 0, 0`; `1, 1963, 3054028, 16270985, 3164017, 6387, 0` respectively, with positions and targets checked and zero terminal paths. The full-bank aggregate is `1, 41754, 11422772, 35006016, 4426501, 7517, 0`. This closes the last unchecked bridge at 5207 and excludes that one-T5 start. The published one-T5 frontier has 13 starts. Unrestricted length bounds are unchanged.

The 01:16 UTC pass also replayed all 296 T5-first bridges at one-T5 start 1824 (offset 9079674), independently matching every target. Visits were `1, 6516309, 37294417, 43775977, 2086455, 400, 0`, with zero terminal paths. T3-first coverage at 1824 has not been reconciled, so it remains listed.

The 01:26 UTC pass completed all eight T3-first bridges at one-T5 start 1824 (offset 9079674) with visits `1, 130528, 34161294, 78284967, 5181858, 1951, 0`. The independent audit matched all ordered targets and the root completion. The regenerated bank matched the pinned checksum. This completes start 1824 together with the previously verified T5-first checks. The published frontier has 12 one-T5 starts. The unrestricted length bounds are unchanged.

The 01:26 UTC pass also replayed all 296 T5-first bridges at one-T5 start 3210 (offset 14119596). Independent target-order audit matched every pair, with visits `1, 4596501, 25773246, 29707093, 1488876, 297, 0` and zero terminal paths. This does not yet close the root: its T3-first coverage remains to be checked.

The 01:36 UTC pass completed all eight T3-first bridges at one-T5 start 3210 (offset 14119596) with visits `1, 87222, 27451077, 60712105, 3860712, 1323, 0`. The independent audit matched all ordered targets and the root completion. Together with the already audited T5 coverage, this excludes start 3210.

At one-T5 start 5440 (offset 17912047), T5-first indices `[0,114)` completed with visits `1, 5937913, 36468519, 52267338, 3695206, 3333, 0` and independently matched targets. Bridge 5:114 (target 370) interrupted and is not credited. The published frontier has 11 one-T5 starts. Unrestricted length bounds are unchanged.

The 01:46 UTC pass completed T5-first indices `[114,296)` at start 5440 with visits `1, 10218366, 59788026, 77808119, 4898457, 3557, 0`. Together with the prior prefix, this covers all T5-first bridges. T3-first `[0,2)` completed without any second-block visit. Both traces matched independently reconstructed targets and showed no terminal paths. T3-first bridge 3:2 (target 4092) was interrupted; T3-first `[2,8)` remains open. Published start counts and unrestricted bounds are unchanged.

The 01:56 UTC pass completed T3-first bridges `[4,8)` at 5440 with visits `1, 46766, 13173850, 27242837, 1544422, 688, 0`, leaving bridges 3:2 and 3:3. The direct 3:2 replay timed out without completion. With the previously checked second-block filter, 3:2 (target 4092) completed second-block indices `[0,4000000)` with `1, 6163, 1827243, 3317919, 118419, 4, 0`. All exact outputs matched independent targets and had zero terminal paths. Only that verified slice is credited for 3:2. Start counts and unrestricted bounds are unchanged.

The 02:06 UTC pass extended exact second-block coverage for 5440 bridge 3:2 (target 4092) through `16000000`. New completed slices `[4000000,8000000)`, `[8000000,12000000)`, `[12000000,14000000)`, `[14000000,16000000)` gave visits `1, 36136, 8960516, 21306829, 1400034, 400, 0`; `1, 55783, 13933621, 35356833, 3465872, 2192, 0`; `1, 33465, 6585901, 18279177, 1759031, 1340, 0`; `1, 24623, 4509908, 11097650, 918093, 640, 0` respectively. Independently reconstructed targets matched the completed traces, with zero terminal paths. Interrupted slices are not credited. Bridge 3:3, the published counts, and the unrestricted length bounds are unchanged.

The 02:16 UTC pass finished bridge 3:2 (target 4092) at start 5440. Its final slices `[16000000,17000000)`, `[17000000,18000000)`, `[18000000,19000000)`, and `[19000000,20334270)` gave visits `1, 5629, 1183398, 3346302, 447040, 400, 0`; `1, 12570, 5209766, 23480140, 4269116, 9120, 0`; `1, 8642, 1647953, 2384310, 77784, 2, 0`; `1, 3040, 3938653, 19479422, 2477008, 2918, 0`. The full-bank aggregate is `1, 186051, 47796959, 138048582, 14932397, 17016, 0`, counting the root once.

On bridge 3:3 (target 4093), slices `[0,5000000)`, `[5000000,10000000)`, and `[10000000,14000000)` gave visits `1, 9279, 2056652, 3172376, 48265, 0, 0`; `1, 17786, 5915708, 12393562, 418189, 29, 0`; `1, 30913, 6313351, 15340201, 915764, 423, 0` respectively. Independent targets matched all completed traces and no terminal paths occurred. Bridge 3:3 is the last open bridge at this start, with coverage through 14 million indices. Published start counts and unrestricted length bounds are unchanged.

The 02:26 UTC pass completed bridge 3:3 (target 4093) at start 5440. Its final slices `[14000000,17000000)`, `[17000000,18000000)`, `[18000000,19000000)`, `[19000000,20334270)` gave `1, 20140, 3332607, 6122455, 202649, 66, 0`; `1, 9162, 2849126, 7295903, 465330, 620, 0`; `1, 4342, 770079, 876913, 9148, 0, 0`; `1, 1906, 3703348, 18899344, 2433587, 2915, 0` respectively. Independent checks matched targets and completion rows with zero terminal paths. Full-bank visits total `1, 93528, 24940871, 64100754, 4492932, 4053, 0`. This excludes start 5440 together with its previously verified first bridges. The published one-T5 frontier has ten starts. The overall interval is unchanged.

The 02:26 UTC pass also finished all first bridges at one-T5 start 2654 (offset 13099113). T3-first visits were `1, 34660, 4887784, 11498209, 1440123, 507, 0`; T5-first visits were `1, 857907, 3664932, 4785587, 576653, 579, 0`. Both traversals matched every independently reconstructed target and ended with zero terminal paths. The published frontier now has nine one-T5 starts, with no change to the unrestricted interval.

The 02:36 UTC pass excluded five more one-T5 starts. Each unmodified C999 replay used the regenerated, checksum-matched bank. An independent audit matched all 304 ordered bridge pairs per start, with zero terminal paths, and required the corresponding full root-completion row.

Start | Bank offset | Exact visit vector
---: | ---: | :---
2955 | 13476625 | `1, 463047, 3955653, 7084380, 1083819, 996, 0`
4002 | 16114525 | `1, 542212, 4751288, 9812314, 1558383, 1713, 0`
4231 | 16241308 | `1, 321722, 2969010, 6065135, 1207314, 1269, 0`
4239 | 16248884 | `1, 417403, 3283922, 6552002, 1090628, 985, 0`
4805 | 17047019 | `1, 491782, 4924805, 9696588, 1240587, 1214, 0`

The published one-T5 frontier now has four starts. This is not a new unrestricted length bound.

The 02:46 UTC pass excluded three more one-T5 starts, all on the regenerated checksum-matched bank. Each unmodified replay independently matched all 304 ordered targets, finished the root, and returned zero terminal paths.

Start | Bank offset | Exact visit vector
---: | ---: | :---
4889 | 17121791 | `1, 358059, 3012489, 6037522, 1113035, 1543, 0`
5029 | 17164602 | `1, 298723, 2127574, 4209841, 900139, 1744, 0`
5042 | 17170907 | `1, 405913, 3170589, 6813454, 1469104, 1745, 0`

At one-T5 start 5732, T5-first indices `[0,58)` directly completed with visits `1, 6096260, 42086805, 61136375, 3948615, 2018, 0` and independently matched targets. The independently checked swap of zero-based symbols 5 and 6 preserves the occupied root classes, pairs the legal T5 targets, and extends this coverage to 60 distinct first bridges. Bridge 5:58 was interrupted and is not credited directly. All T3-first cases at this one-T5 start are still open. The published one-T5 frontier now contains only start 5732; the two-T4 ledger reconciliation and overall length bounds are unchanged.

The 02:56 UTC pass advanced the final one-T5 start, 5732. Direct T5-first slices `[60,102)` and `[102,158)` completed with visits `1, 5650735, 38469208, 54505844, 3440677, 2048, 0` and `1, 5792429, 40123150, 57588486, 3712311, 2390, 0`. With the already checked `[0,58)` and the independently verified 5↔6 swap, this covers 158 distinct T5-first bridges. Direct T3-first `[5,8)` completed with visits `1, 42, 13093, 7725, 8, 0, 0`; swap closure covers four of the eight T3 keys, leaving representatives 3:0 and 3:2. All newly credited direct rows matched independent targets and had zero terminal paths. The overall length interval is unchanged.

The 03:06 UTC pass finished T5-first ranges `[158,225)` and `[225,296)` at one-T5 start 5732 with visits `1, 6968883, 47361226, 64924544, 3777494, 1893, 0` and `1, 5970505, 40446390, 55812964, 3312592, 1317, 0`. With the prior direct coverage and the checked swap for 58 and 59, all 296 T5-first keys are excluded. T3-first bridge 3:2 (target 866) also finished with `1, 36493, 13089918, 27287987, 1466069, 556, 0`, excluding its swap mate 3:4. Independent target order matched all new direct rows, and no terminal paths occurred. Only T3 representative 3:0 and its mate 3:1 remain in the one-T5 search. Unrestricted length bounds are unchanged.

The 03:16 UTC pass began the sliced replay of the last one-T5 representative at start 5732, T3 bridge 3:0 (target 864). The exact second-block slice `[0,5000000)` finished with visits `1, 17349, 5414385, 9201890, 373036, 29, 0`, with an independently matched target and zero terminal paths. The whole-bridge run and `[5000000,10000000)` timed out and are not credited. This covers the corresponding slice of its swap mate 3:1 as well, because relabeling the suffix changes neither second-block template spelling nor bank index. Overall length bounds are unchanged.

The 03:26 UTC pass completed second-block intervals `[5000000,7000000)`, `[7000000,8000000)`, `[9000000,11000000)`, and `[11000000,13000000)` for one-T5 start 5732, bridge 3:0 (target 864). Visits respectively were `1, 22301, 6930961, 15945553, 861611, 177, 0`; `1, 15246, 4571738, 10114566, 429537, 31, 0`; `1, 23765, 10140717, 24985061, 1406551, 591, 0`; `1, 28761, 7863606, 17912758, 958531, 80, 0`. All four slices had independently matched targets and zero terminal paths. The interrupted `[7000000,9000000)` run is not counted; exact coverage from all runs is `[0,8000000)` and `[9000000,13000000)`. The remaining gaps are `[8000000,9000000)` and `[13000000,20334270)`. This is not a new unrestricted length bound.

The 03:36 UTC pass completed slices `[8000000,9000000)`, `[14000000,15000000)`, and `[15000000,17000000)` at bridge 3:0 (target 864) of one-T5 start 5732. Exact visits respectively were `1, 24607, 7657316, 22007370, 2257022, 1320, 0`; `1, 16607, 4840716, 13051229, 882198, 459, 0`; `1, 30106, 7066552, 16618949, 1340088, 314, 0`, with independently matched targets and no terminal paths. Runs over `[13000000,15000000)` and `[13000000,14000000)` were interrupted and are not credited. Cumulative exact coverage is `[0,13000000)` and `[14000000,17000000)`. The gaps left are `[13000000,14000000)` and `[17000000,20334270)`; overall length bounds are unchanged.

The 03:46 UTC pass finished second-block slices `[13000000,13500000)`, `[13500000,14000000)`, and `[18000000,19000000)` at one-T5 start 5732, bridge 3:0 (target 864). Exact visits respectively were `1, 17714, 4367616, 13383302, 1946240, 2197, 0`; `1, 10854, 4456604, 15762362, 1747924, 1054, 0`; `1, 10531, 2753069, 3856750, 73397, 0, 0` with independently matched target and zero terminal paths. Cumulative coverage is `[0,17000000)` and `[18000000,19000000)`. The uncredited gaps remain `[17000000,18000000)` and `[19000000,20334270)`; no interrupted slice is counted. Overall length bounds are unchanged.

The 03:56 UTC pass completed second-block ranges `[17000000,17500000)`, `[17500000,18000000)`, `[19000000,19139041)`, `[19139042,19500000)`, and `[19500000,20334270)` at one-T5 start 5732, bridge 3:0 (target 864). Their visits were `1, 10728, 5880118, 26532980, 4587840, 6988, 0`; `1, 8999, 6161806, 23155691, 2273164, 1597, 0`; `1, 2267, 1415848, 2952287, 116972, 20, 0`; `1, 779, 233794, 321289, 6316, 0, 0`; `1, 1038, 403124, 465172, 3101, 0, 0` respectively. Independent target checks matched and no terminal paths occurred. Together with prior ranges, only the single second-block index `19139041` remains. The full `[19000000,19500000)` run was interrupted and is not credited. The overall length bounds are unchanged.

The 04:06 UTC pass completed the last second-block index `[19139041,19139042)` at start 5732, one-T5 bridge 3:0 (target 864), with visits `1, 1, 6262028, 40953040, 5400816, 3692, 0`. The target audit matched and the sole second block led to zero terminal paths. Combined with the previously checked complementary ranges, 3:0 and its verified swap mate 3:1 are excluded. This closes the published one-T5 U53 frontier: all 5,885 normalized starts have recorded exclusions for this branch. A standalone replay certificate and reconciliation of the separate two-T4 ledger are not asserted here. This is not a new unrestricted length bound.

For the standalone replay preparation, the regenerated 20,334,270-row bank passed the ordered-root census comparison again. The unmodified C999 runner in `53 census-bad` mode and `audit-w8d6-roots.py 53` agreed byte for byte on the ordered root rows and census summary (1,196,232 before reversal normalization; 5,885 normalized). The complete C++ census transcript SHA-256 is `6db62f3f8cd4c7a17aea51710ed5e3497b8aaaa8a68db0c985959d26807d6836`. This checks the start list, not an independent replay of all traversals.

The 04:16 UTC pass checked a memory-bounded version of the independent root audit. It counts resource profiles in one pass and emits normalized starts in bank order in a second, without keeping all 20,334,270 filtered rows in memory. The [streaming audit](audit-weight-eight-six-joins-roots.py) produced a transcript byte-for-byte identical to the original Python enumeration (SHA-256 `f1cd1aeb4a4d6ee40dffb76dce90d6cffbf6d26260c9060997adfb2ae68bb645`). A draft standalone replay also passed both C995 controls, the full census comparison, and a complete replay of normalized start 0 (bank offset 36775) in both join patterns. The one-T5 and two-T4 visit vectors were `1, 25601, 49489, 14278, 8, 0, 0` and `1, 2499, 10830, 6615, 80, 0, 0`, respectively. This tests the replay, not the entire scope.

The 04:26 UTC pass published the [standalone continuation replay](replay-weight-eight-six-joins-u53.py). A clean test without a supplied bank regenerated 32,766,921 raw rows, checked the filtered bank and both C995 controls, matched the independent ordered census, and replayed roots `[1,3)` without survivors in either pattern. Run `python3 continuation/replay-weight-eight-six-joins-u53.py --slice 1 3` from the repository root to repeat the test. Omit the slice for complete traversal, or use `--pattern` to select one join multiset. The clean test itself is not a full traversal.

The same pass replayed three first bridges directly in the two-T4 pattern at root 5732. All targets matched an independent permutation enumeration. Visitation vectors below count the root once per row and otherwise give the increments for that bridge.

| First bridge | Target | Visits | Mate under the checked 5↔6 swap |
| --- | ---: | --- | --- |
| 4:0 | 1680 | `1, 211602, 9548965, 26250814, 2464823, 1347, 0` | 4:1 |
| 4:2 | 1682 | `1, 25054, 982766, 1882128, 103112, 32, 0` | 4:4 |
| 4:3 | 1683 | `1, 0, 0, 0, 0, 0, 0` | 4:5 |

The earlier search excluded 4:0 in [the earlier checkpoint](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/3989ddb2c781eeabf73c19226ab830b2ab3568a7); this is a fresh whole-bridge confirmation. The direct 4:1 attempt timed out and is not credited separately. This adds replay evidence while leaving the historical two-T4 ledger reconciliation and unrestricted interval unchanged.

Four additional direct checks at this same two-T4 root also finished with independently matched target IDs. T3 3:3 (target 867) gave `1, 42, 1213, 1310, 2, 0, 0`, excluding its swap mate 3:5. The T3 pair 3:6 and 3:7 (targets 870 and 871) each gave `1, 0, 0, 0, 0, 0, 0` directly. T4 4:9 (target 1693) gave the same root-only vector, excluding its swap mate 4:11. All runs had zero terminals. In combination with the previously recorded exact split replays for 3:0 and 3:2 and their mates, every T3 first bridge at this two-T4 root now has a linked replay record in this checkpoint. The consolidated root totals remain unchanged pending the historical ledger audit.

The 04:36 UTC pass directly checked five more T4 first bridges at two-T4 root 5732. Each target ID matched the independent permutation enumeration and each completed without a terminal.

| First bridge | Target | Visits | Mate under the checked 5↔6 swap |
| --- | ---: | --- | --- |
| 4:8 | 1692 | `1, 24253, 863507, 1556263, 96482, 36, 0` | 4:10 |
| 4:28 | 1720 | `1, 13937, 454550, 641801, 17455, 2, 0` | 4:34 |
| 4:29 | 1721 | `1, 13328, 425000, 558684, 12899, 2, 0` | 4:35 |
| 4:36 | 1728 | `1, 0, 0, 0, 0, 0, 0` | 4:37 |
| 4:41 | 1737 | `1, 42, 1213, 583, 2, 0, 0` | 4:43 |

The short repeat of 4:6 was interrupted and is not counted. It and its mate 4:7 are the one remaining T4 pair without a fresh complete record linked in this checkpoint. Earlier results for [4:6](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/65c212c578590394b09a60499ba8712fb88b0376) and [4:7](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/49bfb5961695194ac1fb495ffd90b4d9541e99b3) are reported summaries of exact split sweeps.

The three published frontier snapshots [initial](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/2294dcf35d119064f845762d3e050b0490502a7c), [one two-T4 remaining](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/6816768dc6fddeccb3e20d7e64cedfe884f354c0), and [one-T5 cleared](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/d9788794e92c749d2c3158a1848bb8a9c2706ac7) lie on the same ancestry chain. Their sets are nested (two-T4/one-T5 counts: 41/57, 1/50, 1/0). Every row’s bank offset and spelling matched the independent ordered census. This checks the published ledger lineage, not the traversals underlying the initial snapshot.

The longer exact 04:36 replay of the last missing representative, T4 4:6 (target 1686), completed with visits `1, 123686, 5955062, 15475659, 1144717, 446, 0`. Its target matched independently and it produced no terminal paths. The verified swap supplies 4:7. The [26-pair ledger](weight-eight-six-joins-u53-5732-two-t4.tsv) records the join weight, representative key, mate key and seven visit counts (no header). Its SHA-256 is `55285591e48f7f13adee69beb1fd24051763d79bb38de7385f075b53acf5686b`. An independent permutation enumeration checked that the pairs cover every legal T3 and T4 first bridge exactly once. Summing each pair's traversal counts, with the common root counted once, gives `1, 4187656, 177907424, 576906974, 57353210, 41788, 0` as an orbit-weighted tally, not a single unsplit traversal. This reconciles two-T4 root 5732 and clears the published U53 frontier in both patterns. It does not recover the exact per-root logs behind the pre-checkpoint baseline, certify all roots independently, or remove 5,901 from the unrestricted range.

The [fresh per-root replay ledger](weight-eight-six-joins-u53-replayed-roots.tsv) begins with two-T4 roots `[0,174)` and one-T5 roots `[0,120)`. These offsets match the pinned ordered census. Every credited root has an exact start/done pair, nonnegative visit increments and zero terminals. The time-limited attempts were stopped at roots 174 and 120 respectively; those interrupted roots are not in this ledger. This is independent replay provenance for a subset of the historical baseline, not a second full proof.

Bank used for this checkpoint: 20,334,270 eligible words; SHA-256 `136d5e8bf0bb32a91e5dd2fab0470c3d39581bb344120eb0ab4eccb5298d7b16`. Frontier snapshot from the two-T4 audit at 18:07 UTC and the one-T5 audit at 00:07 UTC. No shorter word was found in the completed searches. The unrestricted range remains **5,901–5,905**.

## Fresh independent baseline replay — December 22

The earlier frontier is a historical checkpoint, not the complement of this new replay ledger. A clean filtered-bank regeneration and pinned C++ census verified the original bank and root ordering. The memory-only C999 engine replayed two-T4 roots [174,700) with a two-second root cap. The shard auditor credited 508 exact completed roots; 18 capped roots were not credited. The [fresh per-root ledger](weight-eight-six-joins-u53-replayed-roots.tsv) now contains 682 two-T4 and 120 one-T5 exact root rows (802 of 11,770); the historical frontier remains empty, but fresh independent replay is incomplete. The unrestricted bounds are unchanged.

Fresh replay 1606 UTC, Dec. 22: two-t4 [700,1700), 973 exact completes; 27 capped roots excluded from this ledger. The exact-only ledger now contains 1655 two-T4 and 120 one-T5 roots (1775 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1616 UTC, Dec. 22: two-t4 [1700,2700), 974 exact completes; 26 caps excluded. The exact-only ledger now contains 2629 two-T4 and 120 one-T5 roots (2749 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1626 UTC, Dec. 22: two-t4 [2700,3700), 978 exact completes; 22 caps excluded. The exact-only ledger now contains 3607 two-T4 and 120 one-T5 roots (3727 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1636 UTC, Dec. 22: two-t4 [3700,4700), 978 exact completes; 22 caps excluded. The exact-only ledger now contains 4585 two-T4 and 120 one-T5 roots (4705 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1646 UTC, Dec. 22: two-t4 [4700,5885), 1151 exact completes; 34 caps excluded. The exact-only ledger now contains 5736 two-T4 and 120 one-T5 roots (5856 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1656 UTC, Dec. 22: one-t5 [120,1120), 953 exact completes; 47 capped. The exact-only ledger now contains 5736 two-T4 and 1073 one-T5 roots (6809 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1706 UTC, Dec. 22: one-t5 [1120,2120), 963 exact completes; 37 capped. The exact-only ledger now contains 5736 two-T4 and 2036 one-T5 roots (7772 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1716 UTC, Dec. 22: one-t5 [2120,3120), 973 exact completes; 27 capped. The exact-only ledger now contains 5736 two-T4 and 3009 one-T5 roots (8745 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1726 UTC, Dec. 22: one-t5 [3120,4120), 977 exact completes; 23 capped. The exact-only ledger now contains 5736 two-T4 and 3986 one-T5 roots (9722 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1736 UTC, Dec. 22: one-t5 [4120,5120), 973 exact completes; 27 capped. The exact-only ledger now contains 5736 two-T4 and 4959 one-T5 roots (10695 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1746 UTC, Dec. 22: one-t5 [5120,5885), 730 exact completes; 35 capped. The exact-only ledger now contains 5736 two-T4 and 5689 one-T5 roots (11425 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1756 UTC, Dec. 22: two-t4 [174,1684), 45 selected missing roots, 38 processed; 19 exact completes and 19 capped; other seven uncredited. The exact-only ledger now contains 5755 two-T4 and 5689 one-T5 roots (11444 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1806 UTC, Dec. 22: two-t4 [1567,3120), 45 selected missing roots; 39 processed, 20 exact, 19 capped; six uncredited. The exact-only ledger now contains 5775 two-T4 and 5689 one-T5 roots (11464 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1816 UTC, Dec. 22: two-t4 [2962,5030), 45 selected missing roots; 39 processed, 21 exact, 18 capped; six uncredited. The exact-only ledger now contains 5796 two-T4 and 5689 one-T5 roots (11485 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1826 UTC, Dec. 22: two-t4 [4805,5864), 33 selected, all 33 processed, 18 exact, 15 capped and uncredited; completes first 8-second retry pass for two-T4. Next select one-T5 missing roots from ordinal 0.. The exact-only ledger now contains 5814 two-T4 and 5689 one-T5 roots (11503 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1836 UTC, Dec. 22: one-t5 [120,1047), 45 selected, 33 processed, 18 exact, 15 capped and uncredited; 12 not processed; next ordinal 749.. The exact-only ledger now contains 5814 two-T4 and 5707 one-T5 roots (11521 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1846 UTC, Dec. 22: one-t5 [749,2040), 45 selected, 35 processed, 20 exact, 15 capped and uncredited; 10 unprocessed; next ordinal 1683.. The exact-only ledger now contains 5814 two-T4 and 5727 one-T5 roots (11541 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1856 UTC, Dec. 22: one-t5 [1683,3210), 45 selected, 30 processed, 14 exact, 16 capped and uncredited; 15 unprocessed; next ordinal 2654.. The exact-only ledger now contains 5814 two-T4 and 5741 one-T5 roots (11555 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1906 UTC, Dec. 22: one-t5 [2654,4414), 45 selected, 31 processed, 14 exact, 17 capped and uncredited; 14 unprocessed; next ordinal 3939.. The exact-only ledger now contains 5814 two-T4 and 5755 one-T5 roots (11569 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1916 UTC, Dec. 22: one-t5 [3939,5440), 45 selected, 27 processed, 7 exact, 20 capped and uncredited; 18 unprocessed; next ordinal 5024. The exact-only ledger now contains 5814 two-T4 and 5762 one-T5 roots (11576 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1926 UTC, Dec. 22: one-t5 [5024,5884), 40 selected, 27 processed, 9 exact, 18 capped and uncredited; 13 unprocessed; next ordinal 5648.. The exact-only ledger now contains 5814 two-T4 and 5771 one-T5 roots (11585 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1936 UTC, Dec. 22: one-t5 [5648,5884), 13 selected, all 13 processed, 2 exact, 11 capped and uncredited; first 8-second retry sweep complete for both patterns. The exact-only ledger now contains 5814 two-T4 and 5773 one-T5 roots (11587 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1946 UTC, Dec. 22: two-t4 [186,1626), 20 selected at 20 seconds per root, 11 processed, 4 exact, 7 capped and uncredited; 9 unprocessed; next ordinal 749. The exact-only ledger now contains 5818 two-T4 and 5773 one-T5 roots (11591 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1956 UTC, Dec. 22: two-t4 [749,2147), 20 selected at 20 seconds per root, 11 processed, 4 exact, 7 capped and uncredited; 9 unprocessed; next ordinal 1683. The exact-only ledger now contains 5822 two-T4 and 5773 one-T5 roots (11595 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2006 UTC, Dec. 22: two-t4 [1683,3121), 20 selected at 20 seconds per root, 11 processed, 3 exact, 8 capped and uncredited; 9 unprocessed; next ordinal 2429. The exact-only ledger now contains 5825 two-T4 and 5773 one-T5 roots (11598 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2016 UTC, Dec. 22: two-t4 [2429,4369), 20 selected at 20 seconds per root, 11 processed, 3 exact, 8 capped and uncredited; 9 unprocessed; next ordinal 3388. The exact-only ledger now contains 5828 two-T4 and 5773 one-T5 roots (11601 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2026 UTC, Dec. 22: two-t4 [3388,5207), 20 selected at 20 seconds per root, 11 processed, 2 exact, 9 capped and uncredited; 9 unprocessed; next ordinal 4609. The exact-only ledger now contains 5830 two-T4 and 5773 one-T5 roots (11603 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2036 UTC, Dec. 22: two-t4 [4609,5814), 16 selected at 20 seconds per root, 11 processed, 3 exact, 8 capped and uncredited; 5 unprocessed; next ordinal 5440. The exact-only ledger now contains 5833 two-T4 and 5773 one-T5 roots (11606 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2046 UTC, Dec. 22: two-t4 [5440,5814), 5 selected at 20 seconds per root, all 5 processed, 2 exact, 3 capped and uncredited; second retry sweep complete for two-T4. The exact-only ledger now contains 5835 two-T4 and 5773 one-T5 roots (11608 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2056 UTC, Dec. 22: one-t5 [120,1011), 20 selected at 20 seconds per root, 12 processed, 6 exact, 6 capped and uncredited; 8 unprocessed; next ordinal 717. The exact-only ledger now contains 5835 two-T4 and 5779 one-T5 roots (11614 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2106 UTC, Dec. 22: one-t5 [717,1754), 20 selected at 20 seconds per root, 11 processed, 4 exact, 7 capped and uncredited; 9 unprocessed; next ordinal 1177. The exact-only ledger now contains 5835 two-T4 and 5783 one-T5 roots (11618 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2116 UTC, Dec. 22: one-t5 [1177,2342), 20 selected at 20 seconds per root, 12 processed, 4 exact, 8 capped and uncredited; 8 unprocessed; next ordinal 1915. The exact-only ledger now contains 5835 two-T4 and 5787 one-T5 roots (11622 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2126 UTC, Dec. 22: one-t5 [1915,3120), 20 selected at 20 seconds per root, 13 processed, 6 exact, 7 capped and uncredited; 7 unprocessed; next ordinal 2728. The exact-only ledger now contains 5835 two-T4 and 5793 one-T5 roots (11628 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2136 UTC, Dec. 22: one-t5 [2728,4184), 20 selected at 20 seconds per root, 12 processed, 5 exact, 7 capped and uncredited; 8 unprocessed; next ordinal 3388. The exact-only ledger now contains 5835 two-T4 and 5798 one-T5 roots (11633 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2146 UTC, Dec. 22: one-t5 [3388,4574), 20 selected at 20 seconds per root, 13 processed, 5 exact, 8 capped and uncredited; 7 unprocessed; next ordinal 4368. The exact-only ledger now contains 5835 two-T4 and 5803 one-T5 roots (11638 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2156 UTC, Dec. 22: one-t5 [4368,5333), 20 selected at 20 seconds per root, 15 processed, 7 exact, 8 capped and uncredited; 5 unprocessed; next ordinal 5125. The exact-only ledger now contains 5835 two-T4 and 5810 one-T5 roots (11645 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2206 UTC, Dec. 22: one-t5 [5125,5812), 20 selected at 20 seconds per root, 17 processed, 10 exact, 7 capped and uncredited; 3 unprocessed; next ordinal 5732. The exact-only ledger now contains 5835 two-T4 and 5820 one-T5 roots (11655 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2216 UTC, Dec. 22: one-t5 [5732,5884), 7 selected at 20 seconds per root, all 7 processed, 6 exact, 1 capped and uncredited; second retry sweep complete for both patterns. The exact-only ledger now contains 5835 two-T4 and 5826 one-T5 roots (11661 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2226 UTC, Dec. 22: two-t4 [319,320), all 52 first bridges independently audited, including key 3:4 at 75s; split vector exactly matches direct 95s-root replay. Adapted the existing U54 patch chain by replacing final guard U==54 with U==53, and adjusted census hash, q rotation/class geometry, bank length and counts in the U53 auditors. See continuation/weight-eight-six-joins-u53-319-two-t4-first-coverage.tsv. The exact-only ledger now contains 5836 two-T4 and 5826 one-T5 roots (11662 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2236 UTC, Dec. 22: two-t4 [340,695), Four selected starts were processed at the new 95-second direct retry cap. Three exact exclusions (340, 451, 694), one capped (359, remains open and uncredited); next two-T4 ordinal 695.. The exact-only ledger now contains 5839 two-T4 and 5826 one-T5 roots (11665 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2246 UTC, Dec. 22: two-t4 [717,1011), Four selected starts processed at the 95-second direct retry cap. Three exact rechecks (717, 734, 1010), one capped (749, remains open and uncredited); next two-T4 ordinal 1011.. The exact-only ledger now contains 5842 two-T4 and 5826 one-T5 roots (11668 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2256 UTC, Dec. 22: two-t4 [1070,1430), Four selected roots all completed exactly at the 95-second cap: 1070, 1086, 1417, 1429. No caps; next two-T4 ordinal 1430.. The exact-only ledger now contains 5846 two-T4 and 5826 one-T5 roots (11672 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2306 UTC, Dec. 22: two-t4 [1671,1825), Three of four selected roots processed at 95s per root and 245s overall. Exact rechecks 1671 and 1683; 1753 capped and uncredited; 1824 interrupted and uncredited. Next two-T4 ordinal 1824.. The exact-only ledger now contains 5848 two-T4 and 5826 one-T5 roots (11674 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2316 UTC, Dec. 22: two-t4 [1824,2117), Two of four selected roots processed at 95s per root and 245s overall. Exact recheck 1914; 1824 capped and uncredited; 1915 and 2116 not fully processed and uncredited. Next two-T4 ordinal 1915.. The exact-only ledger now contains 5849 two-T4 and 5826 one-T5 roots (11675 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2326 UTC, Dec. 22: two-t4 [1915,2342), Three of four roots processed at 95s per root and 245s overall. Exact rechecks 2116 and 2146; 1915 capped and uncredited; 2341 interrupted and uncredited. Next two-T4 ordinal 2341.. The exact-only ledger now contains 5851 two-T4 and 5826 one-T5 roots (11677 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2336 UTC, Dec. 22: two-t4 [2341,2670), Four roots completed exactly at the 95s direct cap: 2341, 2429, 2654, 2669; no caps. Next two-T4 ordinal 2670.. The exact-only ledger now contains 5855 two-T4 and 5826 one-T5 roots (11681 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2346 UTC, Dec. 22: two-t4 [2962,3121), Three of four selected roots processed at 95s per root and 245s overall. Exact rechecks 2962, 2972, 3081; no per-root caps, 3120 interrupted and uncredited. Next two-T4 ordinal 3120.. The exact-only ledger now contains 5858 two-T4 and 5826 one-T5 roots (11684 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0006 UTC, Dec. 22: two-t4 [3388,4003), Dec. 23, 00:06 UTC: all four roots completed exactly at 95s direct cap (3388,3633,3753,4002), no caps. Next two-T4 ordinal 4003.. The exact-only ledger now contains 5862 two-T4 and 5826 one-T5 roots (11688 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0016 UTC, Dec. 23: two-t4 [4033,4415), All four roots completed exactly at 95s direct cap (4033,4239,4244,4414); no caps. Next two-T4 ordinal 4415. The exact-only ledger now contains 5866 two-T4 and 5826 one-T5 roots (11692 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0026 UTC, Dec. 23: two-t4 [4475,5043), All four roots processed at 95s direct cap; exact 4805,4889,5042, capped 4475 (uncredited). Next two-T4 ordinal 5043. The exact-only ledger now contains 5869 two-T4 and 5826 one-T5 roots (11695 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0036 UTC, Dec. 23: two-t4 [5125,5208), Three of four selected roots processed at 95s per root and 245s overall. Exact rechecks 5125,5206; 5201 capped; 5207 interrupted and uncredited. Next two-T4 ordinal 5207. The exact-only ledger now contains 5871 two-T4 and 5826 one-T5 roots (11697 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0046 UTC, Dec. 23: two-t4 [5207,5732), Two of four selected roots processed at 95s per root and 245s overall. Exact recheck 5439, 5207 capped; 5440 and 5731 unprocessed. Next two-T4 ordinal 5440. The exact-only ledger now contains 5872 two-T4 and 5826 one-T5 roots (11698 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0106 UTC, Dec. 23: one-t5 [120,320), First one-T5 direct retry at 95s cap: root 120 exact, 319 interrupted. The last unattempted two-T4 direct retry 5732 was interrupted without an exact result; reserve it for a split. Next one-T5 ordinal 319. The exact-only ledger now contains 5872 two-T4 and 5827 one-T5 roots (11699 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0116 UTC, Dec. 23: one-t5 [319,452), Two of four roots processed at 95s/root and 245s overall: exact 319, capped 340; 359 and 451 unprocessed. Next one-T5 ordinal 359. The exact-only ledger now contains 5872 two-T4 and 5828 one-T5 roots (11700 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0126 UTC, Dec. 23: one-t5 [359,718), Three of four selected starts processed at 95s/root and 245s overall: exact 451,694; capped 359; 717 interrupted and uncredited. Next one-T5 ordinal 717. The exact-only ledger now contains 5872 two-T4 and 5830 one-T5 roots (11702 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0136 UTC, Dec. 23: one-t5 [717,847), Two of four roots processed at 95s/root and 245s overall: exact 717; capped 734; 749 and 846 unprocessed. Next one-T5 ordinal 749. The exact-only ledger now contains 5872 two-T4 and 5831 one-T5 roots (11703 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0146 UTC, Dec. 23: one-t5 [749,1071), Three of four roots processed at 95s/root and 245s overall: exact 846,1010; capped 749; 1070 interrupted. Next one-T5 ordinal 1070. The exact-only ledger now contains 5872 two-T4 and 5833 one-T5 roots (11705 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0206 UTC, Dec. 23: one-t5 [1417,1672), All four roots completed exactly at 95s direct cap: 1417,1429,1655,1671; no caps. Next one-T5 ordinal 1672. The exact-only ledger now contains 5872 two-T4 and 5837 one-T5 roots (11709 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0226 UTC, Dec. 23: one-t5 [1824,2117), Two roots processed at 95s/root and 245s overall: exact 1914; capped 1824; 1915 and 2116 unprocessed. Next one-T5 ordinal 1915. The exact-only ledger now contains 5872 two-T4 and 5838 one-T5 roots (11710 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0246 UTC, Dec. 23: one-t5 [2146,2655), Two of four selected roots processed: exact 2146; capped 2341; 2429 and 2654 unprocessed. Next one-T5 ordinal 2429. The exact-only ledger now contains 5872 two-T4 and 5839 one-T5 roots (11711 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0256 UTC, Dec. 23: one-t5 [2429,2956), All four roots completed exactly at 95s direct cap: 2429,2654,2669,2955. No caps. Next one-T5 ordinal 2956. The exact-only ledger now contains 5872 two-T4 and 5843 one-T5 roots (11715 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0306 UTC, Dec. 23: one-t5 [2962,3121), Three roots processed at 95s/root and 245s overall: exact 2962,3081; capped 2972; 3120 interrupted. Next one-T5 ordinal 3120. The exact-only ledger now contains 5872 two-T4 and 5845 one-T5 roots (11717 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0316 UTC, Dec. 23: one-t5 [3120,3389), Three roots processed at 95s/root and 245s overall: exact 3209; capped 3120,3210; 3388 interrupted. Next one-T5 ordinal 3388. The exact-only ledger now contains 5872 two-T4 and 5846 one-T5 roots (11718 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0326 UTC, Dec. 23: one-t5 [3388,4003), All four roots exact at 95s direct cap: 3388,3633,3753,4002; no caps. Next one-T5 ordinal 4003. The exact-only ledger now contains 5872 two-T4 and 5850 one-T5 roots (11722 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0336 UTC, Dec. 23: one-t5 [4033,4245), All four selected roots exact at 95s direct cap: 4033,4231,4239,4244; no caps. Next one-T5 ordinal 4245. The exact-only ledger now contains 5872 two-T4 and 5854 one-T5 roots (11726 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0346 UTC, Dec. 23: one-t5 [4368,4806), Two of four roots processed: exact 4368, capped 4414; 4475 and 4805 not fully processed. Next one-T5 ordinal 4475. The exact-only ledger now contains 5872 two-T4 and 5855 one-T5 roots (11727 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0356 UTC, Dec. 23: one-t5 [4475,5030), All four roots processed: exact 4805,4889,5029; capped 4475. Next one-T5 ordinal 5030. The exact-only ledger now contains 5872 two-T4 and 5858 one-T5 roots (11730 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0406 UTC, Dec. 23: one-t5 [5042,5202), Three roots processed: exact 5042,5048; capped 5125; 5201 interrupted. Next one-T5 ordinal 5201. The exact-only ledger now contains 5872 two-T4 and 5860 one-T5 roots (11732 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0416 UTC, Dec. 23: one-t5 [5201,5440), Two roots processed: exact 5206, capped 5201; 5207 and 5439 unprocessed. Next one-T5 ordinal 5207. The exact-only ledger now contains 5872 two-T4 and 5861 one-T5 roots (11733 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0426 UTC, Dec. 23: one-t5 [5207,5732), Two roots processed: exact 5439, capped 5207; 5440 and 5731 unprocessed. Next one-T5 ordinal 5440. The exact-only ledger now contains 5872 two-T4 and 5862 one-T5 roots (11734 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0446 UTC, Dec. 23: last one-T5 direct root 5732 capped at 165 seconds, remaining direct sweep complete. Two-T4 root 359 split by first bridge: 50 of 52 keys exactly audited at 8s/key (3:2 and 3:3 capped). See `continuation/weight-eight-six-joins-u53-359-two-t4-first-coverage.tsv`. No full-root credit yet. Ledger unchanged: 5872 two-T4 and 5862 one-T5, 11734 of 11770. Unrestricted bounds unchanged.

Fresh replay 0456 UTC, Dec. 23: two-t4 [359,360), All 52 first-bridge keys audited for root 359; final two keys 3:2 and 3:3 completed at 75s/key. Exact accumulated vector has terminal 0, full coverage checked before aggregation. Next two-T4 root 749. The exact-only ledger now contains 5873 two-T4 and 5862 one-T5 roots (11735 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0506 UTC, Dec. 23: two-T4 root 749 split by first bridge: 49 of 52 keys exactly audited at 8s/key; 3:2, 3:3, 3:4 capped. See `continuation/weight-eight-six-joins-u53-749-two-t4-first-coverage.tsv`. No full-root credit yet; ledger unchanged at 11,735 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0511 UTC, Dec. 23: two-t4 [749,750), All 52 first-bridge keys audited for root 749; final three keys 3:2,3:3,3:4 completed at 65s/key. Terminal 0 and exact full coverage aggregated. Next two-T4 root 1753. The exact-only ledger now contains 5874 two-T4 and 5862 one-T5 roots (11736 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0516 UTC, Dec. 23: two-T4 root 1753 split by first bridge: 48 of 52 keys exactly audited at 8s/key; 3:2, 3:3, 4:8, 4:26 capped. See `continuation/weight-eight-six-joins-u53-1753-two-t4-first-coverage.tsv`. No full-root credit yet; ledger unchanged at 11,736 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0520 UTC, Dec. 23: two-t4 [1753,1754), All 52 first-bridge keys audited for root 1753; final four keys 3:2,3:3,4:8,4:26 completed at 55s/key. Terminal 0 and exact full coverage aggregated. Next two-T4 root 1824. The exact-only ledger now contains 5875 two-T4 and 5862 one-T5 roots (11737 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0526 UTC, Dec. 23: two-T4 root 1824 split by first bridge: 43 of 52 keys exactly audited at 8s/key; missing 3:2, 3:3, 3:4, 4:8, 4:12, 4:26, 4:32, 4:33, 4:34. See `continuation/weight-eight-six-joins-u53-1824-two-t4-first-coverage.tsv`. No full-root credit yet; ledger unchanged at 11,737 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0530 UTC, Dec. 23: root 1824, two-T4, 4 more first-bridge keys exactly audited at 55s/key, total 47/52. Remaining 3:2, 4:26, 4:32, 4:33, 4:34. One key capped, four incomplete; no full-root credit yet. Ledger 11,737/11,770 and unrestricted bounds unchanged.

Fresh replay 0536 UTC, Dec. 23: root 1824, two-T4, four further first-bridge keys exactly audited at 75s/key, total 51/52; 3:2 capped. No full-root credit yet. Ledger 11,737/11,770 and unrestricted bounds unchanged.

Fresh replay 0541 UTC, Dec. 23: two-t4 [1824,1825), All 52 first-bridge keys audited, last key 3:2 at 145s cap; terminal zero and full partition aggregated. The exact-only ledger now contains 5876 two-T4 and 5862 one-T5 roots (11738 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0546 UTC, Dec. 23: two-T4 root 1915 split by first bridge: 21 of 52 keys exactly audited at 8s/key; 11 capped, 20 incomplete. Missing 3:2, 3:3, 3:4, 4:0, 4:1, 4:6, 4:7, 4:8, 4:10, 4:12, 4:18, 4:24, 4:25, 4:26, 4:27, 4:28, 4:29, 4:30, 4:31, 4:32, 4:33, 4:34, 4:35, 4:36, 4:37, 4:38, 4:39, 4:40, 4:41, 4:42, 4:43. See `continuation/weight-eight-six-joins-u53-1915-two-t4-first-coverage.tsv`. No full-root credit yet; ledger unchanged at 11,738 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0551 UTC, Dec. 23: root 1915, two-T4, completed initial 8s/key sweep; 14 additional keys exactly audited, total 35/52. Remaining 3:2, 3:3, 3:4, 4:0, 4:1, 4:6, 4:7, 4:8, 4:10, 4:12, 4:18, 4:24, 4:25, 4:32, 4:33, 4:38, 4:39. All remaining keys capped. No full-root credit yet. Ledger 11,738/11,770 and unrestricted bounds unchanged.

Fresh replay 0556 UTC, Dec. 23: root 1915, two-T4, nine further first-bridge keys exactly audited at 55s/key, total 44/52; remaining 3:2, 3:3, 3:4, 4:25, 4:32, 4:33, 4:38, 4:39 incomplete. No full-root credit yet. Ledger 11,738/11,770 and unrestricted bounds unchanged.

Fresh replay 0602 UTC, Dec. 23: root 1915, two-T4, five further first-bridge keys exactly audited at 55s/key, total 49/52; remaining 3:2, 3:3, 3:4 (one capped, two incomplete). No full-root credit yet. Ledger 11,738/11,770 and unrestricted bounds unchanged.

Fresh replay 0606 UTC, Dec. 23: root 1915, two-T4, two further first-bridge keys exactly audited at 145s/key, total 51/52; 3:2 incomplete at overall 175s cap. No full-root credit yet. Ledger 11,738/11,770 and unrestricted bounds unchanged.

Fresh replay 0612 UTC, Dec. 23: two-t4 [1915,1916), All 52 first-bridge keys audited, last key 3:2 at 165s cap; terminal zero and full partition aggregated. The exact-only ledger now contains 5877 two-T4 and 5862 one-T5 roots (11739 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0616 UTC, Dec. 23: two-T4 root 3120 split by first bridge: 43 of 52 keys exactly audited at 8s/key; nine capped. Missing 3:2, 3:3, 3:4, 4:6, 4:7, 4:32, 4:33, 4:38, 4:39. See `continuation/weight-eight-six-joins-u53-3120-two-t4-first-coverage.tsv`. No full-root credit yet; ledger unchanged at 11,739 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0621 UTC, Dec. 23: root 3120, two-T4, seven further first-bridge keys exactly audited at 55s/key, total 50/52; remaining 3:2, 3:3 (one capped, one incomplete). No full-root credit yet. Ledger 11,739/11,770 and unrestricted bounds unchanged.

Fresh replay 0626 UTC, Dec. 23: two-t4 [3120,3121), All 52 first-bridge keys audited, final 3:3 and 3:2 completed at 145s cap; terminal zero and full partition aggregated. The exact-only ledger now contains 5878 two-T4 and 5862 one-T5 roots (11740 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0636 UTC, Dec. 23: two-T4 root 3210 split by first bridge: 43 of 52 keys exactly audited at 8s/key; nine capped. Missing 3:2, 3:3, 4:2, 4:3, 4:12, 4:20, 4:26, 4:28, 4:32. See `continuation/weight-eight-six-joins-u53-3210-two-t4-first-coverage.tsv`. No full-root credit yet; ledger unchanged at 11,740 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0641 UTC, Dec. 23: root 3210, two-T4, eight further first-bridge keys exactly audited at 55s/key, total 51/52; remaining 3:2 incomplete. No full-root credit yet. Ledger 11,740/11,770 and unrestricted bounds unchanged.

Fresh replay 0646 UTC, Dec. 23: two-t4 [3210,3211), All 52 first-bridge keys audited, final 3:2 completed at 165s cap; terminal zero and full partition aggregated. The exact-only ledger now contains 5879 two-T4 and 5862 one-T5 roots (11741 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0650 UTC, Dec. 23: two-T4 root 4475 split by first bridge: 47 of 52 keys exactly audited at 8s/key; five capped. Missing 3:2, 3:3, 4:2, 4:6, 4:26. See `continuation/weight-eight-six-joins-u53-4475-two-t4-first-coverage.tsv`. No full-root credit yet; ledger unchanged at 11,741 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0656 UTC, Dec. 23: two-t4 [4475,4476), All 52 first-bridge keys audited, final five completed at 55s cap; terminal zero and full partition aggregated. The exact-only ledger now contains 5880 two-T4 and 5862 one-T5 roots (11742 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0701 UTC, Dec. 23: two-T4 root 5201 split by first bridge: 49 of 52 keys exactly audited at 8s/key; three capped. Missing 3:2, 3:3, 4:4. See `continuation/weight-eight-six-joins-u53-5201-two-t4-first-coverage.tsv`. No full-root credit yet; ledger unchanged at 11,742 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0706 UTC, Dec. 23: root 5201, two-T4, two further first-bridge keys exactly audited at 145s/key, total 51/52; 3:2 incomplete at overall 175s cap. No full-root credit yet. Ledger 11,742/11,770 and unrestricted bounds unchanged.

Fresh replay 0713 UTC, Dec. 23: two-t4 [5201,5202), All 52 first-bridge keys audited, final 3:2 completed at 145s cap; terminal zero and full partition aggregated. The exact-only ledger now contains 5881 two-T4 and 5862 one-T5 roots (11743 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0716 UTC, Dec. 23: two-T4 root 5207 split by first bridge: 15 of 52 keys exactly audited at 8s/key; 11 capped and 26 incomplete. Missing 3:0, 3:2, 3:3, 4:2, 4:3, 4:8, 4:9, 4:12, 4:13, 4:14, 4:15, 4:18, 4:19, 4:20, 4:21, 4:22, 4:23, 4:24, 4:25, 4:26, 4:27, 4:28, 4:29, 4:30, 4:31, 4:32, 4:33, 4:34, 4:35, 4:36, 4:37, 4:38, 4:39, 4:40, 4:41, 4:42, 4:43. See `continuation/weight-eight-six-joins-u53-5207-two-t4-first-coverage.tsv`. No full-root credit yet; ledger unchanged at 11,743 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0721 UTC, Dec. 23: root 5207, two-T4, completed initial 8s/key sweep; 23 additional keys exactly audited, total 38/52. Remaining 3:0, 3:2, 3:3, 4:2, 4:3, 4:8, 4:9, 4:12, 4:13, 4:14, 4:15, 4:20, 4:21, 4:24. All remaining keys capped. No full-root credit yet; ledger unchanged at 11,743 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0726 UTC, Dec. 23: root 5207, two-T4, three further first-bridge keys exactly audited at 55s/key, total 41/52; remaining 3:0, 3:2, 3:3, 4:2, 4:12, 4:13, 4:14, 4:15, 4:20, 4:21, 4:24 (one capped, ten incomplete). No full-root credit yet. Ledger 11,743/11,770 and unrestricted bounds unchanged.

Fresh replay 0736 UTC, Dec. 23: root 5207, two-T4, three further first-bridge keys exactly audited at 55s/key, total 44/52; remaining 3:0, 3:2, 3:3, 4:2, 4:14, 4:20, 4:21, 4:24 (one capped, seven incomplete). No full-root credit yet. Ledger 11,743/11,770 and unrestricted bounds unchanged.

Fresh replay 0742 UTC, Dec. 23: root 5207, two-T4, four further first-bridge keys exactly audited at 55s/key, total 48/52; remaining 3:2, 3:3, 4:2, 4:14 incomplete. No full-root credit yet. Ledger 11,743/11,770 and unrestricted bounds unchanged.

Fresh replay 0746 UTC, Dec. 23: root 5207, two-T4, two further first-bridge keys exactly audited at 145s/key, total 50/52; remaining 3:2, 3:3 incomplete. No full-root credit yet. Ledger 11,743/11,770 and unrestricted bounds unchanged.

Fresh replay 0751 UTC, Dec. 23: root 5207, two-T4, one further first-bridge key exactly audited at 145s/key, total 51/52; remaining 3:2 incomplete. No full-root credit yet. Ledger 11,743/11,770 and unrestricted bounds unchanged.

Fresh replay 0802 UTC, Dec. 23: root 5207, two-T4, key 3:2 did not finish at the whole-key budget. The new `audit-u53-second-series.py` was adapted to U53's pinned census and verified on root 0, key 3:2: two disjoint slices aggregated to the direct vector (1,154,1031,1124,24,0,0). At root 5207, 34 of 41 contiguous second-offset slices covering [0,17000000) are exact with terminal zero; see `continuation/weight-eight-six-joins-u53-5207-two-t4-3-2-second-coverage.tsv`. Seven slices covering [17000000,20334270) remain. No full-key/root credit; ledger 11,743/11,770; unrestricted bounds unchanged.

Fresh replay 0806 UTC, Dec. 23: two-t4 [5207,5208), All 41 second-offset slices for final key 3:2 exactly audited, then all 52 first-bridge keys aggregated; terminal zero. The exact-only ledger now contains 5882 two-T4 and 5862 one-T5 roots (11744 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 0811 UTC, Dec. 23: two-T4 root 5440 split by first bridge: 29 of 52 keys exactly audited at 8s/key; 13 capped, 10 incomplete. Missing 3:2, 3:3, 3:4, 3:6, 4:8, 4:9, 4:12, 4:13, 4:22, 4:26, 4:27, 4:32, 4:33, 4:34, 4:35, 4:36, 4:37, 4:38, 4:39, 4:40, 4:41, 4:42, 4:43. See `continuation/weight-eight-six-joins-u53-5440-two-t4-first-coverage.tsv`. No full-root credit yet; ledger unchanged at 11,744 of 11,770. Unrestricted bounds unchanged.

Fresh replay 0816 UTC, Dec. 23: root 5440, two-T4, eight further first-bridge keys exactly audited at 8s/key, total 37/52; remaining 3:2, 3:3, 3:4, 3:6, 4:8, 4:9, 4:12, 4:13, 4:22, 4:26, 4:27, 4:32, 4:33, 4:34, 4:35 capped. No full-root credit yet. Ledger 11,744/11,770 and unrestricted bounds unchanged.

Fresh replay 0820 UTC, Dec. 23: root 5440, two-T4, two further first-bridge keys exactly audited at 55s/key, total 39/52; remaining 3:2, 3:3, 3:4, 3:6, 4:12, 4:13, 4:22, 4:26, 4:27, 4:32, 4:33, 4:34, 4:35 unresolved. No full-root credit yet. Ledger 11,744/11,770 and unrestricted bounds unchanged.

Fresh replay 0822 UTC, Dec. 23: root 5440, two-T4, two further first-bridge keys exactly audited at 55s/key, total 41/52; remaining 3:2, 3:3, 3:4, 3:6, 4:12, 4:26, 4:27, 4:32, 4:33, 4:34, 4:35 unresolved. No full-root credit yet. Ledger 11,744/11,770 and unrestricted bounds unchanged.

Fresh replay 0826 UTC, Dec. 23: root 5440, two-T4, one further first-bridge key exactly audited at 55s/key, total 42/52; remaining 3:2, 3:3, 3:4, 3:6, 4:12, 4:26, 4:32, 4:33, 4:34, 4:35 unresolved. No full-root credit yet. Ledger 11,744/11,770 and unrestricted bounds unchanged.

Fresh replay 0831 UTC, Dec. 23: root 5440, two-T4, three further first-bridge keys exactly audited at 55s/key, total 45/52; remaining 3:2, 3:3, 3:4, 4:12, 4:26, 4:32, 4:34 unresolved. No full-root credit yet. Ledger 11,744/11,770 and unrestricted bounds unchanged.

Fresh replay 0836 UTC, Dec. 23: root 5440, two-T4, one further first-bridge key exactly audited at 145s/key, total 46/52; remaining 3:2, 3:3, 3:4, 4:12, 4:26, 4:32 incomplete. No full-root credit yet. Ledger 11,744/11,770 and unrestricted bounds unchanged.

Fresh replay 0842 UTC, Dec. 23: root 5440, two-T4, one further first-bridge key exactly audited at 145s/key, total 47/52; remaining 3:2, 3:3, 3:4, 4:12, 4:26 incomplete. No full-root credit yet. Ledger 11,744/11,770 and unrestricted bounds unchanged.

Fresh replay 0846 UTC, Dec. 23: root 5440, two-T4, two further first-bridge keys exactly audited at 165s/key, total 49/52; remaining 3:2, 3:3, 3:4 incomplete. No full-root credit yet. Ledger 11,744/11,770 and unrestricted bounds unchanged.

Fresh replay 0851 UTC, Dec. 23: root 5440, two-T4, one further first-bridge key exactly audited at 165s/key, total 50/52; remaining 3:2, 3:3 incomplete. No full-root credit yet. Ledger 11,744/11,770 and unrestricted bounds unchanged.

Fresh replay 0902 UTC, Dec. 23: root 5440, two-T4, key 3:3 did not finish at the whole-key budget. Using the previously verified `audit-u53-second-series.py`, 34 of 41 contiguous second-offset slices covering [0,17000000) are exact with terminal zero; see `continuation/weight-eight-six-joins-u53-5440-two-t4-3-3-second-coverage.tsv`. Seven slices covering [17000000,20334270) remain. Key 3:2 also unresolved. No full-key/root credit; ledger 11,744/11,770; unrestricted bounds unchanged.

Fresh replay 0906 UTC, Dec. 23: root 5440, two-T4, key 3:3, four additional second-offset slices exact; 38 of 41 cover [0,19000000), terminal zero. Three slices covering [19000000,20334270) remain. No full-key/root credit; ledger 11,744/11,770; unrestricted bounds unchanged.

Fresh replay 0911 UTC, Dec. 23: root 5440, two-T4, all 41 contiguous second-offset slices for key 3:3 audited through 20,334,270. Aggregate (1,93528,3444442,25442236,2653630,3608,0) counts the common root once. The first-bridge ledger now has 51 of 52 keys; only key 3:2 remains. No full-root credit; ledger 11,744/11,770; unrestricted bounds unchanged.

- 09:23 UTC, Dec. 23: two-T4 root 5440, final first-bridge key 3:2 (target 4092), did not finish the whole-key retry. The second-offset partition completed 17 of 41 disjoint intervals, exactly covering [0, 8500000) of 20334270 bank offsets. All 17 have zero depth-seven terminals. See [second-offset coverage](weight-eight-six-joins-u53-5440-two-t4-3-2-second-coverage.tsv). First-key coverage remains 51/52; full-root ledger remains 11744/11770. Resume at offset 8500000. No change to the unrestricted bound.

- 09:32 UTC, Dec. 23: root 5440 final key 3:2 exact second-offset coverage extended by nine intervals to [0, 13000000), 26/41. Rebuilt the exact bank and census with matching SHA-256 before the run. All new intervals have zero depth-seven terminals. Resume at 13000000. Full root ledger stays 11744/11770; unrestricted bound unchanged.

- 09:42 UTC, Dec. 23: root 5440 final key 3:2 exact second-offset coverage extended by nine intervals to [0, 17500000), 35/41. Rebuilt the exact bank and census with matching SHA-256 before the run. All new intervals have zero depth-seven terminals. Resume at 17500000. Full root ledger stays 11744/11770; unrestricted bound unchanged.

Fresh replay 0946 UTC, Dec. 23: two-t4 [5440,5441), All 52 first-bridge keys audited, final 3:2 completed by exact partition of all 41 second-offset slices; terminal zero and full partition aggregated. The exact-only ledger now contains 5883 two-T4 and 5862 one-T5 roots (11745 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

- 10:02 UTC, Dec. 23: two-T4 root 5731 (bank offset 19138634) first-bridge replay completed 44/52 keys, each with zero terminals; eight timed out at the six-second key cap, uncredited: 3:0, 3:1, 4:6, 4:7, 4:24, 4:25, 4:36, 4:38. [Exact partial coverage](weight-eight-six-joins-u53-5731-two-t4-first-coverage.tsv). Full root count remains 11745/11770. Retry only the missing keys at longer caps. No unrestricted bound change.

- 10:12 UTC, Dec. 23: root 5731 exact first-bridge coverage extended to 50/52. Six of eight remaining keys finished at 18s cap. Missing: 3:0, 3:1. Every completed key has zero terminals; no root credit yet. Full ledger 11745/11770; unrestricted bound unchanged.

Fresh replay 1016 UTC, Dec. 23: two-t4 [5731,5732), All 52 first-bridge keys audited; final 3:0 and 3:1 completed at 75s cap, terminal zero and full partition aggregated. The exact-only ledger now contains 5884 two-T4 and 5862 one-T5 roots (11746 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

- 10:32 UTC, Dec. 23: two-T4 root 5732 (bank offset 19139041) first-bridge replay completed 8/52 keys, each with zero terminals; 22 capped and 22 incomplete. [Exact partial coverage](weight-eight-six-joins-u53-5732-two-t4-first-coverage.tsv). Full root count remains 11746/11770. Next try the 22 unattempted/incomplete keys, then retry remaining capped keys. No unrestricted bound change.

- 10:42 UTC, Dec. 23: root 5732 exact first-bridge coverage extended to 16/52. Eight of the 22 uncompleted weight-four tail keys finished at 6s cap; 14 capped. All 52 keys have now been attempted; 36 capped keys remain. Every completed key has zero terminals; no root credit yet. Full ledger 11746/11770; unrestricted bound unchanged.

- 10:52 UTC, Dec. 23: root 5732 exact first-bridge coverage extended to 20/52. Four of ten weight-four keys retried at 15s cap finished, six capped. Completed 4:2, 4:4, 4:8, 4:10. Every completed key has zero terminals; no root credit yet. Next weight-four keys 12–21; full ledger 11746/11770; unrestricted bound unchanged.

- 11:14 UTC, Dec. 23: root 5732 keys 4:0,1,6,7 did not finish whole-key retry at 40s cap. Partitioning key 4:0 (target 1680) by second-bank offset yielded 34 exact slices out of 41, covering [0, 17000000), zero terminals. [Partial replay](weight-eight-six-joins-u53-5732-two-t4-4-0-second-coverage.tsv). Resume at 17000000. First-key coverage remains 20/52, full ledger 11746/11770, unrestricted range unchanged.

- 11:23 UTC, Dec. 23: root 5732 key 4:0 (target 1680) finished all 41 second-bank slices; aggregate depth vector (1, 211602, 9548965, 26250814, 2464823, 1347, 0), terminal zero. First-bridge coverage now 21/52. Full ledger 11746/11770; unrestricted bound unchanged. Next deep replay of 4:1.

- 11:33 UTC, Dec. 23: root 5732 key 4:1 (target 1681), 26/41 exact second-bank slices covering [0, 13000000), each zero terminals. [Partial replay](weight-eight-six-joins-u53-5732-two-t4-4-1-second-coverage.tsv). Resume at 13000000. First-key coverage stays 21/52, full ledger 11746/11770, unrestricted range unchanged.

- 11:42 UTC, Dec. 23: root 5732 key 4:1 (target 1681) finished all 41 second-bank slices; aggregate depth vector (1, 211602, 9548965, 26250814, 2464823, 1347, 0), terminal zero. First-bridge coverage now 22/52. Full ledger 11746/11770; unrestricted bound unchanged. Next deep replay of 4:6.

### Root 5732 post-first-bridge relabeling symmetry

The fixed root spelling is `5A5A5A5A5` and its occupied mask contains 30 rotation classes. For two first-bridge destinations of the same weight, let the unique symbol relabeling map the ordered target tuple of one to the other. If it preserves the root's occupied class set, it bijects every subsequent continuation: position moves, class membership, distinctness, intermediate-window tests and disjointness are symbol-equivariant. Residual resources and spelling-profile rank are unchanged. It need not fix the root's final tuple; the first bridge has already been selected in each case. Consequently depth vectors and terminal counts agree. [Independent finite geometry checker](audit-u53-5732-bridge-symmetry.py) finds 26 disjoint pairs across all 52 keys and checks equality for every pair already replayed on both sides (11 pairs). It reports 15 representative keys still requiring actual exact replay. The exact-run ledger remains 22/52; use a separate symmetry-derived coverage ledger when aggregating, with each copied vector explicitly attributed to its checked representative. No new root or unrestricted bound claimed.

- 11:51 UTC, Dec. 23: root 5732 representative 4:6 (target 1686) completed all 41 second-offset slices with vector (1, 123686, 5955062, 15475659, 1144717, 446, 0), terminal zero. Via the checked relabeling, mate 4:7 is also excluded; this is a derived result, not an actual replay row. Exact first ledger now 23/52; 14 representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:12.

- 12:03 UTC, Dec. 23: root 5732 representative key 4:12 (target 1704), 37/41 exact second-bank slices covering [0, 18500000), each zero terminals. [Partial replay](weight-eight-six-joins-u53-5732-two-t4-4-12-second-coverage.tsv). Resume at 18500000. Actual first coverage stays 23/52 (24/52 including checked mate), full ledger 11746/11770, unrestricted range unchanged.

- 12:12 UTC, Dec. 23: root 5732 representative 4:12 (target 1704) finished all 41 second-offset slices; aggregate vector (1, 215314, 8350012, 20107457, 1641370, 1129, 0), terminal zero. Mate 4:13 is excluded by checked relabeling. Exact first coverage now 24/52, 26/52 covered with symmetry. 13 representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:14.

- 12:23 UTC, Dec. 23: root 5732 representative key 4:14 (target 1706), 34/41 exact second-bank slices covering [0, 17000000), each zero terminals. [Partial replay](weight-eight-six-joins-u53-5732-two-t4-4-14-second-coverage.tsv). Resume at 17000000. Actual first coverage remains 24/52 (26/52 with symmetry), full ledger 11746/11770, unrestricted range unchanged.

- 12:30 UTC, Dec. 23: root 5732 representative 4:14 (target 1706) finished all 41 second-offset slices; aggregate vector (1, 175400, 6837605, 16078995, 1203194, 782, 0), terminal zero. Mate 4:16 is excluded by checked relabeling. Exact first coverage now 25/52, 28/52 covered with symmetry. 12 representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:15.

- 12:33 UTC, Dec. 23: root 5732 representative 4:15 (target 1707) completed all 41 second-offset slices with vector (1, 53768, 2122069, 4278164, 251882, 117, 0), terminal zero. Mate 4:17 is excluded by checked relabeling; no actual replay row for mate. Exact first ledger now 26/52, 30/52 with symmetry; 11 representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:18.

- 12:43 UTC, Dec. 23: root 5732 representative key 4:18 (target 1710), 38/41 exact second-bank slices covering [0, 19000000), each zero terminals. [Partial replay](weight-eight-six-joins-u53-5732-two-t4-4-18-second-coverage.tsv). Resume at 19000000. Actual first coverage remains 26/52 (30/52 with symmetry), full ledger 11746/11770, unrestricted range unchanged.

- 12:52 UTC, Dec. 23: root 5732 representative 4:18 (target 1710) finished all 41 second-offset slices; aggregate vector (1, 125401, 5664216, 13340216, 831044, 246, 0), terminal zero. Mate 4:19 is excluded by checked relabeling. Exact first coverage now 27/52, 32/52 covered with symmetry. 10 representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:20.

- 12:54 UTC, Dec. 23: root 5732 representative key 4:20 (target 1712), 38/41 exact second-bank slices covering [0, 19000000), each zero terminals. [Partial replay](weight-eight-six-joins-u53-5732-two-t4-4-20-second-coverage.tsv). Resume at 19000000. Actual first coverage remains 27/52 (32/52 with symmetry), full ledger 11746/11770, unrestricted range unchanged.

- 12:59 UTC, Dec. 23: root 5732 representative 4:20 (target 1712) finished all 41 second-offset slices; aggregate vector (1, 107503, 4390574, 9399231, 591816, 155, 0), terminal zero. Mate 4:22 is excluded by checked relabeling. Exact first coverage now 28/52, 34/52 covered with symmetry. Nine representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:21.

- 13:02 UTC, Dec. 23: root 5732 representative 4:21 (target 1713) completed all 41 second-offset slices with vector (1, 52270, 2236777, 4482460, 248864, 92, 0), terminal zero. Mate 4:23 is excluded by checked relabeling; no actual replay row for mate. Exact first ledger now 29/52, 36/52 with symmetry; eight representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:24.

- 13:11 UTC, Dec. 23: root 5732 representative 4:24 (target 1716) completed all 41 second-offset slices with vector (1, 99144, 4127747, 9071095, 561535, 186, 0), terminal zero. Via checked relabeling, mate 4:30 is excluded. Exact first ledger now 30/52, 38/52 with symmetry; seven representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:25.

- 13:13 UTC, Dec. 23: root 5732 representative 4:25 (target 1717) completed all 41 second-offset slices with vector (1, 48454, 1994080, 4171919, 213289, 77, 0), terminal zero. Mate 4:31 excluded by checked relabeling; no actual replay row for mate. Exact first ledger now 31/52, 40/52 with symmetry; six representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:26.

- 13:21 UTC, Dec. 23: root 5732 representative 4:26 (target 1718) completed all 41 second-offset slices with vector (1, 190052, 7366556, 17424981, 1427680, 911, 0), terminal zero. Via checked relabeling, mate 4:32 is excluded. Exact first ledger now 32/52, 42/52 with symmetry; five representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:27.

- 13:23 UTC, Dec. 23: root 5732 representative 4:27 (target 1719) completed all 41 second-offset slices with vector (1, 58286, 2216324, 4187481, 184093, 63, 0), terminal zero. Mate 4:33 excluded by checked relabeling; no actual replay row for mate. Exact first ledger now 33/52, 44/52 with symmetry; four representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:38.

- 13:31 UTC, Dec. 23: root 5732 representative 4:38 (target 1734) completed all 41 second-offset slices with vector (1, 241653, 11199088, 31496366, 3094777, 1966, 0), terminal zero. Via checked relabeling, mate 4:39 is excluded. Exact first ledger now 34/52, 46/52 with symmetry; three representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 4:40.

- 13:32 UTC, Dec. 23: root 5732 representative 4:40 (target 1736) completed all 41 second-offset slices with vector (1, 36493, 1508650, 3004948, 174229, 63, 0), terminal zero. Mate 4:42 excluded by checked relabeling; no actual replay row for mate. Exact first ledger now 35/52, 48/52 with symmetry; only two weight-three representative pairs remain. Full ledger 11746/11770; unrestricted bound unchanged. Next 3:0.

- 13:43 UTC, Dec. 23: root 5732 representative key 3:0 (target 864), 19/41 exact second-bank slices covering [0, 9500000), each zero terminals. [Partial replay](weight-eight-six-joins-u53-5732-two-t4-3-0-second-coverage.tsv). Resume at 9500000. Actual first coverage remains 35/52 (48/52 with symmetry), full ledger 11746/11770, unrestricted range unchanged.

- 13:53 UTC, Dec. 23: root 5732 representative 3:0 exact second-offset coverage extended by seven intervals to [0, 13000000), 26/41. The exact bank and census checksums matched before replay. All new intervals have zero terminals. Resume at 13000000. Full root ledger stays 11746/11770; unrestricted bound unchanged.

- 14:01 UTC, Dec. 23: root 5732 representative 3:0 exact second-offset coverage extended by five intervals to [0, 15500000), 31/41. All new intervals have zero terminals. Resume at 15500000. Full root ledger stays 11746/11770; unrestricted bound unchanged.

- 14:04 UTC, Dec. 23: root 5732 representative 3:0 exact second-offset coverage extended by another three intervals to [0, 17000000), 34/41. All new intervals have zero terminals. Resume at 17000000. Full root ledger stays 11746/11770; unrestricted bound unchanged.

- 14:13 UTC, Dec. 23: root 5732 representative 3:0 exact second-offset coverage extended by one interval to [0, 17500000), 35/41. The exact bank and census checksums matched. No terminals; next interval was not completed within this run. Resume at 17500000, using narrower subdivisions if needed. Full root ledger stays 11746/11770; unrestricted bound unchanged.

- 14:22 UTC, Dec. 23: root 5732 representative 3:0 completed hard interval [17500000, 18000000) in five audited 100000-offset subintervals, vector (1, 8999, 689830, 7431412, 1124540, 1257, 0), terminal zero. [Subinterval coverage](weight-eight-six-joins-u53-5732-two-t4-3-0-second-17500000-subcoverage.tsv) aggregated once into the ordinary ledger. Coverage now 36/41; resume at 18000000. Full ledger 11746/11770; unrestricted bound unchanged.

- 14:24 UTC, Dec. 23: root 5732 representative 3:0 replay completed another two ordinary intervals, total coverage [0, 19000000), 38/41. Zero terminals. Resume at 19000000, subdividing the next hard interval if needed. Full ledger 11746/11770; unrestricted bound unchanged.

- 14:33 UTC, Dec. 23: root 5732 representative 3:0 completed hard interval [19000000, 19500000) in five audited 100000-offset subintervals, vector (1, 3047, 1269201, 19549152, 3092851, 2768, 0), terminal zero. [Subinterval coverage](weight-eight-six-joins-u53-5732-two-t4-3-0-second-19000000-subcoverage.tsv) aggregated once into ordinary ledger. Coverage now 39/41; resume at 19500000. Full ledger 11746/11770; unrestricted bound unchanged.

- 14:34 UTC, Dec. 23: root 5732 representative 3:0 (target 864) finished all 41 second-offset slices; aggregate vector (1, 241653, 11199088, 95784616, 13618462, 12891, 0), terminal zero. Mate 3:1 excluded by checked relabeling. Exact first coverage now 36/52, 50/52 covered with symmetry. One representative pair remains, 3:2 and 3:4. Full ledger 11746/11770; unrestricted bound unchanged.

Fresh replay 1436 UTC, Dec. 23: two-t4 [5732,5733), All 52 first-bridge keys covered by 37 exact replays and 15 explicitly attributed checked relabeling mates; symmetry ledger independently generated and root auditor confirmed aggregate terminal zero. All 5885 two-T4 roots now verified.. The exact-only ledger now contains 5885 two-T4 and 5862 one-T5 roots (11747 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

- 14:54 UTC, Dec. 23: began one-T5 replay root 340 (offset 2364522). All 296 weight-five keys and four of eight weight-three keys finished at 3s cap, 300/304. Retried remaining weight-three keys at 38s cap: three more exact, one capped (3:2). [First-bridge coverage](weight-eight-six-joins-u53-340-one-t5-first-coverage.tsv) now 303/304, each zero terminals. Next complete the last key by second-offset partition or longer exact cap. Full ledger 11747/11770; unrestricted bound unchanged.

Fresh replay 1456 UTC, Dec. 23: one-t5 [340,341), All 304 first-bridge keys audited; final 3:2 completed at 165s cap, terminal zero and full partition aggregated. The exact-only ledger now contains 5885 two-T4 and 5863 one-T5 roots (11748 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

- 15:03 UTC, Dec. 23: one-T5 root 359 (offset 2528669): 263/304 exact first-bridge keys at 3s cap, four capped and 37 incomplete. [First coverage](weight-eight-six-joins-u53-359-one-t5-first-coverage.tsv). Next complete weight-five tail 259 through 295, then retry the capped weight-three keys. Full ledger 11748/11770, unrestricted range unchanged.

- 15:13 UTC, Dec. 23: one-T5 root 359: 37 weight-five tail keys completed at 3s cap; two further weight-three keys completed at 38s cap. Coverage now 302/304 with zero terminals; missing 3:2, 3:3. Full ledger 11748/11770, unrestricted range unchanged.

- 15:23 UTC, Dec. 23: root 359's two outstanding weight-three keys did not complete at 75s caps. Deeper partition of key 3:2 (target 12) finished all 41 second-offset intervals, vector (1, 23452, 8102803, 18876096, 1225971, 449, 0), zero terminals. Exact first coverage 303/304; final 3:3 remains. Full ledger 11748/11770; unrestricted bound unchanged.

Fresh replay 1526 UTC, Dec. 23: one-t5 [359,360), All 304 first keys audited; final 3:3 completed all 41 second-offset intervals, aggregate terminal zero.. The exact-only ledger now contains 5885 two-T4 and 5864 one-T5 roots (11749 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 15:42 UTC: one-T5 root 734 (bank offset 5172823) has 302 of 304 exact first-key exclusions; all 296 weight-five and six of eight weight-three keys are closed. Keys 3:2 and 3:3 still require exact retries or second-offset partitioning. No new full root credited; historical replay remains 11,749/11,770. See [coverage](weight-eight-six-joins-u53-734-one-t5-first-coverage.tsv).

Dec. 23, 15:44 UTC: root 734 key 3:2 is closed by an exhaustive 41-interval second-offset partition of [0,20334270). [Slice ledger](weight-eight-six-joins-u53-734-one-t5-3-2-second-coverage.tsv); the first-key ledger now covers 303 of 304 keys. Only 3:3 remains, with no new full root credited.

Fresh replay 1546 UTC, Dec. 23: one-t5 [734,735), All 304 exact first keys audited, including the exhaustive 41-interval second-offset replays of keys 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5865 one-T5 roots (11750 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 15:55 UTC: One-T5 root 749 (bank offset 5405788) has [300 of 304 exact first-key exclusions](weight-eight-six-joins-u53-749-one-t5-first-coverage.tsv). Outstanding keys 3:2, 3:3, 3:4, 3:5; no full root credited. Fresh ledger 11,750/11,770.

Dec. 23, 16:03 UTC: root 749 keys 3:4 and 3:5 closed by exact retries, and key 3:2 closed by all 41 second-offset intervals of [0,20334270). [Slice ledger](weight-eight-six-joins-u53-749-one-t5-3-2-second-coverage.tsv). First-key coverage is 303/304; only 3:3 remains. No full root credited.

Fresh replay 1606 UTC, Dec. 23: one-t5 [749,750), All 304 exact first keys audited, with two exhaustive 41-interval second-offset replays for keys 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5866 one-T5 roots (11751 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 16:14 UTC: One-T5 root 1070 (bank offset 7058240) has [302 of 304 exact first-key exclusions](weight-eight-six-joins-u53-1070-one-t5-first-coverage.tsv). Outstanding keys 3:2, 3:3; no full root credited. Fresh ledger 11,751/11,770.

Fresh replay 1616 UTC, Dec. 23: one-t5 [1070,1071), All 304 exact first keys audited, with exhaustive 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5867 one-T5 roots (11752 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 16:25 UTC: One-T5 root 1086 (bank offset 7215036) has [300 of 304 exact first-key exclusions](weight-eight-six-joins-u53-1086-one-t5-first-coverage.tsv). Outstanding keys 3:0, 3:2, 3:3, 3:5; no full root credited. Fresh ledger 11,752/11,770.

Fresh replay 1626 UTC, Dec. 23: one-t5 [1086,1087), All 304 exact first keys audited, with exhaustive 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5868 one-T5 roots (11753 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 16:36 UTC: One-T5 root 1683 (bank offset 8724021) has [301 of 304 exact first-key exclusions](weight-eight-six-joins-u53-1683-one-t5-first-coverage.tsv). Outstanding keys 3:2,3:4,3:5. A 38-second retry for 3:4 and 3:5 did not add exact keys. Use second-offset slices. No full root credited. Fresh ledger 11,753/11,770.

Fresh replay 1636 UTC, Dec. 23: one-t5 [1683,1684), All 304 exact first keys audited, with exhaustive 41-interval second-offset replays for 3:2, 3:4 and 3:5; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5869 one-T5 roots (11754 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 16:45 UTC: One-T5 root 1753 (bank offset 8850035) has [300 of 304 exact first-key exclusions](weight-eight-six-joins-u53-1753-one-t5-first-coverage.tsv). Outstanding keys 3:0, 3:2, 3:3, 3:5; no full root credited. Fresh ledger 11,754/11,770.

Fresh replay 1646 UTC, Dec. 23: one-t5 [1753,1754), All 304 exact first keys audited, with exhaustive 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5870 one-T5 roots (11755 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 16:56 UTC: One-T5 root 1824 (bank offset 9079674) has [78 of 304 exact first-key exclusions](weight-eight-six-joins-u53-1824-one-t5-first-coverage.tsv), four weight-three and 74 weight-five keys. Eight capped keys (3:2, 3:3, 3:4, 3:6, 5:2, 5:38, 5:66, 5:68) and 218 uncompleted weight-five keys (78 through 295) remain. No full root credited. Fresh ledger 11,755/11,770.

Dec. 23, 17:04 UTC: One-T5 root 1824 (bank offset 9079674) now has [302 of 304 exact first-key exclusions](weight-eight-six-joins-u53-1824-one-t5-first-coverage.tsv); all 296 weight-five keys are audited and 3:4,3:6 exact. Outstanding 3:2 and 3:3. Fresh ledger remains 11,755/11,770; no full root credited.

Dec. 23, 17:14 UTC: root 1824 key 3:2 is closed by a complete 41-interval second-offset partition (29 + 9 + 3 exact slices) of [0,20334270). [Slice ledger](weight-eight-six-joins-u53-1824-one-t5-3-2-second-coverage.tsv); first-key coverage is 303/304, only 3:3 remains. No full root credited.

Fresh replay 1716 UTC, Dec. 23: one-t5 [1824,1825), All 304 exact first keys audited, including multi-pass complete 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5871 one-T5 roots (11756 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 17:25 UTC: One-T5 root 1915 (bank offset 9614595) has [80 of 304 exact first-key exclusions](weight-eight-six-joins-u53-1915-one-t5-first-coverage.tsv). Capped keys 3:2, 3:3, 3:4, 3:6, 5:0, 5:60; uncompleted weight-five 78 through 295. No full root credited. Fresh ledger 11,756/11,770.

Dec. 23, 17:35 UTC: One-T5 root 1915 (bank offset 9614595) now has [279 of 304 exact first-key exclusions](weight-eight-six-joins-u53-1915-one-t5-first-coverage.tsv). Every key has been attempted and 10 capped weight-five retries passed. Outstanding keys 3:2, 3:3, 3:4, 3:6, 5:206, 5:230, 5:231, 5:236, 5:237, 5:242, 5:243, 5:248, 5:250, 5:252, 5:254, 5:255, 5:258, 5:260, 5:262, 5:266, 5:274, 5:282, 5:284, 5:290, 5:292. Fresh ledger remains 11,756/11,770; no full root credited.

Dec. 23, 17:44 UTC: root 1915 has all 296 weight-five and six weight-three keys exact (302/304). Key 3:2 has [24/41 exact second-offset slices](weight-eight-six-joins-u53-1915-one-t5-3-2-second-coverage.tsv), [0,12000000) closed; remaining [12000000,20334270). Key 3:3 still open. No full root credited.

Dec. 23, 17:46 UTC: root1915 key 3:2 now has exact second-offset coverage [0,13000000), 26/41 intervals. Next retry starts at 13000000; first-key total unchanged (302/304).

Dec. 23, 17:55 UTC: root 1915 key 3:2 is closed by a complete 41-interval second-offset partition of [0,20334270), exact slices accumulated over bounded passes. [Slice ledger](weight-eight-six-joins-u53-1915-one-t5-3-2-second-coverage.tsv); first-key coverage is 303/304, only 3:3 remains. No full root credited.

Fresh replay 1756 UTC, Dec. 23: one-t5 [1915,1916), All 304 exact first keys audited, including two complete multi-pass 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5872 one-T5 roots (11757 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1806 UTC, Dec. 23: one-t5 [2116,2117), All 304 exact first keys audited, including two complete 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5873 one-T5 roots (11758 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 18:23 UTC: root 2341, bank offset 12055535, has [302 of 304 exact first-key exclusions](weight-eight-six-joins-u53-2341-one-t5-first-coverage.tsv). Weight-three keys 3:1 and 3:6 passed retries; 3:0 closed by all 41 [second-offset slices](weight-eight-six-joins-u53-2341-one-t5-3-0-second-coverage.tsv). Keys 3:2 and 3:3 remain. Fresh ledger 11,758/11,770; no full root credited.

Fresh replay 1826 UTC, Dec. 23: one-t5 [2341,2342), All 304 exact first keys audited, including complete 41-interval second-offset replays for 3:0, 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5874 one-T5 roots (11759 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 18:35 UTC: One-T5 root 2972 (bank offset 13499995) has [302 of 304 exact first-key exclusions](weight-eight-six-joins-u53-2972-one-t5-first-coverage.tsv). Outstanding 3:2, 3:3; no full root credited. Fresh ledger 11,759/11,770.

Fresh replay 1836 UTC, Dec. 23: one-t5 [2972,2973), All 304 exact first keys audited, including complete 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5875 one-T5 roots (11760 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 18:45 UTC: One-T5 root 3120 (bank offset 13714954) has [84 of 304 exact first-key exclusions](weight-eight-six-joins-u53-3120-one-t5-first-coverage.tsv). Capped keys 3:2, 3:3, 3:4, 3:6; uncompleted weight-five 80 through 295. No full root credited. Fresh ledger 11,760/11,770.

Dec. 23, 18:56 UTC: root 3120 has 302/304 exact first-key exclusions (all 296 weight-five keys and 3:4,3:6 retries confirmed). Remaining 3:2,3:3. Key 3:2 has [17 exact second-offset slices](weight-eight-six-joins-u53-3120-one-t5-3-2-second-coverage.tsv), [0,8500000) checked. Fresh ledger stays 11,760/11,770.

Dec. 23, 19:02 UTC: root 3120 key 3:2 is closed by a complete 41-interval second-offset partition of [0,20334270), exact slices accumulated over bounded passes. [Slice ledger](weight-eight-six-joins-u53-3120-one-t5-3-2-second-coverage.tsv); first-key coverage is 303/304, only 3:3 remains. No full root credited.

Dec. 23, 19:06 UTC: final key 3:3 has [26 of 41 exact second-offset slices](weight-eight-six-joins-u53-3120-one-t5-3-3-second-coverage.tsv), [0,13000000) checked. Remaining [13000000,20334270). No full root credited.

Fresh replay 1906 UTC, Dec. 23: one-t5 [3120,3121), All 304 exact first keys audited, including complete multi-pass 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5876 one-T5 roots (11761 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Dec. 23, 19:14 UTC: One-T5 root 3210 (bank offset 14119596) has [187 of 304 exact first-key exclusions](weight-eight-six-joins-u53-3210-one-t5-first-coverage.tsv). Capped keys 3:2, 3:3, 3:4, 3:6, 5:34; uncompleted weight-five 184 through 295. No full root credited. Fresh ledger 11,761/11,770.

Dec. 23, 19:16 UTC: root 3210 now has 299/304 exact first keys; all first keys attempted. Outstanding 3:2, 3:3, 3:4, 3:6, 5:34. Fresh ledger 11,761/11,770.

Dec. 23, 19:25 UTC: root3210 has 303/304 exact first keys; retries closed 5:34,3:4,3:6. Key 3:2 closed by all 41 [second-offset slices](weight-eight-six-joins-u53-3210-one-t5-3-2-second-coverage.tsv). Only 3:3 remains. No full root credited.

Fresh replay 1926 UTC, Dec. 23: one-t5 [3210,3211), All 304 exact first keys audited, including complete 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5877 one-T5 roots (11762 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1935 UTC, Dec. 23: one-T5 root 4414, 300/304 exact first keys including all 296 weight-five keys; remaining 3:2, 3:3, 3:4, 3:6. No full root credited yet. Ledger remains 11,762/11,770 (8 outstanding); unrestricted bounds unchanged.

Fresh replay 1936 UTC, Dec. 23: one-t5 [4414,4415), All 304 exact first keys audited, including complete 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5878 one-T5 roots (11763 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 1945 UTC, Dec. 23: one-T5 root 4475, 76/304 exact first keys; 4 capped and 224 incomplete. No full root credited yet. Ledger remains 11,763/11,770 (7 outstanding); unrestricted bounds unchanged.

Fresh replay 1956 UTC, Dec. 23: one-T5 root 4475, 303/304 exact first keys. Final key 3:3 has exact second-offset coverage [0,19000000), 38/41 slices; tail remains. No full root increment. Ledger 11,763/11,770; unrestricted bounds unchanged.

Fresh replay 1956 UTC, Dec. 23: one-t5 [4475,4476), All 304 exact first keys audited, including complete 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5879 one-T5 roots (11764 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2006 UTC, Dec. 23: one-T5 root 5125, 303/304 exact first keys including all 296 weight-five keys and complete 41-interval second replay for 3:2. Final key 3:3 remains. Ledger 11,764/11,770; unrestricted bounds unchanged.

Fresh replay 2006 UTC, Dec. 23: one-t5 [5125,5126), All 304 exact first keys audited, including complete 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5880 one-T5 roots (11765 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2016 UTC, Dec. 23: one-T5 root 5201, 302/304 exact first keys. Key 3:2 has exact second-offset coverage [0,10500000), 21/41 slices; tail and key 3:3 remain. No full root increment. Ledger 11,765/11,770; unrestricted bounds unchanged.

Fresh replay 2016 UTC, Dec. 23: one-t5 [5201,5202), All 304 exact first keys audited, including complete 41-interval second-offset replays for 3:2 and 3:3; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5881 one-T5 roots (11766 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2026 UTC, Dec. 23: one-T5 root 5207, 74/304 exact first keys, 24 capped and 206 incomplete. No full root increment. Ledger 11,766/11,770; unrestricted bounds unchanged.

Fresh replay 2036 UTC, Dec. 23: one-T5 root 5207, 262/304 exact first keys; 38 weight-five retries and four weight-three keys remain. No full root increment. Ledger 11,766/11,770; unrestricted bounds unchanged.

Fresh replay 2046 UTC, Dec. 23: one-T5 root 5207, 301/304 exact first keys including all 296 weight-five keys. Key 3:0 exact second-offset coverage [0,4500000), 9/41 intervals; 3:2 and 3:3 also remain. Ledger 11,766/11,770; unrestricted bounds unchanged.

Fresh replay 2056 UTC, Dec. 23: one-T5 root 5207, 302/304 exact first keys; 3:0 completed all 41 second-offset intervals. Key 3:2 exact [0,15500000), 31/41 intervals; 3:3 remains. Ledger 11,766/11,770; unrestricted bounds unchanged.

Fresh replay 2106 UTC, Dec. 23: one-T5 root 5207, 303/304 exact first keys. 3:2 completed 41 intervals; final key 3:3 exact [0,12500000), 25/41 intervals. Ledger 11,766/11,770; unrestricted bounds unchanged.

Fresh replay 2116 UTC, Dec. 23: one-T5 root 5207 final key 3:3 exact 38/41 intervals through 19000000. Next 500,000 interval capped; two exact 50,000 subintervals cover [19000000,19100000). Remaining subintervals and two terminal intervals need checks. Ledger 11,766/11,770; unrestricted bounds unchanged.

Fresh replay 2116 UTC, Dec. 23: one-t5 [5207,5208), All 304 exact first keys audited, including complete 41-interval second-offset replays for 3:0,3:2,3:3 (3:3 interval [19000000,19500000) aggregated from ten exact subintervals); zero terminals. The exact-only ledger now contains 5885 two-T4 and 5882 one-T5 roots (11767 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2126 UTC, Dec. 23: one-T5 root 5440, 43/304 exact first keys, 28 capped and 233 incomplete. No full root increment. Ledger 11,767/11,770; unrestricted bounds unchanged.

Fresh replay 2136 UTC, Dec. 23: one-T5 root 5440, 134/304 exact first keys after two bounded series; remaining weight-five keys include 72 unattempted from 224 onward, plus earlier retries and four weight-three keys. Ledger remains 11,767/11,770; unrestricted bounds unchanged.

Fresh replay 2146 UTC, Dec. 23: one-T5 root 5440, 226/304 exact first keys; all attempted, remaining 74 weight-five retries and four weight-three keys. Ledger 11,767/11,770; unrestricted bounds unchanged.

Fresh replay 2156 UTC, Dec. 23: one-T5 root 5440, 286/304 exact first keys. Remaining 14 weight-five retries and four weight-three keys. Last short capped attempt produced no census/output and received no credit. Ledger 11,767/11,770; unrestricted bounds unchanged.

Fresh replay 2206 UTC, Dec. 23: one-T5 root 5440, 301/304 exact first keys, all 296 weight-five. Key 3:4 exact [0,2000000), 4/41 intervals; 3:2 and 3:3 remain. Ledger 11,767/11,770; unrestricted bounds unchanged.

Fresh replay 2216 UTC, Dec. 23: one-T5 root 5440, 302/304 exact first keys; 3:4 completed 41 intervals. Key 3:2 exact [0,8500000), 17/41 intervals; 3:3 remains. Ledger 11,767/11,770; unrestricted bounds unchanged.

Fresh replay 2226 UTC, Dec. 23: one-T5 root 5440, 302/304 exact first keys. Key 3:2 exact [0,14000000), 28/41 intervals; short final retry capped and not credited. Key 3:3 remains. Ledger 11,767/11,770; unrestricted bounds unchanged.

Fresh replay 2236 UTC, Dec. 23: one-T5 root 5440, 302/304 exact first keys. Key 3:2 exact [0,19000000), 38/41 intervals; 3:3 remains. Ledger 11,767/11,770; unrestricted bounds unchanged.

Fresh replay 2246 UTC, Dec. 23: one-T5 root 5440, 303/304 exact first keys. Key 3:2 completed all 41 intervals; final key 3:3 exact [0,13000000), 26/41 intervals. Short retry capped, no additional credit. Ledger 11,767/11,770; unrestricted bounds unchanged.

Fresh replay 2246 UTC, Dec. 23: one-t5 [5440,5441), All 304 exact first keys audited, including complete 41-interval second-offset replays for 3:2, 3:3, and 3:4; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5883 one-T5 roots (11768 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2306 UTC, Dec. 23: one-T5 root 5731, 301/304 exact first keys; all 296 weight-five keys. Key 3:0 exact [0,12000000), 24/41 intervals; keys 3:1 and 3:2 remain. Ledger 11,768/11,770; unrestricted bounds unchanged.

Fresh replay 2306 UTC, Dec. 23: one-t5 [5731,5732), All 304 exact first keys audited, including complete 41-interval second-offset replays for 3:0, 3:1, and 3:2; zero terminals. The exact-only ledger now contains 5885 two-T4 and 5884 one-T5 roots (11769 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.

Fresh replay 2326 UTC, Dec. 23: one-T5 root 5732, 48 exact representatives of 152 pairs (96 of 304 keys by checked relabeling). Remaining 104 orbits. Planned independent mate controls were interrupted before census output, so no control credited yet. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 2336 UTC, Dec. 23: one-T5 root 5732, 109 actual exact keys covering 105/152 pairs (four independent mate controls agree). Remaining 45 weight-five representatives and two weight-three. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 2345 UTC, Dec. 23: one-T5 root 5732, 137 actual exact keys covering 133/152 pairs, including four checked mates. Remaining 17 weight-five and two weight-three representatives. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 2356 UTC, Dec. 23: one-T5 root 5732, 154 actual exact keys covering 150/152 pairs, including four matched mate controls; all weight-five orbits excluded. Key 3:0 exact [0,5500000), 11/41 intervals; final representative 3:2 remains. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 0006 UTC, Dec. 24: one-T5 root 5732, 150/152 representative orbits exact; key 3:0 exact [0,9500000), 19/41 intervals. Final key 3:2 remains. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 0016 UTC, Dec. 24: one-T5 root 5732, 150/152 representative orbits exact; key 3:0 exact [0,13500000), 27/41 intervals. Final key 3:2 remains. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 0026 UTC, Dec. 24: one-T5 root 5732, 150/152 representative orbits exact; key 3:0 exact [0,17000000), 34/41 intervals. Final key 3:2 remains. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 0036 UTC, Dec. 24: one-T5 root 5732, 150/152 representative orbits exact. Key 3:0 still has 34/41 intervals through 17000000; next 500,000 interval capped, subdivided into 50,000 intervals, 6/10 exact through 17300000. Key 3:2 remains. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 0046 UTC, Dec. 24: one-T5 root 5732, 150/152 representative orbits exact. Key 3:0 completed all ten 50k subintervals of [17000000,17500000), and two further 500k intervals; 37/41 complete through 18500000. Final short retry capped, no credit. Key 3:2 remains. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 0056 UTC, Dec. 24: one-T5 root 5732, 150/152 representative orbits exact. Key 3:0 has 38/41 intervals through 19000000; next interval capped then split, 2/10 subintervals exact through19100000. Key 3:2 remains. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 0106 UTC, Dec. 24: one-T5 root 5732 key 3:0, main 38/41 exact; [19000000,19500000) has first two 50k intervals exact. Third 50k interval capped; divided into ten 5k slices, 7/10 exact through19135000. No full interval increment. Key 3:2 remains. Ledger 11,769/11,770; unrestricted bounds unchanged.

Fresh replay 0116 UTC, Dec. 24: root 5732 key 3:0, [19135000,19140000) capped, subdivided into 1,000-index intervals; four of five complete through 19139000. No complete larger interval yet. Key 3:2 remains; ledger 11,769/11,770, unrestricted bounds unchanged.

Fresh replay 0126 UTC, Dec. 24: root 5732 key 3:0, isolated costly second-block offset 19139041 using REPORT_SECOND. All other indices in [19139000,19150000) exactly audited in four disjoint intervals. The singleton remains; third-block subdivision is being prepared. No full interval increment. Ledger 11,769/11,770; unrestricted bounds unchanged.

### 01:33 UTC, Dec. 24: isolated second-block singleton, third-block replay

For the final one-T5 root 5732, bridge 3:0 (target 864), second-bank index 19139041, the tertiary partition now has 34/41 exact slices, covering [0, 17000000) in the 20,334,270-row bank. All have depth 1 = depth 2 = 1 and zero depth-7 terminals. The cap interrupted the next slice; it receives no credit. See [third-block coverage](weight-eight-six-joins-u53-5732-one-t5-3-0-second-19139041-third-coverage.tsv) and [log auditor](audit-u53-third-series.py). The remaining interval [17000000, 20334270) must be replayed before the singleton may be aggregated; bridge 3:2 also remains. No completed root or global bound change: 11,769/11,770 in this fresh audit, and 5,901–5,905 overall.

### 01:40 UTC, Dec. 24: second-block singleton excluded

All 41 third-bank intervals for second index 19139041 are now exact, spanning [0, 20334270). Each repeats only the first two visits. Keeping those two counts at one and summing depths 3–7 gives the singleton vector (1, 1, 6262028, 40953040, 5400816, 3692, 0). Combining it with the four previously exact surrounding second intervals gives [19139000, 19140000), (1, 14, 6263277, 40953094, 5400816, 3692, 0), and successive exact aggregates [19135000, 19140000) and [19100000, 19150000). The [complete third ledger](weight-eight-six-joins-u53-5732-one-t5-3-0-second-19139041-third-coverage.tsv) and parent ledgers on main have been read back. No terminal paths. The next remaining second-bank interval is [19150000, 19500000), followed by the final two full ranges. Root 5732 and the global bound are not yet closed.

### 01:43 UTC, Dec. 24: bridge 3:0 fully excluded

The seven remaining 50,000-row slices and both trailing full slices finished exactly, completing 41/41 second ranges. The aggregate first-bridge vector for 3:0 (target 864) is (1, 241653, 86419998, 257220249, 24664344, 18549, 0). The [full second coverage](weight-eight-six-joins-u53-5732-one-t5-3-0-second-coverage.tsv) and [first coverage](weight-eight-six-joins-u53-5732-one-t5-first-coverage.tsv) now reflect this result. One representative (3:2, target 866) remains, so no final root or bound change yet.

Fresh replay 0146 UTC, Dec. 24: one-t5 [5732,5733), 156 actual keys with exact replay and 148 verified symmetry copies; independently audited full 304-key coverage, final normalized start excluded. The exact-only ledger now contains 5885 two-T4 and 5885 one-T5 roots (11770 of 11,770). The historical frontier remains empty; the unrestricted bounds are unchanged.
