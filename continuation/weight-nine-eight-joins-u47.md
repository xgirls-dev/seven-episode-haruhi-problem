# Weight nine, eight long joins, U=47 (5,901 plays)

Following [C1002](../certificates/C1002-5901-weight-nine-eight-joins-u46/STATEMENT.md), U47 and U48 remain in this family. Capacity C+q+7S=48−U=1 forces S=0 and q≤1. The nine class-disjoint blocks have excess 12 and exact deficit 47; joins are seven T3 and one T4. These are necessary open-path constraints, not an unrestricted 5,901-play proof.

## Census

Regenerated cap-twelve bank: 11,031,549 rows, SHA-256 `50a10e019452ca442aba45967c9273d3f69462828bd0fedbff87ce5b6bae17c5`. The filtered bank has 7,309,927 rows. The resource/reversal census has 3,473,251 admissible starts before reversal and 9,444 normalized starts. C990 exact code and C987 independent Python auditor agree on every normalized start and order, with pinned C++ census SHA-256 `f8086d283d44e72589b82057c973b296b5809d52a9f074701326e9f2c3ce72e1`.

```sh
g++ -O3 -std=c++20 -Iresearch/dot research/dot/corridor-blocks.cpp -o banks
g++ -O3 -std=c++20 -Iresearch/dot certificates/C990-5901-weight-nine-eight-joins-u45/d8-hybrid.cpp -o exact
./banks 12 bank12.tsv
D8=1 ./exact bank12.tsv 47 census-bad >census47.txt
python3 certificates/C987-5901-weight-nine-eight-joins/audit-roots.py 47 bank12.tsv >independent47.txt
diff <(tail -n+6 census47.txt) <(head -n-1 independent47.txt)
D8=1 ./exact bank12.tsv 47 one-t4-bad 0 143 >run.out 2>run.err
python3 continuation/audit-weight-nine-eight-joins-u47-budget.py 0 143 census47.txt run.out run.err
```

## Exact progress

2026-12-24 19:34 UTC: fresh census matches both implementations. First direct exact attempt capped at 145 seconds; all starts [0,143) completed with zero terminal paths, and root 143 (bank offset 224932) was interrupted. [Exact replay ledger](weight-nine-eight-joins-u47-replayed-roots.tsv) contains only completed roots. Resume at ordinal 143, possibly use the time-budget patch with U47 explicitly permitted and audited skip handling. Overall range unchanged.

2026-12-24 19:42 UTC: Adapted [U47 budget patch](d8-u47-root-budget.patch) from U46, changing only the admitted deficit and output filename. Fresh cap-twelve bank and census checksums matched; capped-run control [0,2) exactly matched direct replay. A 180-second pass with ROOT_SECONDS=3 through [143,9444) completed 778 additional roots. Total **921/9,444**, with zero terminal counts. Skipped roots before 949: 143, 184, 186, 250, 261, 272, 286, 287, 322, 353, 368, 415, 435, 449, 553, 574, 583, 643, 651, 653, 703, 704, 773, 774, 838, 874, 913, 915. Root 949 was interrupted; resume there. All capped/incomplete roots remain uncredited.

2026-12-24 19:52 UTC: Fresh bank and census hashes matched. 210-second pass from 949 at ROOT_SECONDS=3 completed 937 further roots. Total **1,858/9,444** exact exclusions. Deferred this pass: 951, 988, 999, 1010, 1037, 1038, 1071, 1073, 1106, 1110, 1146, 1195, 1206, 1214, 1228, 1247, 1279, 1293, 1337, 1358, 1372, 1391, 1475, 1484, 1500, 1540, 1541, 1589, 1590, 1615, 1648, 1666, 1667, 1746, 1783, 1797, 1919. Root 1923 was interrupted; resume there. Overall bounds unchanged.

2026-12-24 20:02 UTC: Fresh bank and census hashes matched. 210-second pass from 1923 at ROOT_SECONDS=3 completed 1,125 further roots. Total **2,983/9,444** exact exclusions. Deferred this pass: 1923, 1935, 1956, 1984, 1996, 2069, 2078, 2165, 2171, 2176, 2223, 2253, 2254, 2322, 2323, 2388, 2399, 2510, 2522, 2573, 2641, 2650, 2726, 2732, 2736, 2770, 2790, 2825, 2826, 2893, 2986, 3033, 3052, 3076. Root 3082 was interrupted; resume there. Overall bounds unchanged.

2026-12-24 20:12 UTC: Fresh bank and census hashes matched. 210-second pass from 3082 at ROOT_SECONDS=3 completed 1,045 further roots. Total **4,028/9,444** exact exclusions. Deferred this pass: 3082, 3085, 3095, 3117, 3152, 3165, 3166, 3281, 3282, 3427, 3428, 3495, 3499, 3597, 3654, 3655, 3701, 3787, 3882, 3894, 3905, 3913, 3974, 3982, 4010, 4033, 4041, 4043, 4044, 4115, 4116, 4139. Root 4159 was interrupted; resume there. Overall bounds unchanged.

2026-12-24 20:22 UTC: Fresh bank and census hashes matched. 210-second pass from 4159 at ROOT_SECONDS=3 completed 997 further roots. Total **5,025/9,444** exact exclusions. Deferred this pass: 4237, 4239, 4315, 4331, 4393, 4451, 4462, 4471, 4493, 4535, 4536, 4589, 4604, 4615, 4703, 4713, 4754, 4755, 4756, 4818, 4858, 4931, 4940, 4980, 5001, 5002, 5035, 5092. Root 5184 was interrupted; resume there. Overall bounds unchanged.

2026-12-24 20:32 UTC: Fresh bank and census hashes matched. 210-second pass from 5184 at ROOT_SECONDS=3 completed 1,086 further roots. Total **6,111/9,444** exact exclusions. Deferred this pass: 5229, 5249, 5268, 5271, 5283, 5303, 5314, 5325, 5326, 5452, 5453, 5532, 5533, 5604, 5687, 5731, 5732, 5884, 5919, 5937, 5949, 5957, 5995, 5996, 6018, 6123, 6199. Root 6297 was interrupted; resume there. Overall bounds unchanged.

2026-12-24 20:42 UTC: Fresh bank and census hashes matched. 210-second pass from 6297 at ROOT_SECONDS=3 completed 1,262 further roots. Total **7,373/9,444** exact exclusions. Deferred this pass: 6314, 6325, 6329, 6351, 6391, 6452, 6456, 6540, 6582, 6630, 6666, 6740, 6752, 6759, 6782, 6819, 6915, 6928, 6962, 6971, 6975, 6976, 7079, 7080, 7141, 7142, 7261, 7262, 7368, 7372, 7383, 7419, 7487, 7490, 7587. Root 7594 was interrupted; resume there. Overall bounds unchanged.

2026-12-24 20:52 UTC: Fresh bank and census hashes matched. 210-second pass from 7594 at ROOT_SECONDS=3 completed 1,203 further roots. Total **8,576/9,444** exact exclusions. Deferred this pass: 7629, 7685, 7704, 7781, 7784, 7795, 7799, 7800, 7870, 7871, 7983, 7984, 7996, 7997, 8057, 8087, 8114, 8238, 8241, 8283, 8288, 8331, 8409, 8412, 8416, 8417, 8460, 8538, 8543, 8603, 8615, 8645, 8794, 8798. Root 8831 was interrupted; resume there. Overall bounds unchanged.

2026-12-24 21:05 UTC: Initial sweep reached final ordinal 9443. 591 additional exact roots, 22 deferred, total 9,167/9,444. The remaining 277 are exactly the complement of the completed ledger. Added [explicit root-list selection](d8-u47-root-list.patch) and [list auditor](audit-weight-nine-eight-joins-u47-root-list.py); the control list 0,2,5 matched direct ledger counts. The root-list mode only filters the normalized root loop; resource search and capped-root rollback remain unchanged. A 155-second targeted pass with ROOT_SECONDS=10 excluded six more deferred roots (184,186,286,322,368,553; see ledger). Now **9,173/9,444** exact exclusions; 271 remain. Re-deferred in first targeted pass: 143,250,261,272,287,353,415,435,449,574,583. Interrupted 643; next target list should begin at 643 from the current ledger complement, then revisit the earlier deferred cases. No overall bound change.

2026-12-24 21:12 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal643 completed eight exact roots: 703, 874, 913, 951, 1071, 1073, 1106, 1146. Total **9,181/9,444** exact exclusions; 263 remain. Re-deferred 643,651,653,704,773,774,838,915,988,999,1010,1037,1038,1110. Interrupted 1195; resume there using the complement of the current ledger. Overall bounds unchanged.

2026-12-24 21:22 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal1195 completed eleven exact roots: 1206, 1247, 1279, 1293, 1337, 1391, 1475, 1540, 1615, 1648, 1746. Total **9,192/9,444** exact exclusions; 252 remain. Re-deferred 1195,1214,1228,1358,1372,1484,1500,1541,1589,1590,1666,1667,1783. Interrupted 1797; resume there using the current ledger complement. Overall bounds unchanged.

2026-12-24 21:32 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal1797 completed ten exact roots: 1919, 1956, 1984, 2165, 2171, 2253, 2322, 2388, 2510, 2641. Total **9,202/9,444** exact exclusions; 242 remain. Re-deferred 1797,1923,1935,1996,2069,2078,2176,2223,2254,2323,2399,2522,2573. Interrupted 2650; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 21:42 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal2650 completed nine exact roots: 2726, 2732, 2825, 2986, 3052, 3076, 3082, 3085, 3095. Total **9,211/9,444** exact exclusions; 233 remain. Re-deferred 2650,2736,2770,2790,2826,2893,3033,3117,3152,3165,3166,3281,3282. Interrupted 3427; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 21:52 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal3427 completed thirteen exact roots: 3495, 3701, 3787, 3882, 3894, 3974, 4010, 4043, 4115, 4139, 4237, 4239, 4315. Total **9,224/9,444** exact exclusions; 220 remain. Re-deferred 3427,3428,3499,3597,3654,3655,3905,3913,3982,4033,4041,4044,4116. Interrupted 4331; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 22:02 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal4331 completed ten exact roots: 4331, 4393, 4451, 4589, 4703, 4754, 4755, 4940, 4980, 5001. Total **9,234/9,444** exact exclusions; 210 remain. Re-deferred 4462,4471,4493,4535,4536,4604,4615,4713,4756,4818,4858,4931,5002,5035. Interrupted 5092; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 22:12 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal5092 completed eleven exact roots: 5229, 5249, 5268, 5271, 5283, 5604, 5687, 5884, 5919, 5937, 5995. Total **9,245/9,444** exact exclusions; 199 remain. Re-deferred 5092,5303,5314,5325,5326,5452,5453,5532,5533,5731,5732,5949,5957. Interrupted 5996; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 22:22 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal5996 completed ten exact roots: 6018, 6123, 6199, 6314, 6452, 6740, 6752, 6759, 6915, 6928. Total **9,255/9,444** exact exclusions; 189 remain. Re-deferred 5996,6325,6329,6351,6391,6456,6540,6582,6630,6666,6782,6819. Interrupted 6962; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 22:32 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal6962 completed two exact roots: 7368, 7487. Total **9,257/9,444** exact exclusions; 187 remain. Re-deferred 6962,6971,6975,6976,7079,7080,7141,7142,7261,7262,7372,7383,7419,7490,7587,7629. Interrupted 7685; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 22:42 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal7685 completed eight exact roots: 7685, 7781, 7983, 8057, 8087, 8114, 8283, 8331. Total **9,265/9,444** exact exclusions; 179 remain. Re-deferred 7704,7784,7795,7799,7800,7870,7871,7984,7996,7997,8238,8241,8288. Interrupted 8409; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 22:52 UTC: Fresh hashes matched. Targeted ROOT_SECONDS=10 replay from deferred ordinal8409 completed five exact roots: 8460, 8538, 8603, 8831, 8955. Total **9,270/9,444** exact exclusions; 174 remain. Re-deferred 8409,8412,8416,8417,8543,8615,8645,8794,8798,8891,8895,8900,9048,9052,9056. Interrupted 9057; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 23:04 UTC: Finished the 10-second deferred replay, excluding six further roots (9120, 9154, 9175, 9314, 9316, 9417) and re-deferring 9057,9122,9204,9263,9268,9377,9391,9442. The complement now had 168 roots. A 180-second targeted replay with ROOT_SECONDS=30 excluded four more (250,261,353,415); re-deferred 143,272,287 and interrupted 435. Total **9,280/9,444** exact exclusions; 164 remain. Resume the 30-second targeted pass at 435. Overall bounds unchanged.

2026-12-24 23:12 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal435 completed four exact roots: 574,583,643,651. Total **9,284/9,444** exact exclusions; 160 remain. Re-deferred 435,449,653,704. Interrupted 773; resume there using the current ledger complement. Overall bounds unchanged.

2026-12-24 23:22 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal773 completed four exact roots: 773,915,988,999. Total **9,288/9,444** exact exclusions; 156 remain. Re-deferred 774,838,1010. Interrupted 1037; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 23:32 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal1037 completed three exact roots: 1110,1195,1358. Total **9,291/9,444** exact exclusions; 153 remain. Re-deferred 1037,1038,1214,1228. Interrupted 1372; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 23:42 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal1372 completed three exact roots: 1372,1484,1589. Total **9,294/9,444** exact exclusions; 150 remain. Re-deferred 1500,1541,1590,1666. Interrupted 1667; resume there using current ledger complement. Overall bounds unchanged.

2026-12-24 23:55 UTC: Thirty-second replay from 1667 deferred 1667,1783,1797,1923,1935,1996; interrupted 2069. Separate 150-second budget attempt on 1667 was externally interrupted, with no exact coverage. No exclusions added.

2026-12-25 00:02 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal2069 completed three exact roots: 2069,2078,2223. Total **9,297/9,444** exact exclusions; 147 remain. Re-deferred 2176,2254,2323,2399. Interrupted 2522; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 00:12 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal2522 completed six exact roots: 2573,2650,2736,2770,2893,3033. Total **9,303/9,444** exact exclusions; 141 remain. Re-deferred 2522,2790,2826. Interrupted 3117; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 00:22 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal3117 completed two exact roots: 3165,3281. Total **9,305/9,444** exact exclusions; 139 remain. Re-deferred 3117,3152,3166,3282. Interrupted 3427; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 00:32 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal3427 completed three exact roots: 3499,3597,3905. Total **9,308/9,444** exact exclusions; 136 remain. Re-deferred 3427,3428,3654,3655. Interrupted 3913; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 00:42 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal3913 completed two exact roots: 4033,4041. Total **9,310/9,444** exact exclusions; 134 remain. Re-deferred 3913,3982,4044,4116. Interrupted 4462; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 00:52 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal4462 completed three exact roots: 4462,4535,4604. Total **9,313/9,444** exact exclusions; 131 remain. Re-deferred 4471,4493,4536,4615. Interrupted 4713; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 01:02 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal4713 completed six exact roots: 4713,4818,4858,4931,5092,5303. Total **9,319/9,444** exact exclusions; 125 remain. Re-deferred 4756,5002,5035. Interrupted 5314; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 01:12 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal5314 completed three exact roots: 5325,5452,5532. Total **9,322/9,444** exact exclusions; 122 remain. Re-deferred 5314,5326,5453,5533,5731. Interrupted 5732; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 01:22 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal5732 completed seven exact roots: 5949,5957,6325,6329,6351,6456,6540. Total **9,329/9,444** exact exclusions; 115 remain. Re-deferred 5732,5996,6391. Interrupted 6582; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 01:32 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal6582 completed five exact roots: 6630,6666,6962,6971,6975. Total **9,334/9,444** exact exclusions; 110 remain. Re-deferred 6582,6782,6819,6976. Interrupted 7079; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 01:42 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal7079 completed eight exact roots: 7079,7141,7261,7372,7383,7419,7490,7587. Total **9,342/9,444** exact exclusions; 102 remain. Re-deferred 7080,7142,7262,7629. Interrupted 7704; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 01:52 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal7704 completed five exact roots: 7784,7795,7799,7800,7870. Total **9,347/9,444** exact exclusions; 97 remain. Re-deferred 7704,7871,7984. Interrupted 7996; resume there using current ledger complement. Overall bounds unchanged.


2026-12-25 02:00 UTC: Compute attachment failed repeatedly, so no new whole-root exclusions from this run. Instead, derived a cross-root equivalence test: if two normalized starting blocks have equal deficit, excess, q count, endpoint-rank restriction and occupied rotation-class sets after relabeling their final permutation to the identity, their remaining DFS states are equivalent. The relabeling is the bijection that sends each symbol in one final permutation to the corresponding symbol in the other. It maps rotation classes bijectively, commutes with position-based moves (including intermediate-window admissibility), and preserves resource and rank filters. Thus every continuation and every complete per-depth visit count is paired. This applies to all remaining join types, not just the first bridge. The starting spellings themselves need not agree.

Added [root signature auditor](audit-weight-nine-eight-joins-u47-root-equivalence.cjs), which reconstructs the class masks from the literal spelling, checks each profile, enforces the pinned census hash, reconciles direct vectors for already-covered equivalent roots, and reports transfers only as candidates. A small independent enumeration of the cap-seven grammar, restricting to non-repeating blocks with q≤1, found 30,152 spellings and 30,112 distinct endpoint-normalized signatures (40 pairs). For instance, `4q5A2A5A5A5A5` and `4q5B2A5A5A5A5` both have (d,e,q)=(4,7,1) and identical 37-class normalized masks. The signature and grouping routines passed this two-row control, including rejection of mismatched visit vectors. These small-bank checks do not establish any U47 census coverage; the full pinned U47 audit is still necessary when compute is available. U47 remains **9,347/9,444**, and the exact 30-second replay resumes at 7996.

2026-12-25 02:12 UTC: Compute restored; fresh bank and census hashes matched. The new whole-root equivalence auditor checked all 9,444 normalized starts against the 9,347-row ledger: 9,430 distinct signatures, 14 nontrivial groups, all 14 had identical directly verified depth vectors for both members. No uncovered root shared a signature with an excluded one, so this route independently checks the existing counts but introduces no new exclusions. Targeted ROOT_SECONDS=30 replay from deferred ordinal7996 completed seven exact roots: 8238,8241,8288,8409,8412,8543,8615. Total **9,354/9,444** exact exclusions; 90 remain. Re-deferred 7996,7997,8416,8417. Interrupted 8645; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 02:14 UTC: Extended the relabeling argument across first-bridge partitions and ran the [first-bridge equivalence auditor](audit-weight-nine-eight-joins-u47-first-equivalence.cjs) on the current 90-root complement. For each first T3/T4 target, compare (d,e,q,rank,join type) and the occupied mask after normalizing by the target, before the subsequent block is appended. The bijection preserves the same continuation conditions, and the target-class occupancy test is invariant. Of 4,680 first keys, 571 are immediately blocked by an occupied target class. The remaining 4,109 keys have 4,043 distinct signatures, including 66 matched pairs (42 across different roots). None matched a key in a whole-root exclusion, and no entire additional root is excluded. This is a practical partition plan for the hardest cases after the 30-second sweep; each blocked key has no descendant visits, and each duplicate can use the independently replayed representative's descendant vector. The root's shared depth-one visit is counted once, not once per key. The current direct ledger remains unchanged by this audit.

2026-12-25 02:22 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=30 replay from deferred ordinal8645 completed eleven exact roots: 8645,8794,8798,8891,8895,8900,9048,9052,9122,9204,9263. Total **9,365/9,444** exact exclusions; 79 remain. Re-deferred 9056,9057. Interrupted 9268; resume there to finish the 30-second sweep, then split the remaining roots or give them longer runs. Overall bounds unchanged.

2026-12-25 02:24 UTC: Finished the thirty-second sweep on the final four deferred starts. Roots 9377 and 9442 were exactly excluded; 9268 and 9391 were re-deferred. Every root ordinal has now either been excluded or attempted with a thirty-second budget. Total **9,367/9,444** exact exclusions; 77 remain. Start a 60-second targeted sweep of the current complement at root143, using bridge partitions for the expensive outliers. Overall bounds unchanged.

2026-12-25 02:32 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=60 replay from deferred ordinal143 completed one exact root: 435. Total **9,368/9,444** exact exclusions; 76 remain. Re-deferred 143,272,287. Interrupted 449; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 02:42 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=60 replay from deferred ordinal449 completed one exact root: 449. Total **9,369/9,444** exact exclusions; 75 remain. Re-deferred 653,704,774. Interrupted 838; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 02:52 UTC: Fresh bank and census hashes matched. Targeted ROOT_SECONDS=60 replay from deferred ordinal838 completed three exact roots: 838,1037,1214. Total **9,372/9,444** exact exclusions; 72 remain. Re-deferred 1010,1038. Interrupted 1228; resume there using current ledger complement. Overall bounds unchanged.

2026-12-25 03:04 UTC: Fresh hashes matched. A 240-second sixty-second replay from 1228 excluded no whole roots (1228,1500,1541 capped; 1590 interrupted). Adapted the [first-bridge series patch](d8-u47-first-series.patch) and [independent split auditor](audit-weight-nine-eight-joins-u47-first-series.py) from U46, with U47 parameters, and checked the 52-key control at root0: the aggregated visits exactly match the pinned whole-root ledger. Root143 then completed **49/52** first keys in a ten-second-per-key series; only T3 indices 2,3,4 were capped. Its [verified partial ledger](weight-nine-eight-joins-u47-143-first-coverage.tsv) is available for targeted continuation. Next replay those three keys at 60 seconds each; count the common root visit once when a complete partition is assembled. The whole-root total remains 9,372/9,444, and the unrestricted range is unchanged. The deferred whole-root sweep can later resume at 1590.
