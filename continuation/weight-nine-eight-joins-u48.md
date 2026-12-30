# Weight nine, eight long joins, U=48 (5,901 plays)

[C1003](../certificates/C1003-5901-weight-nine-eight-joins-u47/STATEMENT.md) excludes U47. At U48, C+q+7S=48−U=0 implies C=q=S=0. The nine class-disjoint blocks have total excess 13 and exact deficit 48, joined by seven T3 and one T4. No q seams and no repeated classes are possible. This remains a scoped open-path exclusion search, not a full 5,901-play proof.

## Bank and census

We use [a restricted bank generator patch](corridor-blocks-u48-q0.patch): q and repeated-class counts are monotonic along a spelling, so pruning the first q or collision removes only inadmissible extensions. At cap 12 its output exactly matches the original bank filtered by q=r=0 (3,012,752 rows, SHA-256 `0c4d5bd588c4b0ac775ad90ec9ca8024f71a7b82b85469b70204550ba82df7cf`). At cap 13 the bank has 7,954,067 rows (SHA-256 `f5211255752f9f9067b4b8fd6f38bc5455424efbf8b88a86ad301e60ebd9c224`). C990 and C987 independent census agree on 4,001,089 admissible starts before reversal and 7,233 normalized starts in exact order. Pinned C++ census SHA-256 `f1c6c2ad18bfc47159012fc2e12b473ac3063ce8b802065b4b0b0306fcd6bebc`.

Apply the bank patch to research/dot/corridor-blocks.cpp and [root budget patch](d8-u48-root-budget.patch) to C990 d8-hybrid.cpp, compile with C++20 and the research/dot include path. Generate cap 13, run D8=1 with `48 census-bad`, then run `D8=1 ROOT_SECONDS=3 ./budget bank13q0.tsv 48 one-t4-bad 0 7233`. [Auditor](audit-weight-nine-eight-joins-u48-budget.py) checks the pinned census, each exact root boundary and terminal counter, and rolls back capped roots. Direct and budgeted control replays [0,2) agree exactly.

## Progress

2026-12-26: First 210-second pass completed **513/7,233** exact root exclusions. Deferred roots 16,37,80,82,85,91,113,120,144,174,176,179,182,183,204,230,234,237,277,279,307,309,313,317,322,323,364,366,393,398,415,438,440,473,477,480,485,510,537. Interrupted at 552; resume there. [Ledger](weight-nine-eight-joins-u48-replayed-roots.tsv) contains only completed roots. Unrestricted length range remains 5,901–5,905.

2026-12-26 04:36 UTC: 120-second pass from 552 verified 266 further starts, **779/7,233** exact. Deferred 552,577,600,603,606,610,646,677,680,684,685,686,697,698,718,719,744,764,776,798. Interrupted 838. Overall bounds unchanged.

2026-12-26 04:41 UTC: 240-second pass from 838 verified 583 further starts, **1,362/7,233** exact. Deferred 838,842,845,887,889,923,930,934,937,938,944,962,963,1010,1013,1046,1052,1095,1097,1120,1122,1153,1157,1160,1164,1165,1189,1218,1234,1263,1294,1298,1301,1306,1329,1367,1413,1417,1438,1439,1450,1451. Interrupted 1463. Overall bounds unchanged.

2026-12-26 04:46 UTC: 240-second pass from 1463 verified 713 further starts, **2,075/7,233** exact. Deferred 1463,1464,1481,1489,1490,1541,1584,1587,1606,1625,1627,1629,1634,1676,1731,1733,1738,1754,1755,1778,1780,1805,1818,1843,1853,1881,1902,1906,1927,2004,2007,2014,2025,2026,2030,2031,2049,2050,2122,2124,2136,2216. Interrupted 2218. Overall bounds unchanged.

2026-12-26 04:51 UTC: 240-second pass from 2218 verified 754 further starts, **2,829/7,233** exact. Deferred 2218,2222,2237,2261,2277,2291,2311,2322,2368,2372,2459,2462,2466,2471,2472,2474,2475,2486,2487,2569,2649,2705,2733,2769,2772,2775,2782,2785,2797,2814,2815,2848,2849,2888,2889,2927,2933,2959,2960. Interrupted 3012. Overall bounds unchanged.

2026-12-26 04:56 UTC: 240-second pass from 3012 verified 669 further starts, **3,498/7,233** exact. Deferred 3012,3014,3095,3097,3100,3147,3149,3193,3215,3219,3223,3226,3263,3265,3292,3301,3321,3337,3363,3365,3367,3371,3372,3373,3390,3391,3456,3496,3498,3574,3576,3616,3646,3650,3654,3668,3700,3702. Interrupted 3719. Overall bounds unchanged.

2026-12-26 05:01 UTC: 240-second pass from 3719 verified 786 further starts, **4,284/7,233** exact. Deferred 3719,3720,3766,3782,3796,3798,3800,3804,3868,3870,3874,3886,3907,3929,3930,3931,3984,3986,3988,4004,4037,4053,4091,4141,4145,4203,4205,4206,4217,4218,4275,4298,4386,4442,4473,4505,4508,4518,4521,4522,4525,4538,4539. Interrupted 4548. Overall bounds unchanged.

2026-12-26 05:06 UTC: 240-second pass from 4548 verified 852 further starts, **5,136/7,233** exact. Deferred 4578,4579,4599,4600,4635,4639,4659,4660,4708,4776,4778,4828,4832,4834,4881,4885,4889,4892,4934,4936,4942,4943,5046,5048,5049,5093,5138,5175,5179,5182,5196,5227,5240,5241,5318,5321,5375,5393. Interrupted 5438. Overall bounds unchanged.

2026-12-26 05:11 UTC: 240-second pass from 5438 verified 992 further starts, **6,128/7,233** exact. Deferred 5438,5439,5440,5499,5501,5506,5539,5559,5652,5660,5670,5674,5675,5690,5691,5798,5840,5865,5866,5873,5876,5881,5882,5913,5914,5924,5925,5968,5969,6005,6104,6107,6111,6141,6159,6253,6256,6340,6393,6394,6395. Interrupted 6471. Overall bounds unchanged.

2026-12-26 05:15 UTC: initial sweep reached final ordinal 7232. 724 further starts, **6,852/7,233** exact; 381 deferred, precisely the complement of the completed ledger. Deferred in final pass 6471,6494,6589,6637,6639,6643,6644,6645,6658,6659,6698,6699,6703,6704,6747,6768,6811,6823,6824,6895,6925,6930,6953,7009,7011,7025,7026,7086,7089,7117,7120,7150,7153,7191,7193,7215,7219,7224. Next target the exact ledger complement under longer per-root budgets. Overall bounds unchanged.

2026-12-26 05:21 UTC: [Root-list selection patch](d8-u48-root-list.patch) and [auditor](audit-weight-nine-eight-joins-u48-root-list.py) tested against exact control roots 0,2,5. Targeted 240-second pass at ROOT_SECONDS=10 excluded 13 more starts. **6,865/7,233** exact. Re-deferred 37,82,85,91,120,179,183,237,279,309,313,317,322,323; interrupted 366. Next continue ordered ledger complement from 366. Overall bounds unchanged.

2026-12-26 05:26 UTC: targeted replay from 366 at ROOT_SECONDS=10 excluded 13 further roots. **6,878/7,233** exact. Re-deferred 366,398,415,473,480,485,606,610,680,684,686,697,698,718,719; interrupted 744. Continue ordered ledger complement from 744. Overall bounds unchanged.

2026-12-26 05:31 UTC: targeted replay from 744 at ROOT_SECONDS=10 excluded 12 further roots. **6,890/7,233** exact. Re-deferred 744,798,842,845,889,930,934,938,962,963,1013,1046,1052,1097,1153,1160; interrupted 1164. Continue ordered ledger complement from 1164. Overall bounds unchanged.

2026-12-26 05:36 UTC: targeted replay from 1164 at ROOT_SECONDS=10 excluded 13 more roots. **6,903/7,233** exact. Re-deferred 1165,1218,1294,1301,1306,1413,1417,1439,1451,1463,1464,1481,1489,1490,1587; interrupted 1627. Continue ordered ledger complement from 1627. Overall bounds unchanged.

2026-12-26 05:41 UTC: targeted replay from 1627 at ROOT_SECONDS=10 excluded 11 further roots. **6,914/7,233** exact. Re-deferred 1629,1634,1733,1738,1755,1805,1818,1902,1906,2004,2007,2014,2026,2030,2031; interrupted 2049. Overall bounds unchanged.

2026-12-26 05:46 UTC: targeted replay from 2049 at ROOT_SECONDS=10 excluded 14 additional roots. **6,928/7,233** exact. Re-deferred 2049,2050,2136,2237,2291,2368,2372,2462,2466,2472,2475,2487,2569,2705; interrupted 2733. Overall bounds unchanged.

2026-12-26 05:51 UTC: targeted replay from 2733 at ROOT_SECONDS=10 excluded 9 additional roots. **6,937/7,233** exact. Re-deferred 2733,2772,2775,2782,2785,2797,2814,2815,2848,2849,2888,2889,2933,2959,2960,3014,3100; interrupted 3215. Overall bounds unchanged.

2026-12-26 05:56 UTC: targeted replay from 3215 at ROOT_SECONDS=10 excluded 14 additional roots. **6,951/7,233** exact. Re-deferred 3215,3219,3223,3226,3301,3367,3371,3373,3390,3391,3498,3650,3654; interrupted 3668. Overall bounds unchanged.

2026-12-26 06:01 UTC: targeted replay from 3668 at ROOT_SECONDS=10 excluded 14 further roots. **6,965/7,233** exact. Re-deferred 3668,3719,3720,3800,3804,3874,3886,3929,3930,3931,4004,4053,4141,4145,4203; interrupted 4205. Overall bounds unchanged.

2026-12-26 06:06 UTC: targeted replay from 4205 at ROOT_SECONDS=10 excluded 10 further roots. **6,975/7,233** exact. Re-deferred 4206,4218,4298,4442,4473,4522,4525,4538,4539,4578,4579,4599,4600,4639,4659,4660; interrupted 4776. Overall bounds unchanged.

2026-12-26 06:11 UTC: targeted replay from 4776 at ROOT_SECONDS=10 excluded 19 further roots. **6,994/7,233** exact. Re-deferred 4881,4885,4889,4892,4943,5179,5182,5196,5241,5318,5321,5393; interrupted 5440. Overall bounds unchanged.

2026-12-26 06:16 UTC: targeted replay from 5440 at ROOT_SECONDS=10 excluded 9 further roots. **7,003/7,233** exact. Re-deferred 5440,5506,5559,5652,5660,5670,5675,5691,5873,5876,5881,5882,5913,5914,5924,5925,5968; interrupted 5969. Overall bounds unchanged.

2026-12-26 06:21 UTC: targeted replay from 5969 at ROOT_SECONDS=10 excluded 6 further roots. **7,009/7,233** exact. Re-deferred 5969,6104,6107,6111,6159,6253,6256,6340,6395,6471,6494,6637,6639,6643,6644,6645,6658,6659,6699; interrupted 6703. Overall bounds unchanged.

2026-12-26 06:26 UTC: targeted 10-second sweep reached the end of the original complement. 9 further roots, **7,018/7,233** exact; 215 remain. Re-deferred in final pass 6703,6704,6747,6768,6823,6824,6925,6930,6953,7025,7026,7089,7120,7150,7153,7219,7224. Next regenerate the ledger complement; start longer first-bridge series to obtain granular exclusions and avoid redoing known subtrees. Overall bounds unchanged.

2026-12-26 06:36 UTC: [U48 first-bridge series patch](d8-u48-first-series.patch), [first-series auditor](audit-weight-nine-eight-joins-u48-first-series.py), [direct-root auditor](audit-weight-nine-eight-joins-u48-direct-root.py) and [local equivalence auditor](audit-weight-nine-eight-joins-u48-first-local-equivalence.py) adapted. All 52 first keys of control root 0 reconcile exactly to the original ledger vector. The five residual roots 37,82,85,91,120 now have complete 52-key first ledgers; root 85 required longer direct replays of T3:2 and T3:3. All five were independently assembled to zero-terminal root rows. Total **7,023/7,233**; next residual root 179. Overall bounds unchanged.

2026-12-26 06:46 UTC: roots 179 and 237 fully excluded by 52 exact first-bridge checks. Root 183 now has 49/52 exact first bridges; T3:2,3,4 still capped at 35 seconds. Whole ledger **7,025/7,233**; next split the remaining three first choices, or move to next residual 279 while preparing second-bank partitions. Overall bounds unchanged.

2026-12-26 06:56 UTC: roots 183,279,309,313 fully excluded after exact first-key checks including longer replay of residual T3 keys. Root 317 has 41/52 exact first choices; its interrupted key is T4:35. Whole ledger **7,029/7,233**; 204 remain. Overall bounds unchanged.

2026-12-26 07:06 UTC: roots 317 and 322 fully excluded. For root 317 the final T3:2 replay finished under a 170-second cap. Root 323 has 6/52 exact first choices; four T3 keys capped and T4:2 interrupted. Whole ledger **7,031/7,233**; 202 remain. Overall bounds unchanged.

2026-12-26 07:15 UTC: root 323 all T4 first keys and T3:4,6 exact. 50/52 first choices complete; T3:2,3 capped at 65s and need a longer replay or exact second-bank partition. Whole ledger remains **7,031/7,233**. Overall bounds unchanged.

2026-12-26 07:16 UTC: root 366 completed all 52 first choices and independently audited to a zero-terminal root row. Whole ledger **7,032/7,233**. Root 323 remains partial at 50/52. Overall bounds unchanged.

2026-12-26 07:46 UTC: roots 323,398,415,473 fully excluded. Root 323's final two T3 keys required disjoint second-bank ledgers of 417 and 415 exact intervals, with the final expensive singleton 7595997 verified directly. Root 480 has 50/52 exact first choices. Whole ledger **7,036/7,233**; 197 remain. Overall bounds unchanged.

2026-12-26 07:56 UTC: roots 480,606,610 fully excluded by complete first-key ledgers and longer T3 replays. Root 485 now has 50/52 exact first choices; T3:2,3 remain. Whole ledger **7,039/7,233**, 194 remaining. Overall bounds unchanged.

- 2026-12-26 08:04 UTC: roots 485 and 680 are excluded by all 52 exact first choices each. Root 485's last two choices completed with the longer budget; root 684 has 51/52 exact and root 686 has 17/52 exact. Whole-root coverage is 7,041/7,233 (192 remain); capped and incomplete choices receive no credit.

- 2026-12-26 08:13 UTC: root 684 is excluded after all 52 first choices, and root 686 has 50/52 exact (T3:4 and T3:5 remain capped). Whole-root coverage is 7,042/7,233 (191 remain). No credit is taken for either capped choice.

- 2026-12-26 08:24 UTC: root 686 has 51/52 exact first choices; T3:5 completed under the longer cap. The remaining T3:4 is split into second-bank intervals, with 295/398 complete (indices [0,5900000)). Interrupted intervals receive no credit. Whole-root coverage remains 7,042/7,233.

- 2026-12-26 08:32 UTC: clean rebuild reproduced both pinned hashes. The remaining 103 second-bank intervals for root 686 T3:4 are exact; all 398 cover [0,7954067) with terminal zero. The direct-root auditor credits the last first choice, excluding root 686. Whole-root coverage is 7,043/7,233 (190 remain).

- 2026-12-26 08:34 UTC: root 697 is excluded after 52 exact first choices; root 698 has 12/52 exact choices. Whole-root coverage 7,044/7,233 (189 remain).

- 2026-12-26 08:44 UTC: clean rebuild reproduced both pinned hashes; root 698 now has 37/52 exact first choices. Whole-root coverage remains 7,044/7,233. Capped and interrupted choices receive no credit.

- 2026-12-26 08:54 UTC: root 698 now has 48/52 exact first choices. The remaining four choices are capped; next use second-bank partition for costly T3 choices. Whole-root coverage remains 7,044/7,233.

- 2026-12-26 09:03 UTC: clean rebuild matched both pinned hashes. The last two T4 choices of root 698 are exact, leaving only T3:2 and T3:3. T3:2 has 269/398 exact second-bank intervals covering [0,5380000). Whole-root coverage remains 7,044/7,233.

- 2026-12-26 09:15 UTC: clean rebuild reproduced both hashes. Root 698 T3:2 is fully excluded by 400 gap-free exact second-bank intervals, including the isolated index 7595997. Direct-root auditor credits this choice; only T3:3 remains. Whole-root coverage remains 7,044/7,233.

- 2026-12-26 09:24 UTC: root 698 T3:3 is fully excluded by 400 gap-free exact second-bank intervals, including isolated index 7595997. The direct-root auditor credits both second-bank partitions and all 50 literal first rows. Whole-root coverage is 7,045/7,233 (188 remain).

- 2026-12-26 09:32 UTC: roots 718, 719, and 744 have 50, 5, and 12 of 52 exact first choices respectively. Capped and interrupted choices receive no credit. Whole-root coverage remains 7,045/7,233.

- 2026-12-26 09:34 UTC: root 718's last two exact choices completed with the longer budget; all 52 choices are excluded. Whole-root coverage is 7,046/7,233 (187 remain).

- 2026-12-26 09:44 UTC: clean rebuild matched both pinned hashes. Root 719 has 10/52 exact first choices, root 744 48/52 (all T4 choices complete). Whole-root coverage remains 7,046/7,233. Capped and interrupted choices are not credited.

- 2026-12-26 09:53 UTC: root 744's four remaining T3 choices completed under the longer budget; all 52 are exact. Root 719 now has 13/52 exact first choices. Whole-root coverage is 7,047/7,233 (186 remain).

- 2026-12-26 10:04 UTC: clean rebuild reproduced both pinned hashes. Root 719 advanced to 35/52 exact literal first choices; no equivalence-derived rows are credited. Whole-root coverage remains 7,047/7,233.

- 2026-12-26 10:14 UTC: root 719 now has 36/52 exact choices. Twelve remaining T4 choices capped at 30s; use longer budgets or second-bank splits rather than crediting interrupted walks. Whole-root coverage remains 7,047/7,233.

- 2026-12-26 10:19 UTC: roots 798, 842 and 889 are excluded by 52 exact first choices each. Root 845 has 50/52 exact choices, with T3:2 and T3:3 capped. Whole-root coverage is 7,050/7,233 (183 remain).

- 2026-12-26 10:23 UTC: root 845's last two choices completed with the longer budget, excluding all 52. Roots 930 and 934 have 51/52 and 50/52 exact choices respectively. Whole-root coverage is 7,051/7,233 (182 remain).

- 2026-12-26 10:34 UTC: clean rebuild matched both pinned hashes. Roots 930 and 934 are fully excluded by all 52 exact first choices each. Roots 938, 962 and 963 have 20, 44 and 1 of 52 exact choices respectively. Whole-root coverage is 7,053/7,233 (180 remain).

- 2026-12-26 10:42 UTC: root 962 is excluded by all 52 exact first choices; root 938 has 50/52 exact choices (T3:0 and T3:1 capped at 60s). Whole-root coverage is 7,054/7,233 (179 remain).

- 2026-12-26 10:52 UTC: roots 938, 1013 and 1046 are fully excluded, with 52 exact first choices each. Root 1052 has 42/52 exact choices. Whole-root coverage is 7,057/7,233 (176 remain).

- 2026-12-26 10:54 UTC: root 1052's remaining ten choices completed under the longer budget; all 52 are exact. Whole-root coverage is 7,058/7,233 (175 remain).

- 2026-12-26 11:02 UTC: clean rebuild reproduced both pinned hashes. Roots 1097 and 1218 are fully excluded; roots 1153, 1160 and 1165 have 51, 50 and 11 of 52 exact choices respectively. Whole-root coverage is 7,060/7,233 (173 remain).

- 2026-12-26 11:05 UTC: roots 1153 and 1160's final T3 choices completed under the longer cap; both are exact exclusions. Whole-root coverage is 7,062/7,233 (171 remain).

- 2026-12-26 11:15 UTC: roots 1294 and 1301 are fully excluded by 52 exact first choices each. Root 1165 is at 50/52 with T3:4 and T3:5 remaining; root 1306 has 32/52 exact. Whole-root coverage is 7,064/7,233 (169 remain).

- 2026-12-26 11:23 UTC: roots 1165 and 1306 are fully excluded by all 52 exact first choices; both completed under longer per-choice budgets. Whole-root coverage is 7,066/7,233 (167 remain).

- 2026-12-26 11:33 UTC: roots 1413 and 1417 each finished their last T3 choice and are fully excluded. Roots 1439, 1451, 1463, and 1464 have 31, 7, 50, and 6 of 52 exact first choices respectively. Whole-root coverage is 7,068/7,233 (165 remain).

- 2026-12-26 11:34 UTC: root 1463's final two T3 choices completed under a 50s budget; all 52 are exact. Whole-root coverage is 7,069/7,233 (164 remain).

- 2026-12-26 11:43 UTC: clean rebuild matched both pinned hashes. Root 1439 now has 51/52 exact first choices; root 1451 has 38/52. Whole-root coverage remains 7,069/7,233, with incomplete choices not credited.

- 2026-12-26 11:50 UTC: root 1439's last first choice T3:2 is fully excluded by 398 exact gap-free second-bank intervals covering [0,7954067). The auditor credits the final bridge and the whole root. Whole-root coverage is 7,070/7,233 (163 remain).

- 2026-12-26 11:55 UTC: root 1451 now has 50/52 exact first choices; root 1464 has 22/52. Whole-root coverage remains 7,070/7,233.

- 2026-12-26 12:05 UTC: root 1464 now has 29/52 exact first choices. Root 1451's last two T3 choices exceeded the longer replay budget; no credit is taken. Whole-root coverage remains 7,070/7,233.

- 2026-12-26 12:14 UTC: root 1481 is fully excluded by 52 exact choices. Root 1451 T3:2 has 379/398 exact second-bank slices covering [0,7580000); the interrupted slice is not credited. Root 1489 has no exact choices yet, root 1490 has one. Whole-root coverage is 7,071/7,233 (162 remain).

- 2026-12-26 12:23 UTC: clean rebuild matched both pinned hashes. Root 1451 T3:2 is fully excluded by 400 exact gap-free intervals, including singleton 7595997. The final choice T3:3 has 379/398 exact intervals covering [0,7580000); no credit for interrupted interval. Whole-root coverage remains 7,071/7,233.

- 2026-12-26 12:26 UTC: root 1451 T3:3 is fully excluded by 400 exact gap-free intervals, including isolated index 7595997. The auditor credits both partitions and all 50 literal first rows. Whole-root coverage is 7,072/7,233 (161 remain).

- 2026-12-26 12:31 UTC: root 1587 fully excluded by 52 exact first choices. Roots 1629 and 1634 have 50/52 and 15/52 exact first choices. Whole-root coverage is 7,073/7,233 (160 remain).

- 2026-12-26 12:34 UTC: root 1629's last two T3 choices are exact and the root is fully excluded. Root 1634 has 50/52 exact first choices. Whole-root coverage is 7,074/7,233 (159 remain).

- 2026-12-26 12:45 UTC: clean rebuild matched both pinned hashes. Roots 1733 and 1805 are fully excluded. Root 1634 has 51/52 exact choices with T3:2 capped; roots 1738 and 1755 have 6/52 and 2/52 exact choices. Whole-root coverage is 7,076/7,233 (157 remain).

- 2026-12-26 12:53 UTC: roots 1634 and 2004 fully excluded; roots 1818, 1902, and 1906 have 26, 50, and 51 of 52 exact choices. Whole-root coverage is 7,078/7,233 (155 remain).

- 2026-12-26 12:55 UTC: roots 1902 and 1906's remaining choices completed at 45s caps, excluding both whole roots. Whole-root coverage is 7,080/7,233 (153 remain).

- 2026-12-26 13:03 UTC: roots 1818 and 2030 are fully excluded; roots 2007, 2014, and 2026 have 51, 18, and 50 of 52 exact choices. Whole-root coverage is 7,082/7,233 (151 remain).

- 2026-12-26 13:05 UTC: roots 2007 and 2026's final choices completed under 45s caps. Whole-root coverage is 7,084/7,233 (149 remain).

- 2026-12-26 13:15 UTC: root 2014 now has 51/52 exact first choices. Roots 2031, 2049, 2050 and 2136 have 3, 51, 1 and 8 of 52 exact choices respectively. Whole-root coverage remains 7,084/7,233.

- 2026-12-26 13:22 UTC: roots 2014 and 2049 fully excluded by all 52 exact first choices. Roots 2237, 2291 and 2368 have 3, 50 and 51 of 52 exact choices. Whole-root coverage is 7,086/7,233 (147 remain).

- 2026-12-26 13:25 UTC: roots 2291 and 2368's final T3 choices completed under 50s caps, excluding both whole roots. Whole-root coverage is 7,088/7,233 (145 remain).

- 2026-12-26 13:32 UTC: roots 2462 and 2466 fully excluded; roots 2372, 2472, 2475 and 2487 have 51, 50, 2 and 2 of 52 exact choices. Whole-root coverage is 7,090/7,233 (143 remain).

- 2026-12-26 13:34 UTC: roots 2372 and 2472's final choices completed at 50s caps. Whole-root coverage is 7,092/7,233 (141 remain).

- 2026-12-26 13:42 UTC: roots 2772, 2775 and 2782 fully excluded; roots 2569, 2705, 2733 and 2785 have 20, 51, 51 and 37 of 52 exact choices. Whole-root coverage is 7,095/7,233 (138 remain).

- 2026-12-26 13:44 UTC: roots 2705 and 2733's final T3 choices completed under 80s caps, excluding both roots. Whole-root coverage is 7,097/7,233 (136 remain).

- 2026-12-26 13:54 UTC: root 2569 fully excluded by all 52 exact first choices. Root 2785 now has 51/52 exact choices. Whole-root coverage is 7,098/7,233 (135 remain).

- 2026-12-26 13:54 UTC: root 2785's final T3:2 choice completed under the longer budget. Whole-root coverage is 7,099/7,233 (134 remain).

- 2026-12-26 14:05 UTC: exact first-choice audits close roots 2814 and 2848. Partial direct coverage for 2797 (9/52), 2815 (4/52), 2849 (2/52), and 2888 (3/52) is preserved separately; capped keys receive no credit. Whole-root coverage is 7,101/7,233 (132 remain).

- 2026-12-26 14:14 UTC: T4-first replay closes roots 2933, 3014 and 3100 after direct auditing. Partial coverage for 2889 (10/52), 2959 (2/52) retained; no exact keys obtained for 2960. Whole-root coverage is 7,104/7,233 (129 remain).

- 2026-12-26 14:25 UTC: clean rebuild matched pinned bank and census. Direct audit closes roots 3215 and 3219. Partial coverage for 3223 (50/52), 3226 (24/52), 3301 (46/52), and 3367 (50/52) is preserved separately. Whole-root coverage is 7,106/7,233 (127 remain).

- 2026-12-26 14:32 UTC: completed residual T3 keys for roots 3223, 3301 and 3367; all three direct audits pass. Whole-root coverage is 7,109/7,233 (124 remain).

- 2026-12-26 14:35 UTC: root 3390 is fully excluded; partial coverage for 3371 (45/52), 3373 (6/52) and 3391 (6/52) is retained. Whole-root coverage is 7,110/7,233 (123 remain).

- 2026-12-26 14:44 UTC: exact direct audits close roots 3371 and 3498. Partial coverage for 3650 (46/52), 3654 (46/52), 3668 (7/52), and 3719 (50/52) is retained. Whole-root coverage is 7,112/7,233 (121 remain).

- 2026-12-26 14:51 UTC: residual T3 checks completed for roots 3650, 3654 and 3719; all three direct audits pass. Whole-root coverage is 7,115/7,233 (118 remain).

- 2026-12-26 14:55 UTC: direct replay excludes root 3874; exact partial coverage for 3720 (4/52), 3800 (46/52), 3804 (46/52), and 3886 (37/52) is preserved. Whole-root coverage is 7,116/7,233 (117 remain).

- 2026-12-26 15:03 UTC: direct audits close roots 3800, 3804, 3929 and 3930. Partial coverage for 3931 (6/52) and 4004 (47/52) is retained. Whole-root coverage is 7,120/7,233 (113 remain).

- 2026-12-26 15:05 UTC: direct replay excludes root 4004; exact partial coverage for 4053 (44/52) is preserved. Whole-root coverage is 7,121/7,233 (112 remain).

- 2026-12-26 15:15 UTC: direct audits close roots 4053, 4141, 4145. Partial coverage for 4203 (50/52), 4206 (39/52) and 4218 (12/52) is preserved. Whole-root coverage is 7,124/7,233 (109 remain).

- 2026-12-26 15:25 UTC: direct audits close roots 4203, 4442 and 4473. Partial coverage for 4206 (46/52), 4298 (46/52), 4522 (46/52) is retained. Whole-root coverage is 7,127/7,233 (106 remain).

- 2026-12-26 15:29 UTC: residual T3 checks close root 4298. Whole-root coverage is 7,128/7,233 (105 remain).

- 2026-12-26 15:46 UTC: rebuilt and hash-verified bank/census; direct replay closes root 4522. Partial coverage for 4206 (48/52), 4525 (22/52), 4538 (51/52), 4539 (6/52) is retained. Whole-root coverage is 7,129/7,233 (104 remain).

- 2026-12-26 15:54 UTC: direct audits close roots 4538 and 4639. Partial coverage for 4578 (48/52), 4579 (25/52), 4599 (40/52), 4600 (7/52), 4659 (20/52) is retained. Whole-root coverage is 7,131/7,233 (102 remain).

- 2026-12-26 16:17 UTC: clean rebuild matched both hashes. Direct audits close 4578, 4881 and 4885. Partial coverage for 4660 (2/52), 4889 (51/52), 4892 (28/52) retained. Whole-root coverage is 7,134/7,233 (99 remain).

- 2026-12-26 16:26 UTC: direct audits close 4889 and 5318. Partial coverage for 5179 (46/52), 5182 (44/52), 5196 (46/52), 5241 (7/52), 5321 (51/52) retained; 4943 yielded no exact keys. Whole-root coverage is 7,136/7,233 (97 remain).

- 2026-12-26 16:33 UTC: direct audits close 5179, 5182, 5196 and 5321. Partial coverage for 5393 (46/52), 5440 (7/52) retained. Whole-root coverage is 7,140/7,233 (93 remain).

- 2026-12-26 16:36 UTC: direct replay excludes root 5393; exact partial coverage for 5506 (47/52) retained. Whole-root coverage is 7,141/7,233 (92 remain).

- 2026-12-26 16:46 UTC: direct audits close 5506, 5559, 5652, 5660 and 5670. Partial coverage for 5675 and 5691 (46/52 each) retained. Whole-root coverage is 7,146/7,233 (87 remain).

- 2026-12-26 16:56 UTC: direct audits close 5675; partial coverage for 5691 (51/52), 5873 (46/52), 5876 (46/52), 5881 (51/52), 5882 (21/52), and 5913 (51/52) retained. Whole-root coverage is 7,147/7,233 (86 remain).

- 2026-12-26 17:04 UTC: residual direct audits close 5873, 5876, 5881 and 5913. Root 5691 still lacks T3/2; interrupted computation receives no credit. Whole-root coverage is 7,151/7,233 (82 remain).

- 2026-12-26 17:16 UTC: direct audit closes 5924; exact partial coverage for 5914 (48/52), 5968 (44/52), 6104 (49/52), 6107 (47/52), 6111 (51/52) is retained. Root 5969 yielded no exact keys. Whole-root coverage is 7,152/7,233 (81 remain).

- 2026-12-26 17:23 UTC: direct audits close 5914, 6104, 6107 and 6111. Partial coverage for 6159 (24/52), 6253 (51/52) is retained. Whole-root coverage is 7,156/7,233 (77 remain).

- 2026-12-26 17:26 UTC: direct replay excludes root 6253; partial coverage for 6256 (46/52) and 6340 (47/52) is retained. Whole-root coverage is 7,157/7,233 (76 remain).

- 2026-12-26 17:34 UTC: direct audits close 6256, 6340 and 6637. Partial coverage for 6395 (20/52), 6471 (51/52), 6494 (44/52), 6639 and 6643 (46/52 each) is retained. Whole-root coverage is 7,160/7,233 (73 remain).

- 2026-12-26 17:36 UTC: direct replay excludes 6471; partial coverage for 6644 (26/52) and 6645 (46/52) retained. Whole-root coverage is 7,161/7,233 (72 remain).

- 2026-12-26 17:44 UTC: Completed all missing T3 first-choice replays for roots 6494, 6639, 6643 and 6645. Combined and audited the full 52-choice ledgers for each; all have terminal depth zero. Whole-root coverage is 7,165/7,233 (68 remain).

- 2026-12-26 17:54 UTC: Rebuilt the bank and census with matching hashes. Completed exact first-choice coverage for roots 6644 and 6658 (52/52 each); the direct auditor emits terminal-zero rows. Additional exact partial coverage: 6659 (31/52), 6699 (6/52), 6703 (6/52), 6704 (2/52). Whole-root coverage is 7,167/7,233 (66 remain).

- 2026-12-26 18:05 UTC: Added exact partial first-choice replays for 6659 (45/52), 6699 (19/52), 6703 (33/52), 6704 (4/52), 6747 (51/52) and 6768 (46/52). Capped or unstarted choices are not credited. Whole-root coverage remains 7,167/7,233 (66 remain).

- 2026-12-26 18:14 UTC: Completed the missing first choices of roots 6747 and 6768; both complete 52-choice ledgers pass the direct auditor with terminal-zero rows. Root 6703 advances to 46/52 and 6824 to 7/52. Capped probes at 6659 and 6823 are not credited. Whole-root coverage is 7,169/7,233 (64 remain).

- 2026-12-26 18:25 UTC: All 52 exact first-choice rows for root 6930 passed the complete direct audit (terminal zero); the enclosing timeout did not invalidate the completed rows. Other partial advances: 6659 (48/52), 6703 (50/52), 6823 (9/52), 6925 (51/52). No new exact rows for 6824. Whole-root coverage is 7,170/7,233 (63 remain).

- 2026-12-26 18:35 UTC: Completed all 52 choices for 6925 and 7089; direct audit emits terminal-zero rows for both. Exact partial advances: 6703 (51/52), 6659 (49/52), 6953 (36/52), 7025 (4/52), 7026 (2/52). Whole-root coverage is 7,172/7,233 (61 remain).

- 2026-12-26 18:44 UTC: Exact full 52-choice replays for 6953 and 7120 pass the direct auditor. Partial exact ledgers: 7150 (49/52), 7153 (40/52), 7219 (46/52), 7224 (9/52). Same-root symmetry provides no missing keys for 6659 or 6703; the longer 6703 T3/2 probe remained incomplete. Whole-root coverage is 7,174/7,233 (59 remain).

- 2026-12-26 18:53 UTC: Clean rebuild and matching bank/census hashes. Complete direct audit of roots 7150, 7153, 7219 gives terminal-zero rows. The remaining 6703 T3/2 choice was partitioned over the second-bank index: 180 exact slices cover [0,3600000), of [0,7954067). Partial slices are not whole-root credit. Whole-root coverage is 7,177/7,233 (56 remain).

- 2026-12-26 19:05 UTC: Additional exact first-choice coverage: 7224 (44/52), 6699 (23/52), 6704 (13/52). Root 6703 T3/2 second-bank ledger adds 129 exact slices [5000000,7580000), in addition to [0,3960000). Reverse ordering is rejected by the verifier; no credit for that attempt. Whole-root coverage remains 7,177/7,233 (56 remain).

- 2026-12-26 19:14 UTC: Completed the missing mid-range and tail intervals for root 6703 T3/2, then exact singleton [7595997,7595998). The 400-slice second-bank partition covers [0,7954067) with no gap or overlap. Direct auditor with the separate second ledger credits the missing first choice and emits terminal-zero whole-root row. 7224 advances to 50/52 (missing T3/0 and T3/1). Whole-root coverage is 7,178/7,233 (55 remain).

- 2026-12-26 19:25 UTC: Clean rebuild and matching bank/census hashes. Added exact first-choice rows at roots 6659 (50/52), 719 (37/52), and 1464 (31/52). Same-root equivalence found no missing keys in these three roots or 7224. Capped/incomplete 7224 probes have no credit. Whole-root coverage remains 7,178/7,233 (55 remain).

- 2026-12-26 19:34 UTC: Prioritized near-complete older roots. Root 5968 now has all 52 exact first-choice rows and passes terminal-zero direct audit. Root 4206 advances to 50/52 and 4599 to 51/52; 5691 T3/2 remains incomplete. No same-root symmetry transfers were available. Whole-root coverage is 7,179/7,233 (54 remain).

- 2026-12-26 19:35 UTC: Root 4599's missing T3/2 first choice excluded via 398 exact second-bank slices, covering [0,7954067) without gaps. Direct auditor credits the separate second ledger and emits terminal-zero whole-root row. Whole-root coverage is 7,180/7,233 (53 remain).

- 2026-12-26 19:44 UTC: Replaced several capped whole-choice checks with exact second-bank partitions. Recorded 5691 T3/2 [0,7300000), 4206 T3/3 [0,7180000), 4206 T3/2 [0,5720000), 6659 T3/3 [0,5720000), and 6659 T3/2 [0,2460000). Each is independently audited and partial; no whole-root credit. Whole-root coverage remains 7,180/7,233 (53 remain).

- 2026-12-26 19:53 UTC: Root 5691's final three second-bank singletons are exact. The complete 403-slice T3/2 partition gives a terminal-zero whole-root row via the direct auditor. Root 4206 T3/3 now has just singleton [7595997,7595998) outstanding. Root 4206 T3/2 and root 6659 T3/3 each have eight outstanding singleton indices. Whole-root coverage is 7,181/7,233 (52 remain).

- 2026-12-26 20:05 UTC: Root 4206's two remaining T3 choices now have exact, gap-free second-bank partitions and direct auditor credits both to give a terminal-zero whole-root row. Root 6659 T3/2 advances to [0,3760000), and T3/3 has only five singleton indices remaining. Whole-root coverage is 7,182/7,233 (51 remain).

- 2026-12-26 20:14 UTC: Completed root 6659 T3/3's final five singleton replays, yielding a gap-free exact partition. T3/2 adds 154 audited slices; missing intervals are [5729063,5729065), [6820000,7954067). No whole-root credit yet. Whole-root coverage remains 7,182/7,233 (51 remain).

- 2026-12-26 20:25 UTC: Root 6659's last eight T3/2 second-bank singletons are exact. The complete T3/2 and T3/3 partitions plus 50 direct rows pass the whole-root auditor with terminal zero. Root 7224 T3/0 and T3/1 each advance to [0,7180000), partial only. Whole-root coverage is 7,183/7,233 (50 remain).

- 2026-12-26 20:33 UTC: Root 7224 T3/0 and T3/1 complete both gap-free second-bank partitions (406 slices each). All ten isolated singleton checks passed, and the whole-root auditor credits both missing first choices against 50 exact direct rows. Whole-root coverage is 7,184/7,233 (49 remain).

- 2026-12-26 20:43 UTC: Exact partial first-choice replays advance 3886 to 49/52, 1464 to 37/52, and 4892 to 50/52. Root 719 capped with no new exact rows. Whole-root coverage remains 7,184/7,233 (49 remain).

- 2026-12-26 20:48 UTC: Root 4892's T3/2 and T3/3 partitions both cover all [0,7954067) in 398 audited slices each. The combined whole-root auditor gives terminal zero. Whole-root coverage is 7,185/7,233 (48 remain).

- 2026-12-26 20:52 UTC: All three missing first choices at root 3886 (T3/2, T3/3, T3/4) have exact second-bank partitions, each 398 slices over [0,7954067). The whole-root auditor combines them with 49 direct rows and emits terminal zero. Whole-root coverage is 7,186/7,233 (47 remain).

- 2026-12-26 21:03 UTC: Added 87 audited exact first-choice rows across four roots: 4579 (46/52), 3226 (50/52), 6159 (50/52), 6699 (37/52). Capped choices have no credit. Whole-root coverage remains 7,186/7,233 (47 remain).

- 2026-12-26 21:04 UTC: Replayed the final T4/24 and T4/38 choices at root 6159 with longer caps; both exact. The complete 52-choice direct audit gives terminal zero. Whole-root coverage is 7,187/7,233 (46 remain).

- 2026-12-26 21:14 UTC: Root 3226 T3/3 completes 398 exact second-bank slices; T3/2 covers [0,7580000) in 379 exact slices. Root 4579 advances to 49/52 through additional exact first-choice replay. Whole-root coverage remains 7,187/7,233 (46 remain).

- 2026-12-26 21:22 UTC: Root 3226 T3/2's final singleton is exact. Both second-bank partitions and 50 direct choices pass the whole-root auditor with terminal zero. Root 4579 now has 50/52 direct rows, with both missing T3/0 and T3/2 partitioned through [0,2240000), 112 exact slices each. Whole-root coverage is 7,188/7,233 (45 remain).

- 2026-12-26 21:36 UTC: Root 4579 T3/0 and T3/2 now have exact coverage of all second-bank intervals except isolated singleton indices. T3/0 has 408 exact intervals, 10 indices remain; T3/2 has 409 exact intervals, 9 remain. Interrupted short singleton attempts were not credited. Whole-root coverage remains 7,188/7,233 (45 remain).

- 2026-12-26 21:41 UTC: Root 4579 T3/0 and T3/2 both finish all remaining singleton indices, using ascending grouped exact checks and isolated heavy checks. Each partition comprises 418 gap-free exact intervals. The whole-root auditor combines these with 50 direct rows, terminal zero. Whole-root coverage is 7,189/7,233 (44 remain).

- 2026-12-26 21:45 UTC: Added 21 exact partial first-choice rows: 6704 (26/52), 6823 (11/52), 6824 (13/52); 6699 remains unchanged after capped probes. Whole-root coverage remains 7,189/7,233 (44 remain).

- 2026-12-26 21:53 UTC: Added 112 exact first-choice rows across four older roots: 4525 (50/52), 5882 (48/52), 4659 (48/52), and 6395 (49/52). Capped choices receive no credit. Whole-root coverage remains 7,189/7,233 (44 remain).

### 2026-12-26 22:05 UTC: exact second-bank partitions

Root 4525 is fully excluded: 50 direct first bridges plus complete T3/2 and T3/3 second-bank partitions (403 and 398 intervals respectively). The direct-root auditor combined both gap-free partitions with the direct ledger; its terminal depth is zero. The whole-root ledger now contains **7,190 / 7,233** starts, leaving 43. For root 6395, T3/3 and T3/4 each have 398 complete intervals; T3/2 has 400 intervals with exactly three singleton gaps at 7318903, 7318904 and 7595997. These gaps receive no exclusion credit until completed. The unrestricted range remains 5,901–5,905.

### 2026-12-26 22:16 UTC: two further whole-root exclusions

Root 6395 is excluded by combining 49 direct first bridges with complete T3/2, T3/3 and T3/4 second-bank partitions (403, 398 and 398 intervals). Root 5882 is excluded by combining 50 direct first bridges (including newly replayed T4/6 and T4/28) with complete T3/0 and T3/2 second-bank partitions (398 intervals each). Both were checked by the direct-root auditor. Whole-root coverage is **7,192 / 7,233**, leaving 41. Root 4659 has 48 direct first bridges and two complete second-bank partitions (T3/1 and T3/3); T3/0 and T3/2 have gap-free prefixes ending at second indices 6,820,000 and 6,640,000, respectively. No interrupted interval is credited. The unrestricted range remains 5,901–5,905.

### 2026-12-26 22:26 UTC: root 4659 closed

All four T3 partitions for root 4659 are complete (411, 398, 414, 398 intervals), and the direct-root auditor combined them with the 48 direct first bridges. Whole-root coverage is **7,193 / 7,233**; 40 remain. Roots 1464 and 6699 each gained one direct first-bridge exclusion (38/52 each). Root 1464 T3/5 has 74 exact second-bank intervals through index 1,480,000. Capped and incomplete intervals receive no credit. The overall range remains 5,901–5,905.

### 2026-12-26 22:36 UTC: bounded first-bridge replays

New audited first-bridge ledgers for root 1489 (47/52), 2960 (12/52), 4943 (19/52), and 5969 (18/52) contain 96 exact exclusions. Root 1489 still needs 3 0, 3 1, 3 2, 3 3, 3 4. All capped intervals are omitted and no whole-root exclusion is credited. The whole-root total remains **7,193 / 7,233**, and the unrestricted range 5,901–5,905.

### 2026-12-26 22:46 UTC: root 1489 narrowed to one singleton

Root 1489 now has 48 direct first bridges (T3/4 newly excluded), complete T3/1, T3/2 and T3/3 partitions (400, 398, 398 intervals), and 399 exact T3/0 intervals covering all second indices except [7595997,7595998). Only that singleton remains for this root. No whole-root exclusion is credited yet; coverage remains **7,193 / 7,233** and the unrestricted range 5,901–5,905.

### 2026-12-26 22:56 UTC: root 1489 excluded

The final singleton of T3/0 was replayed exactly, completing its 400-interval partition. The direct-root auditor combined 48 direct first bridges with four complete partitions (400, 400, 398, 398 intervals). Whole-root coverage is **7,194 / 7,233**, leaving 39. Bounded first-bridge passes added 6 exclusions to root 6704 (32/52), 6 to root 963 (7/52), 8 to root 1490 (9/52), and 43 to root 1738 (49/52). Root 1738 has only T3/0, T3/1 and T3/2 left. No capped first bridge is credited. Unrestricted range remains 5,901–5,905.

### 2026-12-26 23:06 UTC: root 1738 excluded

The direct-root auditor combined 49 direct first bridges with three complete 398-interval second-bank partitions for T3/0, T3/1 and T3/2, all terminal-zero. The whole-root ledger now contains **7,195 / 7,233** starts; 38 remain. Bounded first-bridge passes added 30 exact exclusions to root 1755 (32/52), 31 to root 2031 (34/52), 18 to root 2050 (19/52) and 40 to root 2136 (48/52). Root 2136 still needs 3 2, 3 3, 4 2, 4 10. No capped bridge receives credit. Unrestricted range remains 5,901–5,905.

### 2026-12-26 23:16 UTC: root 2136 excluded

Root 2136 is excluded by 50 direct first bridges and two complete 398-interval second-bank partitions for T3/2 and T3/3, verified by the direct-root auditor. Whole-root coverage is **7,196 / 7,233**, leaving 37. Further first-bridge exclusions bring root 2031 to 41/52, root 1755 to 40/52, root 2237 to 50/52 (remaining 3 2, 3 4), and root 2475 to 42/52. Capped or incomplete bridges are not credited. The overall range remains 5,901–5,905.

### 2026-12-26 23:26 UTC: root 2237 excluded

Root 2237 is excluded by 50 direct first bridges plus two complete 398-interval second-bank partitions (T3/2 and T3/4), verified by the direct-root auditor. Whole-root coverage is **7,197 / 7,233**, leaving 36. Root 2475 is now 49/52 direct; T3/0 complete (398 intervals), T3/2 verified through 5,820,000 (291 intervals), and T3/3 has 399 exact intervals except the singleton [7595997,7595998). A capped replay of that singleton receives no credit. The overall range remains 5,901–5,905.

### 2026-12-26 23:36 UTC: root 2475 excluded

Root 2475 has 49 direct first bridges and complete second-bank partitions for T3/0, T3/2 and T3/3 (398, 417, 400 intervals), including all previously outstanding singleton slices. The direct-root auditor verified terminal-zero coverage. Whole-root coverage is **7,198 / 7,233**, leaving 35. Bounded first-bridge passes added 27 exact exclusions to root 2487 (29/52), 29 to root 2797 (38/52), 30 to root 2815 (34/52), and 31 to root 2849 (33/52). Capped intervals receive no credit. The unrestricted range remains 5,901–5,905.

### 2026-12-26 23:46 UTC: root 2797 narrowed

Root 2797 now has 49/52 direct first bridges, complete T3/0 (398 intervals), and exact prefixes T3/2 through 3,960,000 (198 intervals), T3/3 through 7,580,000 (379 intervals). Roots 2815 and 2849 reached 37/52 and 35/52 direct bridges. Capped intervals receive no credit. Whole-root coverage remains **7,198 / 7,233**; unrestricted range 5,901–5,905.

### 2026-12-26 23:56 UTC: root 2797 excluded

Root 2797 is excluded by 49 direct first bridges plus complete T3/0, T3/2 and T3/3 second-bank partitions (398, 427, 400 intervals), verified by the direct-root auditor. Whole-root coverage is **7,199 / 7,233**, leaving 34. Bounded first-bridge passes added 29 exact exclusions to root 2888 (32/52), 20 to root 2889 (30/52), and 15 to root 2959 (17/52). Capped intervals receive no credit. Overall range remains 5,901–5,905.

### 2026-12-27 00:06 UTC: root 1755 narrowed

Root 1755 now has 48/52 direct first bridges. T3/3 has a complete 398-interval second-bank partition, T3/2 has 303 exact intervals through 6,060,000, T3/4 has 291 through 5,820,000, and T3/5 has 379 through 7,580,000. A longer direct pass for root 2031 added no exact bridges. Whole-root coverage remains **7,199 / 7,233**; overall range 5,901–5,905. No capped or incomplete intervals receive credit.

### 2026-12-27 00:16 UTC: root 1755 excluded

Root 1755 is excluded by 48 direct first bridges and complete T3/2, T3/3, T3/4 and T3/5 second-bank partitions (417, 398, 420, 400 intervals). The direct-root auditor verified terminal-zero coverage. Whole-root total **7,200 / 7,233**, leaving 33. Bounded first-bridge passes bring root 3373 to 37/52, root 3391 to 17/52, and root 3668 to 34/52. Capped and incomplete work receives no credit. Overall range remains 5,901–5,905.

### 2026-12-27 00:26 UTC: bounded first-bridge replays

New exact first-bridge coverage: root 3373 40/52 (+3), 3668 38/52 (+4), 3720 16/52 (+12), 3931 19/52 (+13), 4218 36/52 (+24), 4539 36/52 (+30), 4600 33/52 (+26). No capped or incomplete bridge receives credit; whole-root coverage is unchanged at **7,200 / 7,233**, and overall range 5,901–5,905.

### 2026-12-27 00:36 UTC: root 4218 narrowed

Root 4218 has 49/52 direct first bridges and complete T3/0 (398 intervals); exact second-bank prefixes T3/2 through 3,500,000 (175 intervals) and T3/3 through 7,580,000 (379 intervals). Other exact first-bridge ledgers: 4539 39/52, 4660 11/52, 5241 27/52, 5440 24/52, 5925 35/52. Whole-root coverage is unchanged at **7,200 / 7,233**; overall 5,901–5,905. No capped or incomplete bridge is credited.

### 2026-12-27 00:46 UTC: root 4218 excluded

Root 4218 is excluded by 49 direct first bridges plus complete T3/0, T3/2 and T3/3 second-bank partitions (398, 433, 400 intervals), including all isolated singleton slices. The direct-root auditor verified the whole row. Whole-root coverage is **7,201 / 7,233**, leaving 32. Additional exact first bridges bring roots 4539 and 5925 to 43/52 and 40/52 respectively. No capped intervals are credited. Overall range remains 5,901–5,905.

### 2026-12-27 00:56 UTC: root 4539 narrowed

Root 4539 now has 48/52 direct first bridges. T3/0 and T3/5 have complete 398-interval partitions. T3/3 has 399 exact intervals and one singleton gap at [7595997,7595998). T3/2 has 354 exact intervals, with isolated gaps before 6,920,000 and the uncompleted residual [6,920,000,7,954,067). Whole-root coverage is unchanged at **7,201 / 7,233**, and the unrestricted range remains 5,901–5,905. No interrupted interval is credited.

### 2026-12-27 01:06 UTC: root 4539 reduced to two singleton gaps

The T3/2 second-bank ledger now has 433 exact intervals, T3/3 has 399. In each case the sole uncovered interval is [7595997,7595998). The long singleton replays capped; neither is credited. All other first and second bridges for root 4539 are excluded. A further partition of the third-bridge choices is a candidate for exact replay of these expensive singletons. Whole-root coverage remains **7,201 / 7,233**; overall range 5,901–5,905.

### 2026-12-27 01:16 UTC: third-bridge partition for hard singletons

`d8-u48-third-series.patch` restricts the next join at depth after a fixed second-bank singleton: flattened keys 0–7 (T3), 8–51 (T4). `audit-weight-nine-eight-joins-u48-third-series.py` audits exact terminal-zero slices. The 2797 T3/3 control at singleton 7595997 was independently replayed in [0,8), [8,30), [30,52); summing downstream visit counters and counting the first two visits once exactly reproduces the previous singleton row. For root 4539, both residual singletons have all T4 keys [8,52) excluded and T3 keys 0,1 excluded. T3/2 also excludes T3 keys 4–7, leaving only 2 and 3. T3/3 leaves keys 2–7. Exact occupancy-mask normalization after the two blocks differs for the two first-bridge choices, so identical T4 counters do not justify transferring exclusions. No whole-root credit yet. Whole-root total **7,201 / 7,233**; overall range 5,901–5,905.

### 2026-12-27 01:28 UTC: root 4539 excluded by third-bridge replay and suffix equivalence

Both previously unresolved second-bank singletons are now complete. Their third key 2 suffixes have identical third target `(2,1,4,0,5,3,6)` and normalized occupied class set (142 classes), as independently verified from the pinned bank and census by `audit-weight-nine-eight-joins-u48-third-equivalence.py`. Both have the same root rank and remaining block/join resources. We directly replayed T3/2 third key 2, transferred only that exact row to T3/3 by the proved equivalence, and retained all other directly audited third slices. Both 52-key partitions are gap-free. The `audit-weight-nine-eight-joins-u48-third-aggregate.py` tool sums depths 3–9, counting depths 1–2 once, and was cross-checked on the independent 2797 control. The two second singleton rows were aggregated from these partitions, closing both second-bank ledgers; the direct-root auditor combined them and T3/0 and T3/5 with 48 direct first bridges. Whole-root coverage is **7,202 / 7,233**, leaving 31. Overall range remains 5,901–5,905.

### 2026-12-27 01:36 UTC: further bounded first-bridge exclusions

Root 5925 is now 42/52 direct; 6823 22/52, 6824 28/52, 7025 8/52, and 7026 10/52. No additional normalized root is excluded. Whole-root coverage remains **7,202 / 7,233**, overall range 5,901–5,905.

### 2026-12-27 01:46 UTC: root 5925 narrowed and literal blocked bridges

Root 5925 has 47 direct first bridges; T4/26 and T3/6 each have complete 398-interval second-bank partitions. T3/2, T3/3, T3/4 have prefixes through 1,920,000, 2,300,000, 1,240,000 respectively. A literal occupied-class audit across the 31 unresolved roots excluded four previously uncredited first bridges: 3391 T3/0 and T3/1, 3931 T3/1, and 6699 T3/1. The separate blocked-first ledgers preserve their provenance. No additional root closure; **7,202 / 7,233** complete, overall 5,901–5,905. No capped or incomplete bridge receives credit.

### 2026-12-27 01:56 UTC: root 5925 second-bank partitions narrowed

All three remaining second-bank partitions now cover every index except a finite singleton set. T3/2 has 437 exact intervals; T3/4 has 438; T3/3 has 483 exact intervals and only [7595997,7595998) uncovered after 49/50 singleton replays. No new root closure; **7,202 / 7,233** complete, range 5,901–5,905. Interrupted slices are not credited.

### 2026-12-27 02:06 UTC: root 5925 reduced to four singleton gaps

T3/4 is complete (495 exact intervals); T3/2 now has 490 exact intervals and only 7318904, 7595996, 7595997 uncovered. T3/3 still has only 7595997 uncovered. All other branches for this root are excluded. Capped singleton attempts are not credited. The whole-root count remains **7,202 / 7,233** and unrestricted range 5,901–5,905.

### Root 5925: final second-index split (2026-12-27 UTC)

Isolated exact replays excluded T3/2 second indices 7318904 and 7595996; the only remaining second index for both T3/2 and T3/3 is 7595997. At that index the third-join ledgers now cover `[0,2)` and `[4,52)` with terminal zero, independently for both first joins. Third keys 2 and 3 remain unclosed. The root is not yet excluded. A preliminary literal mask replay finds equal third targets and occupied class sets for T3/2 versus T3/3 at each remaining key; this is not counted until the exact suffix checks and a scoped equivalence verifier are published.

### Root 5925 excluded (2026-12-27 UTC)

The direct T3/2 third keys 2 and 3 at second index 7595997 completed with terminal zero. `audit-weight-nine-eight-joins-u48-5925-third-equivalence.py` reconstructs the two first-join paths and verifies equality of their occupied cyclic-class sets and third target for each key independently. Thus the corresponding T3/3 suffixes have exactly the same future constraints (same resources, join types and remaining joins); the two transferred rows are equivalence-derived, not independently searched. The T3/2 and T3/3 third ledgers cover all 52 keys; `audit-weight-nine-eight-joins-u48-third-aggregate.py` gives the final second-index row for each. The root auditor checked the 47 direct first joins plus all five complete secondary ledgers, including the T4/26 ledger, and emitted the terminal-zero root row now in the main ledger. Coverage is 7,203/7,233; 30 roots remain. No unrestricted bound change.

### Root 2031 excluded (2026-12-27 UTC)

The 41 direct first joins and 11 full second-index ledgers cover all 52 first joins. For each of T3/2 and T3/3, second index 7595997 was the final gap. All 52 third keys were directly replayed for T3/2; T3/3 keys 0 and 8–51 were directly replayed and keys 1–7 were derived using `audit-weight-nine-eight-joins-u48-2031-third-equivalence.py`. It checks the exact same third target, occupied cyclic-class set and blocked flag, with zero continuation when blocked, and validates the corresponding exact source slice. The two third ledgers aggregate to the missing second-index rows; all eleven second ledgers are gap-free and terminal-zero. The direct auditor emitted the final root row. Coverage: 7,204 of 7,233 roots, 29 remaining; no unrestricted bound change.

### Root 3373 excluded (2026-12-27 UTC)

The 40 direct first joins and 12 full second-index ledgers cover all 52 first joins. For each of T3/2 and T3/3, second index 7595997 was the final gap. All 52 third keys were directly replayed for T3/2; T3/3 keys 8–51 were independently replayed and keys 0–7 were derived using `audit-weight-nine-eight-joins-u48-3373-third-equivalence.py`. The exact third target, occupied cyclic-class set and blocked flag agree for each key; the verifier validates the corresponding source slice and requires zero continuation when blocked. The third ledgers aggregate to the last second-index rows, and the root auditor checked every complete ledger and emitted the terminal-zero root row. Coverage: 7,205 of 7,233 roots, 28 remaining; no unrestricted bound change.

### Root 6699 excluded (2026-12-27 UTC)

The 39 first-join rows and 13 gap-free second-index ledgers cover all 52 first joins, including the previously literally blocked T3/1. For T3/3, the final second index 7595997 was subdivided and all 52 third keys independently replayed. The literal checker `audit-weight-nine-eight-joins-u48-6699-third-equivalence.py` verifies the corresponding T3/2 suffix state for **every** third key (both T3 and T4): identical target, exact occupied cyclic-class set and blocked flag, with matching remaining depletion and join counts. It validates the complete source interval partition and emits the equivalence-derived target rows; no duplicate search was credited as independent. Both complete third partitions aggregate to the last second rows. The root auditor checked all direct and second ledgers and emitted the terminal-zero root row. Coverage: 7,206 of 7,233, 27 remaining; no unrestricted bound change.

### Root 1464 excluded (2026-12-27 UTC)

The 38 direct rows and 14 gap-free second-index ledgers cover all 52 first joins. At the last second index 7595997, T3/3 was independently replayed over all 52 third keys, including the expensive singleton keys 4 and 5. `audit-weight-nine-eight-joins-u48-1464-third-equivalence.py` verifies the corresponding T3/2 suffix state for each T3 and T4 third key (exact target, occupied cyclic-class set, blocked flag and remaining resources), checks complete source coverage and emits derived rows. Both third partitions aggregate to the final second-index rows. The root auditor checked all first/second coverage and emitted the terminal-zero root row. Coverage: 7,207 of 7,233, 26 remaining; no unrestricted bound change.

### Root 3668 excluded (2026-12-27 UTC)

The 38 direct first-join rows and 14 complete second-index ledgers (nine T4, five T3) cover all 52 first bridges. Each secondary partition comprises 398 exact contiguous intervals through 7,954,067 with terminal count zero. The T3/0 and T3/1 prefixes were resumed from their exact completed endpoints; capped intervals were not credited until fully replayed. The direct root auditor checked every ledger and emitted the terminal-zero root row. Coverage: 7,208 of 7,233 roots, 25 remaining; no unrestricted bound change.

### Root 719 excluded (2026-12-27 UTC)

The 37 direct rows and 15 complete second-index ledgers cover all 52 first joins (11 T4 and four T3 secondary replays). At second index 7318904 the two T3/2 and T3/3 third partitions were independently replayed over all 52 keys, including expensive key 2. At second index 7595997, T3/3 was independently replayed over all 52 third keys; `audit-weight-nine-eight-joins-u48-719-third-equivalence.py` verifies exact equality of all 52 corresponding T3/2 suffix states (target, occupied cyclic-class set, blocked flag and remaining resources). T3/2 keys 8–18 were also independently replayed and agree; the other rows are equivalence-derived. The third aggregators emitted the final second-index rows and the root auditor verified all 52 first bridges and emitted the terminal-zero root row. Coverage: 7,209 of 7,233, 24 remaining; no unrestricted bound change.

### Root 2815 excluded (2026-12-27 UTC)

The 37 direct rows and 15 complete second-index ledgers cover all 52 first joins. At second index 7318904, the T3/4 singleton independently completed. At second index 7595997, T3/5 was independently replayed over all 52 third keys, including expensive key 4. `audit-weight-nine-eight-joins-u48-2815-third-equivalence.py` verifies exact equality of all 52 corresponding T3/4 suffix states (actual target, occupied cyclic-class set, blocked flag and remaining resources). T3/4 third keys 8–51 had independently replayed and agreed; keys 0–7 are equivalence-derived. Both third partitions aggregate to the final second-index rows. The root auditor checked all 52 first choices and emitted the terminal-zero root row. Coverage: 7,210 of 7,233, 23 remaining; no unrestricted bound change.

### Root 2849 excluded (2026-12-27 UTC)

The 35 direct rows and 17 complete second-index ledgers cover all 52 first joins (13 T4 and four T3). The T3/2 singleton at second index 7318904 independently completed all 52 third keys, including expensive key 2. At second index 7595997, T3/3 independently replayed all 52 third keys; `audit-weight-nine-eight-joins-u48-2849-third-equivalence.py` verifies exact equality of all 52 T3/2 suffix states (actual target, occupied cyclic-class set, blocked flag and remaining resources), validates the complete source ledger, and emits equivalence-derived T3/2 rows. Both third partitions were aggregated into the remaining second-index rows. The root auditor checked all 52 first choices and emitted the terminal-zero root row. Coverage: 7,211 of 7,233, 22 remaining; no unrestricted bound change.

### Root 4600 closure

Root 4600 (bank offset 5729064) is excluded by the exact direct-root auditor: 33 direct first choices and 19 complete second-bank partitions. The last T3/2 gap at 7318904 is covered by independent third intervals. T3/3 at 7595997 is covered by 52 independently replayed third choices, and the scoped `audit-weight-nine-eight-joins-u48-4600-third-equivalence.py` verifies all 52 corresponding T3/2 suffix states, including normalized occupied masks and blocked flags, before deriving its third ledger. Both complete second ledgers pass the direct-root auditor. Global replay ledger: 7,212 of 7,233 roots excluded, 21 remaining. This is a restricted U48 family, not a proof excluding all 5,901-play playlists.

### Root 2888 closure

Root 2888 (bank offset 3853171) was excluded with 32 direct first choices and 20 exact second-bank partitions, covering all 52 first choices. T3/2's terminal range was divided into disjoint intervals with the hard singleton at 7595997 independently replayed. All ledgers were fetched from main and passed the exact direct-root auditor. Global replay ledger: 7,213 of 7,233 roots excluded, 20 remaining, within the restricted U48 family.

### Root 6704 closure (2026-12-27 UTC)

Root 6704 (bank offset 7191210) is excluded by the exact direct-root auditor: 32 direct first choices and 20 complete second-index partitions, covering all 52 first choices. The most expensive singleton second indices were divided by third bridge, then by third-block bank index and, where necessary, fourth bridge. Each refinement was tested against a complete independently replayed control; the aggregate auditors enforce gap-free coverage and terminal-zero counts. At second index 7595997, third key 2, the last two third-block choices (7191210 and 7595997) of T3/2 have exactly the same end permutation and occupied cyclic-class set as their T3/3 counterparts; the scoped `audit-weight-nine-eight-joins-u48-6704-t3-2-3-third-block-equivalence.py` verifies literal replay, the pinned bank and census, remaining resources and exact source rows. All other T3/2 rows were independently replayed. The complete 20 secondary ledgers and direct ledger were fetched from main and passed the root auditor. Global replay ledger: 7,214 of 7,233 roots excluded, 19 remaining in the restricted U48 family. The unrestricted minimum remains in 5,901–5,905.

### Root 2889 closure (2026-12-27 UTC)

Root 2889 (bank offset 3853172) is excluded by the exact direct-root auditor: 30 direct first choices and 22 gap-free second-bank partitions (18 T4 and four T3), covering all 52 first choices. The expensive second-index cases were subdivided by third bridge, third-block bank index and fourth bridge. For the final T3/3 second index 7595997, all third keys were independently replayed or aggregated from complete nested partitions, including the fourth-bridge partition for third key 2 and block 7595997. The scoped `audit-weight-nine-eight-joins-u48-2889-third-equivalence.py` verifies all 52 corresponding T3/2 suffix states (actual target, exact normalized occupied cyclic-class set, blocked flag, same depletion and join counts). It validates complete source intervals and derives the T3/2 rows, consistent with its independently replayed first interval. The last T3/2 second index 7318904 was independently closed using exact third-block partitions for keys 0, 1 and 2. All 22 second ledgers and the direct ledger were fetched from main and passed the root auditor. Global ledger: 7,215 of 7,233 roots excluded, 18 remaining in the restricted U48 family. The unrestricted minimum remains in 5,901–5,905.

### Root 2487 closure (2026-12-28 UTC)

Root 2487 (bank offset 3529018) is excluded by the exact direct-root auditor: 29 direct first choices and 23 gap-free second-bank partitions (18 T4 and five T3), covering all 52 first choices. For T3/3 second index 7595997, all third keys independently replayed or aggregated from complete block partitions for keys 2 and 3. The scoped `audit-weight-nine-eight-joins-u48-2487-third-equivalence.py` checks all 52 corresponding T3/2 suffix states (actual target, normalized occupied cyclic-class set, blocked flag, matching depletion and join counts) and complete exact source intervals. T3/2 at second index 7318904 was independently closed by the full third-block partition for key 4 and direct third intervals for every other key. All 23 secondary ledgers and direct ledger were fetched from main and pass the root auditor. Global ledger: 7,216 of 7,233 starts excluded, 17 remaining in restricted U48. Unrestricted minimum remains 5,901–5,905.

### Root 6824 closure (2026-12-28)

All 52 first joins are now excluded: 28 direct first-coverage rows and 24 complete second-bank ledgers. The direct-root auditor checked the census and every gap-free second partition. The T3/2 second index 7595997 was derived using the separately checked literal equivalence of all 52 normalized suffix states with the complete T3/3 third ledger. The final T3/2 second index 7318904 was resolved by complete third and third-block partitions. The aggregate has terminal depth 9 equal to zero. The replayed-root ledger is now 7,217/7,233, leaving 16 normalized starts: 963, 1490, 2050, 2959, 2960, 3391, 3720, 3931, 4660, 4943, 5241, 5440, 5969, 6823, 7025, 7026. This is scoped to U48; the unrestricted length interval remains 5,901–5,905.

### Root 5241 closure (2026-12-28)

The direct-root auditor confirms all 52 first joins: 27 direct rows and 25 gap-free second-bank ledgers. Both T3/2 and T3/3 singleton gaps were independently replayed exactly, with terminal depth 9 equal to zero. The replayed-root ledger is now 7,218/7,233, leaving 15 normalized starts: 963, 1490, 2050, 2959, 2960, 3391, 3720, 3931, 4660, 4943, 5440, 5969, 6823, 7025, 7026. The unrestricted length interval remains 5,901–5,905.

### Root 5440 closure (2026-12-28)

The direct-root auditor confirms all 52 first joins: 24 direct rows and 28 gap-free second-bank ledgers. Both T3/2 and T3/3 singleton gaps were independently replayed exactly, with terminal depth 9 equal to zero. The replayed-root ledger is now 7,219/7,233, leaving 14 normalized starts: 963, 1490, 2050, 2959, 2960, 3391, 3720, 3931, 4660, 4943, 5969, 6823, 7025, 7026. The unrestricted length interval remains 5,901–5,905.

### Root 6823 closure (2026-12-28)

The direct-root auditor confirms all 52 first joins: 22 direct rows and 30 gap-free second-bank ledgers. The T3/1 singleton at second index 7595997 was independently replayed across all 52 third keys, including complete third-block partitions for keys 2 and 3. `audit-weight-nine-eight-joins-u48-6823-third-equivalence.py` checks literal equality of the actual third targets, normalized occupied cyclic-class sets and blocked flags, with the same remaining resources, for all 52 corresponding T3/0 and T3/1 suffix states. The T3/0 derived rows match every independently replayed source interval. Both third aggregations fill the final singleton second-index gaps. All ledgers were fetched from main and the root auditor emitted terminal depth 9 equal to zero. The replayed-root ledger is now 7,220/7,233, leaving 13 normalized starts: 963, 1490, 2050, 2959, 2960, 3391, 3720, 3931, 4660, 4943, 5969, 7025, 7026. The unrestricted length interval remains 5,901–5,905.

### Root 3931 closure (2026-12-28)

All 52 first joins are excluded by the direct-root auditor, with 20 direct first choices and 32 complete second-bank partitions. The last T3/2 second index 7318904 independently completed through third and third-block partitions. T3/3 second index 7595997 independently completed all 52 third keys, including full third-block partitions for keys 2 and 3. `audit-weight-nine-eight-joins-u48-3931-third-equivalence.py` checks all 52 corresponding T3/2 suffix states (actual target, exact normalized occupied cyclic-class set, blocked flag and equal remaining resources) and verifies the complete source ledger before deriving its exact third rows. All 32 complete second ledgers and direct rows were fetched from main and the root auditor emitted terminal depth 9 equal to zero. The replayed-root ledger is now 7,221/7,233, leaving 12 normalized starts: 963, 1490, 2050, 2959, 2960, 3391, 3720, 4660, 4943, 5969, 7025, 7026. The unrestricted length interval remains 5,901–5,905.

### Root 2050 closure (2026-12-28)

The direct-root auditor confirms 52 exact first joins: 19 direct rows and 33 gap-free second-bank ledgers. T3/3 second index 7595997 was independently completed using third joins and third-block partitions; key 2's final block index 7595997 was excluded across all 52 fourth joins. The scoped `audit-weight-nine-eight-joins-u48-2050-third-equivalence.py` verifies equality of all 52 actual third targets, normalized occupied cyclic-class masks and blocked flags against the complete source ledger, then derives the corresponding T3/2 third rows. T3/2 second index 7318904 was independently excluded across all 52 third keys using full block partitions for keys 2 and 3. All complete second ledgers and direct rows were fetched from main; the root auditor emitted terminal depth 9 equal to zero. The replayed-root ledger is now 7,222/7,233, leaving 11 normalized starts: 963, 1490, 2959, 2960, 3391, 3720, 4660, 4943, 5969, 7025, 7026. The unrestricted length interval remains 5,901–5,905.

### Root 3391 closure (2026-12-28)

All 52 first joins are excluded: 19 direct first-choice rows and 33 gap-free second-bank ledgers. T3/2 second indices 5729064 and 7318904 were independently closed by third and third-block coverage. T3/3 second index 7595997 independently completed all third keys; key 2's final block index 7595997 was excluded over all 52 fourth joins. The scoped `audit-weight-nine-eight-joins-u48-3391-third-equivalence.py` verifies exact equality of all 52 actual third targets, normalized occupied masks and blocked flags for the corresponding T3/2 suffixes against the complete source ledger, deriving the remaining T3/2 rows. All complete second partitions and direct rows were fetched from main and the direct-root auditor emitted terminal depth 9 equal to zero. The replayed-root ledger is now 7,223/7,233, leaving 10 normalized starts: 963, 1490, 2959, 2960, 3720, 4660, 4943, 5969, 7025, 7026. The unrestricted length interval remains 5,901–5,905.

### Root 4943 closure (2026-12-28)

All 52 first joins are excluded by the direct-root auditor combining 19 direct rows with 33 gap-free second-bank ledgers. T3/2 second index 7318904 is covered by all 52 third keys. T3/3 second index 7595997 is covered by direct third partitions and complete block partitions for third keys 0 and 1. The scoped `audit-weight-nine-eight-joins-u48-4943-third-equivalence.py` checks all 52 exact corresponding targets, normalized occupied cyclic-class masks and blocked flags, then derives T3/2 rows from the complete source ledger. All direct and second ledgers were fetched from main, and terminal depth 9 is zero. The replayed-root ledger now contains 7,224/7,233 starts, leaving 9: 963, 1490, 2959, 2960, 3720, 4660, 5969, 7025, 7026. The unrestricted length interval remains 5,901–5,905.

### Root 5969 closure (2026-12-28)

The direct-root auditor combines 18 exact direct first-choice rows and 34 gap-free second-bank ledgers to exclude all 52 first joins. T3/3 second index 7595997 is excluded by the full third-key census, with keys 0 and 1 completed by block partitions and key 0's hard block 7595997 by all fourth joins. The scoped `audit-weight-nine-eight-joins-u48-5969-third-equivalence.py` verifies identical targets, normalized masks, and blocked flags for all 52 corresponding T3/2 suffixes against the complete source ledger, then derives the T3/2 third rows. T3/2 second index 7318904 independently completes all third keys including the entire block census for key 4. All direct and second ledgers were fetched from main; terminal depth 9 is zero. The replayed-root ledger now contains 7,225/7,233 starts, leaving 8: 963, 1490, 2959, 2960, 3720, 4660, 7025, 7026. The unrestricted length interval remains 5,901–5,905.

### Root 2959 closure (2026-12-28)

All 52 first joins are excluded by the direct-root auditor, with 17 direct rows and 35 gap-free second-bank ledgers. For second index 7595997, the T3/1 and T3/3 third-key partitions were independently replayed, each excluding all 52 keys. The scoped checkers `audit-weight-nine-eight-joins-u48-2959-third-equivalence01.py` and `audit-weight-nine-eight-joins-u48-2959-third-equivalence23.py` verify literal equality of the actual third targets, normalized occupied cyclic-class sets, blocked flags and resource profiles, deriving the exact T3/0 and T3/2 third rows respectively. All 35 second ledgers and direct rows were fetched from main; the root auditor emitted terminal depth 9 zero. The replayed-root ledger contains 7,226/7,233 normalized starts, leaving seven: 963, 1490, 2960, 3720, 4660, 7025, 7026. The unrestricted length interval remains 5,901–5,905.

### Root 3720 closure (2026-12-28)

The direct-root auditor combines 16 audited direct first choices and 36 gap-free second-bank partitions. The corresponding first choices T3/1 and T3/3 were independently replayed at second index 7595997, each excluding all 52 third keys; the scoped `audit-weight-nine-eight-joins-u48-3720-third-equivalence01.py` and `audit-weight-nine-eight-joins-u48-3720-third-equivalence23.py` prove equality of the actual third targets, normalized occupied class sets, blocked flags and remaining resources for their respective T3/0 and T3/2 suffix states. The last second index 7318904 was independently replayed in both T3/0 and T3/2 across all 52 third keys. All ledgers were fetched from main, and the root auditor emitted terminal depth 9 equal to zero. The replayed-root ledger contains 7,227/7,233 normalized starts, leaving six: 963, 1490, 2960, 4660, 7025, 7026. The unrestricted length interval remains 5,901–5,905.

### Root 2960 closure (2026-12-29)

The direct-root auditor combines 12 exact direct first choices and 40 gap-free second-bank partitions, covering all 52 first joins. Both T3/2 and T3/3 second indices 7191210 and 7318904 were independently excluded using complete third-key and nested block ledgers. The T3/3 second index 7595997 is excluded across all 52 third keys, including full block partitions for keys 0 and 1 and independently replayed final singleton blocks. The scoped `audit-weight-nine-eight-joins-u48-2960-third-equivalence23.py` verifies equality of all 52 actual third targets, normalized occupied cyclic-class sets and blocked flags, with identical remaining resources, then derives the T3/2 third rows; every previously directly replayed T3/2 row matches. Both complete second ledgers and all other partitions were fetched from main and the direct-root auditor emitted terminal depth 9 equal to zero. The replayed-root ledger contains 7,228/7,233 starts, leaving five: 963, 1490, 4660, 7025, 7026. This is scoped to U48; the unrestricted length interval remains 5,901–5,905.

### Root 4660 closure (2026-12-29)

All 52 first joins are excluded by the direct-root auditor combining 22 exact direct rows with 30 gap-free second-bank ledgers. T3/3 second index 7595997 was fully replayed across all 52 third keys, including complete third-block partitions for keys 2, 3, 28 and 41. The scoped `audit-weight-nine-eight-joins-u48-4660-third-equivalence23.py` verifies equality of all 52 actual third targets, normalized occupied cyclic-class sets, blocked flags and remaining resources, deriving the exact T3/2 third ledger at that index. T3/2 second indices 3853172, 5825943 and 7318904 were independently excluded by complete third-key partitions, with the final third-key 2 block 7595997 directly replayed. All direct and second ledgers were fetched from main; the root auditor emitted terminal depth 9 zero. The replayed-root ledger contains 7,229/7,233 normalized starts, leaving four: 963, 1490, 7025, 7026. This is scoped to U48; the unrestricted length interval remains 5,901–5,905.

### Root 7026 partial coverage (2026-12-29)

The literal normalized first-join checker `audit-weight-nine-eight-joins-u48-7026-first-equivalence.py` identifies 26 pairs of first choices with identical occupied cyclic-class masks after relabeling, blocked flags and remaining resources. The direct-root auditor combines 11 exact direct first rows, 18 gap-free T4 second-bank partitions, and 19 derived partner rows, covering 48 of 52 first choices (24 of 26 pairs). In particular T4/38 is complete across 7,954,067 bank indices. Its final second index 7595997 was partitioned across all third keys, including the full nested block partition for key 2. The scoped `audit-weight-nine-eight-joins-u48-7026-t4-38-second-7595997-equivalence.py` verifies the four exact third-choice pairs; the source and derived third rows are separately identified in the derived ledger. Only T3 pairs (0,1) and (2,4) remain for root 7026; no root exclusion is claimed yet. The global replayed-root ledger remains 7,229/7,233 and the unrestricted length interval remains 5,901–5,905.

### Root 7026: T3/2 and T3/4 excluded (2026-12-29 UTC)

The T3/2 second-bank ledger is gap-free across all 7,954,067 indices, with zero terminal depth-9 visits. The last second index 2309598 was completed across all 52 third keys; its final nested blocks were directly partitioned across all 52 fourth choices. The direct-root auditor aggregates the 11 direct first rows, 18 complete T4 second ledgers and complete T3/2 second ledger. The literal first-equivalence checker verifies all 26 pairs and derives the additional T3/4 partner, matching every previously credited derived row. There are now 50 of 52 first choices excluded (25 of 26 pairs). T3/0 and its relabeling partner T3/1 remain; T3/0 has 306 second-bank indices not yet excluded. Global U48 coverage is still 7,229/7,233 normalized starts, and the unrestricted length interval remains 5,901–5,905.

### Root 7026: paired third-partition workers (2026-12-29 UTC)

The remaining T3/0 second-bank ledger has 23 unexcluded indices. `d8-u48-two-third.patch` applies to `second-u48-dual-nested.cpp` and routes an additional fixed-second third plan through `THIRD_PARALLEL_PLAN_ALT` and `THIRD_PARALLEL_KEY_ALT`, requiring distinct parallel workers; the search and node-cap rollback are unchanged. With primary key 0 and alternate key 1, the exact replay controls (second 3853172 and 3979067 respectively, third interval [0,1)) matched the earlier literal rows. The scheduler and third-series auditors checked both workers against the pinned bank/census. The T3/0 ledger at second 3853172 now covers 50/52 keys (keys 2 and 3 capped, requiring nested block partitions); T3/0 second 4509990 covers 2/52; T3/1 second 3979067 covers 44/52. Unfinished intervals receive no exclusion credit. No additional whole second index or root is excluded in this pass. The unrestricted length interval remains 5,901–5,905.

### Root 7026 excluded (2026-12-30 UTC)

The final T3/0 partition is gap-free over all 7,954,067 second-bank indices. Second 7318904 and second 7595997 were completed across all 52 third choices. At the final third block 7595997, 28 independently replayed fourth keys and 24 derived keys exhaust the 52 choices; the [literal fourth-equivalence auditor](audit-weight-nine-eight-joins-u48-7026-t3-0-second-7595997-fourth-equivalence.py) verifies 26 normalized mask pairs and two independent controls, including a nontrivial one. The complete third0 block partition and third-equivalence checker yield the full second-index row. The first-equivalence verifier matches all previous derived rows and derives T3/1 from the complete T3/0 partition. The independent direct-root auditor combines 11 direct first rows, 20 complete second-bank partitions (18 T4, 2 T3), and 21 exact derived partners, giving all 52 first choices and terminal depth 9 zero. The [replayed-root ledger](weight-nine-eight-joins-u48-replayed-roots.tsv) now contains **7,230/7,233** normalized starts; only roots 963, 1490 and 7025 remain. Unrestricted length bounds remain 5,901–5,905.

### Root 963 excluded (2026-12-30 UTC)

The independent direct-root auditor combines seven direct first rows and 47 complete second-bank partitions, with two independent T4 controls also present in the direct ledger. All 52 first choices are covered. At second index 7595997, the exact third-mask relabeling auditors for [T3/2 and T3/3](audit-weight-nine-eight-joins-u48-963-third-equivalence23.py) and [T3/4 and T3/5](audit-weight-nine-eight-joins-u48-963-third-equivalence45.py) verify all 52 corresponding suffix states and four independently replayed controls each. The [T4 parallel selector patch](d8-u48-t4-parallel.patch) reuses the initialized bank for two T4 sweeps, matching the independently computed direct T4/6 and T4/7 visit vectors. All gap-free partitions were fetched from main and terminal depth 9 is zero. The [replayed-root ledger](weight-nine-eight-joins-u48-replayed-roots.tsv) now contains **7,231/7,233** normalized starts; only roots 1490 and 7025 remain. The unrestricted length interval remains 5,901–5,905.

### Root 1490 excluded (2026-12-30 UTC)

The independent direct-root auditor combines nine direct first rows and 44 complete second-bank partitions, including the independently replayed T4/42 control also present in the direct ledger. All 52 first choices are covered. At second index 7595997, the exact third-mask relabeling auditors for [T3/2 and T3/3](audit-weight-nine-eight-joins-u48-1490-third-equivalence23.py) and [T3/4 and T3/5](audit-weight-nine-eight-joins-u48-1490-third-equivalence45.py) verify 52 corresponding suffix states and five and four independent controls respectively. The final six T4 partitions each passed 40/40 exact interval audits. All gap-free partitions were fetched from main, aggregated and checked with terminal depth 9 zero. The [replayed-root ledger](weight-nine-eight-joins-u48-replayed-roots.tsv) now contains **7,232/7,233** normalized starts; only root 7025 remains. The unrestricted length interval remains 5,901–5,905.

### Root 7025 and the U48 family excluded (2026-12-30 UTC)

The final root combines eight direct T4 first-join rows with 44 complete second-bank partitions. The nested third-mask relabeling auditor [T3/0 and T3/1](audit-weight-nine-eight-joins-u48-7025-third-equivalence01.py) at second index 7595997 matches all 52 suffix states and 50 independent replay controls. At second index 7318904 the normalized states do not match; both third-key-2 block partitions were independently replayed. The [distinct-worker patch](d8-u48-distinct-block.patch) only relaxes the common-first worker guard, and exact controls agree with the earlier common-first replay. The last four T4 tails passed every requested interval audit. All 44 gap-free partitions and eight direct first rows were fetched from main and aggregated by the independent root auditor with terminal depth 9 zero. The [complete ledger](weight-nine-eight-joins-u48-replayed-roots.tsv) now contains all **7,233/7,233** normalized starts and matches the independent ordered census. The SHA-256 and exact depth totals are pinned in [C1004](../certificates/C1004-5901-weight-nine-eight-joins-u48/STATEMENT.md). The unrestricted length interval remains 5,901–5,905.
