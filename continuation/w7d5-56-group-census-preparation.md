# U56 low-band grouped re-anchor preparation

**X Girls and Dot, 1 January 2027.** A separate necessary-resource reduction for the U56 six-block ordinary weight-seven/five-long-join family at 5,901 plays. This is preparation for path search, not an additional original anchor exclusion.

[C1214](../certificates/C1214-5901-u56-low-band-resource-modes/STATEMENT.md) tabulates all 6,859 required outside-rank modes across seven disjoint minimum-rank bands and excludes 6,133 by two exact resource recurrences. For a path whose minimum lies inside A, select the least-ranked block outside A, normalize its first state and reverse if necessary. Every six-A-only resource mode in these bands is impossible. The selected B profile must be resource-feasible in the audited table. The remaining five blocks must have ranks in A or at least the selected B rank, with at least one A block.

The independently indexed bank census and both separately compiled grouped-mode checkers yield the following complete ordered candidate lists.

| Minimum rank band A | Words | Pattern-position hypotheses |
| --- | ---: | ---: |
| 1 | 542 | 3,252 |
| 2–5 | 266 | 1,596 |
| 6–9 | 96,509 | 579,054 |
| 10–12 | 156 | 936 |
| 13–16 | 172 | 1,032 |
| 17–27 | 310 | 1,860 |
| 28–29 | 130 | 780 |

The [summary table](w7d5-56-group-census-summary.tsv) pins each ordered census SHA-256. All three actual implementations were run and the census files were byte-identical. The indexed census verifies literal bank-offset entries and reversal pairs. These alternatives cover the respective union of original hypotheses for each band; their counts must not be added to the original 1,548-case ledger.

To regenerate all seven censuses (including the much larger A6–9 census) from the pinned bank:

```sh
python3 -B continuation/build-w7d5-56-group-censuses.py /tmp/u56-group --existing-bank /tmp/u56/bank56.tsv
```

No geometric path exclusion is claimed by this preparation. A6–9 is a particularly large alternative, so a further disjoint subdivision can be preferable before starting its full search.

### Singleton refinement of A6–9

C1216 independently evaluates resource modes for A6, A7, A8 and A9. The [split census summary](w7d5-56-split-census-summary.tsv) records all four ordered censuses, byte-identical in the independent indexed and both compiled checks. They replace, not add to, the parent band scope. [C1217](../certificates/C1217-5901-u56-ranks6-8-grouped/STATEMENT.md) verifies exact exclusions for A6 and A8; A7 and A9 remain open by this route.

```sh
python3 -B continuation/build-w7d5-56-split-censuses.py /tmp/u56-split --existing-bank /tmp/u56/bank56.tsv
```

[C1219](../certificates/C1219-5901-u56-rank9-heavy-outside-packing/STATEMENT.md) eliminates 65,893 of the 82,309 A9 outside-anchor words (five required outside ranks), because the union of all available singleton A9 masks never reaches the 370 classes required for five copies. The remaining 16,416 A9 outside-anchor words are not ruled out by this certificate.

[C1220](../certificates/C1220-5901-u56-ranks7-9-multiplicity-packing/STATEMENT.md) reduces A7 from 1,950 words to 1,670 and the residual A9 from 16,416 words to 6,992 by exact necessary disjoint singleton packing. These are surviving alternate words, not feasible paths.

[C1221](../certificates/C1221-5901-u56-four-a-two-outside-packing/STATEMENT.md) closes all 25 forced-four singleton modes for A7 and eight selected A9 modes, using exact B/C relative placements followed by full four-A packing. The distinct surviving alternate-word counts are now A7 1,207 and A9 6,834.

[C1223](../certificates/C1223-5901-u56-a9-seven-four-singleton-modes/STATEMENT.md) closes seven further forced-four A9 modes (220 distinct surviving words). [C1224](../certificates/C1224-5901-u56-forced-three-singleton-pairs/STATEMENT.md) rules out another 64 A7 and 16 A9 words by necessary compatibility with at least one of the two remaining outside ranks. Surviving alternative-word counts: A7 1,143 and A9 6,598. The unfinished forced-three cases are 38 A7 and 19 A9 words.

[C1225](../certificates/C1225-5901-u56-forced-three-complete/STATEMENT.md) completes the remaining forced-three modes via C/D and three-A packing alone. A7 now 1,105 alternate words; A9 6,579. No original-anchor closure.

[C1227](../certificates/C1227-5901-u56-a9-mixed-three-four-modes/STATEMENT.md) eliminates the four A9 mixed-three/four modes 195, 224, 270, 300, reducing A9 to 6,471 alternative words. [C1228](../certificates/C1228-5901-u56-high-minimum-rank-resource-modes/STATEMENT.md) gives a complete high-rank resource table for 25 minimum ranks. Its feasible-mode summaries guide small alternate-anchor enumerations; no original closure is implied.

[C1229](../certificates/C1229-5901-u56-selected-minimum-rank-multiplicity-packing/STATEMENT.md) supplies independently matched per-word necessary packing exclusions for selected low and high minimum-rank scopes: 53 words, including ten complete outside-rank modes. These are alternate exclusions; no original minimum-anchor coverage is credited.

[C1230](../certificates/C1230-5901-u56-a7-mixed-three-four-modes/STATEMENT.md) closes twelve A7 mixed-three/four outside modes and excludes 118 additional words. A7 now 987 surviving alternate words; no original closure.

[C1231](../certificates/C1231-5901-u56-a9-next-mixed-three-four-modes/STATEMENT.md) excludes all 154 B words in mixed-three/four A9 outside ranks 252, 290, 305 and 312 by independent complete packing. A9 now 6,317 alternate words; no original closure.

[C1234](../certificates/C1234-5901-u56-low-multiplicity-refinement/STATEMENT.md) refines each C1220-surviving word with minimum feasible multiplicity one or two, independently excluding 274 higher-multiplicity cases. No original closure or distinct-word reduction is credited.

[C1232](../certificates/C1232-5901-u56-a7-remaining-mixed-three-four/STATEMENT.md) excludes all 333 surviving B words in remaining A7 mixed multiplicity-three/four modes. [C1235](../certificates/C1235-5901-u56-a7-b45-b50-two-singletons/STATEMENT.md) excludes four more words, closing outside ranks 45 and 50. A7 now 650 alternate words; no original closure.

[C1233](../certificates/C1233-5901-u56-a9-four-mixed-three-four-modes/STATEMENT.md) excludes all 34 surviving B words in A9 mixed-three/four outside modes 159,161,215,226. A9 now 6,283 alternate words; no original closure.

[C1237](../certificates/C1237-5901-u56-a9-b88-b120-two-singletons/STATEMENT.md) eliminates all six remaining alternative words in A9 outside modes 88 and 120. A9 now 6,277 alternate words; no original closure.

[C1236](../certificates/C1236-5901-u56-a7-forced-two-complete/STATEMENT.md) excludes all 45 surviving words in the five forced-two A7 outside-rank modes. A7 now 605 alternate words. No original closure.

[C1238](../certificates/C1238-5901-u56-a9-three-higher-mixed-three-four-modes/STATEMENT.md) completely excludes A9 mixed-three/four outside ranks 289,306,311, eliminating all 128 B words. A9 now 6,149 alternate words; no original closure.

[C1239](../certificates/C1239-5901-u56-a7-eight-mixed-two-three-four/STATEMENT.md) excludes 32 A7 alternate words in eight mixed-two/three/four modes. It closes ranks 84–88 and partially narrows 120,160,174. A7 now 573 alternate words; no original closure.

[C1240](../certificates/C1240-5901-u56-a7-forced-one-complete/STATEMENT.md) excludes all 34 words in the eleven forced-one A7 outside-rank modes. A7 now 539 alternate words. Separately, [C1241](../certificates/C1241-5901-u56-minimum-anchor-subset/STATEMENT.md) closes three original direct keys; the canonical combined frontier is 451.

[C1242](../certificates/C1242-5901-u56-a7-mixed-two-last-modes/STATEMENT.md) eliminates all 44 explicitly selected remaining mixed A7 words. A7 now 495 alternate words; no original closure.

[C1244](../certificates/C1244-5901-u56-minimum-anchor-subset/STATEMENT.md) independently excludes three further original keys; combined canonical frontier 448.

[C1243](../certificates/C1243-5901-u56-a9-four-further-mixed-three-four/STATEMENT.md) closes four A9 mixed-three/four outside ranks, 76 distinct words; A9 remains 6,073 alternate words. No original closure.

[C1246](../certificates/C1246-5901-u56-minimum-anchor-subset/STATEMENT.md) independently excludes fifteen further original keys; combined canonical frontier 433.

[C1245](../certificates/C1245-5901-u56-a9-four-heavy-mixed-three-four/STATEMENT.md) closes four heavy A9 mixed-three/four outside ranks, 61 distinct words; A9 now 6,012 alternate words. No original closure.

[C1247](../certificates/C1247-5901-u56-a7-mixed-two-three-triple/STATEMENT.md) eliminates 71 more distinct A7 mixed-mode outside words; A7 now 424 alternate words. No original closure.

[C1248](../certificates/C1248-5901-u56-a7-mixed-two-full-packing/STATEMENT.md) eliminates the final 15 B words in the C1247/C1248 selection by exact full packing. A7 now 409 alternate words. No original closure.

[C1249](../certificates/C1249-5901-u56-minimum-anchor-subset/STATEMENT.md) independently excludes sixteen further original keys; combined canonical frontier 417.

[C1252](../certificates/C1252-5901-u56-minimum-anchor-subset/STATEMENT.md) independently excludes eighteen further original keys; combined canonical frontier 399.

[C1251](../certificates/C1251-5901-u56-a7-ranks172-232-complete/STATEMENT.md) eliminates 33 distinct A7 mixed-mode outside words. A7 now 376 alternate words; no original closure.

[C1254](../certificates/C1254-5901-u56-minimum-anchor-subset/STATEMENT.md) independently excludes seven further original keys; combined canonical frontier 392.

[C1256](../certificates/C1256-5901-u56-a7-six-mixed-one-two/STATEMENT.md) excludes 27 A7 alternate words; A7 now 349. [C1259](../certificates/C1259-5901-u56-minimum-anchor-subset/STATEMENT.md) independently excludes 22 further original keys; combined canonical frontier 370.

[C1260](../certificates/C1260-5901-u56-a7-ranks141-142-final-mixed-two/STATEMENT.md) eliminates the final eight A7 outside words in modes whose minimum singleton multiplicity is two. A7 now 341 alternate words, all in mixed minimum-one modes; no original closure.

[C1261](../certificates/C1261-5901-u56-a9-six-forced-four-modes/STATEMENT.md) eliminates 464 more A9 forced-four outside words; A9 now 5,548 alternate words; no original closure.

[C1262](../certificates/C1262-5901-u56-minimum-anchor-subset/STATEMENT.md) independently excludes sixteen further original keys; combined canonical frontier 354.

[C1266](../certificates/C1266-5901-u56-a9-six-more-forced-four-modes/STATEMENT.md) eliminates 567 additional A9 forced-four outside words; A9 now 4,981. No original closure.

[C1267](../certificates/C1267-5901-u56-a9-six-heavy-forced-four-modes/STATEMENT.md) eliminates 907 additional A9 forced-four outside words; A9 now 4,074. No original closure.

[C1268](../certificates/C1268-5901-u56-a7-mixed-four-branches/STATEMENT.md) removes all 177 selected surviving four-singleton branches of A7 mixed-minimum-one modes. Lower multiplicities remain open; no new original or alternate-word closure.

[C1263](../certificates/C1263-5901-u56-a7-three-mixed-one-two/STATEMENT.md) eliminates ten more A7 mixed-minimum-one outside words; A7 now 331 alternate words, no original closure.

[C1269](../certificates/C1269-5901-u56-a9-next-six-forced-four-modes/STATEMENT.md) eliminates 691 additional A9 outside words in six forced-four ranks; A9 now 3,383. No original closure.

[C1270](../certificates/C1270-5901-u56-a7-mixed-three-branches/STATEMENT.md) excludes 83 selected A7 three-singleton branches, with all 770 resource tuples exhausted. Lower multiplicities remain open; no new original or alternate-word closure.

[C1272](../certificates/C1272-5901-u56-a9-five-forced-four-modes/STATEMENT.md) excludes 802 additional A9 outside words in five forced-four ranks; A9 now 2,581. No original closure.

[C1275](../certificates/C1275-5901-u56-a9-forced-one-complete/STATEMENT.md) excludes all 15 A9 forced-one outside words; A9 now 2,566. No original closure.

[C1276](../certificates/C1276-5901-u56-a9-mixed-265-279-295/STATEMENT.md) eliminates 72 distinct A9 words in mixed-three/four modes 265,279,295; A9 now 2,494. No original closure.

[C1273](../certificates/C1273-5901-u56-a7-mixed-three-next-branches/STATEMENT.md) excludes 32 additional A7 three-singleton branches (963 resource tuples). Lower multiplicities remain open; no new original or alternate-word closure.

[C1274](../certificates/C1274-5901-u56-a9-final-forced-four-modes/STATEMENT.md) closes the final six forced-four A9 outside ranks, excluding 1,123 distinct words. A9 now 1,371. No original closure.

[C1279](../certificates/C1279-5901-u56-a9-mixed-247-263-292/STATEMENT.md) excludes all 72 surviving words in A9 outside modes 247,263,292; A9 now 1,299. No original closure.

[C1271](../certificates/C1271-5901-u56-a7-ranks61-104-complete/STATEMENT.md) excludes nine distinct A7 words in mixed-one/two modes 61 and 104; A7 now 322. No original closure.

[C1284](../certificates/C1284-5901-u56-a9-mixed-308-333/STATEMENT.md) excludes all 98 words in A9 outside modes 308 and 333; A9 now 1,201. No original closure.

[C1287](../certificates/C1287-5901-u56-a9-seven-mixed-one-two/STATEMENT.md) excludes 30 distinct A9 mixed-one/two alternate words at ranks 26,57,58,68,74,124,126. A9 now 1,171. No original closure.

[C1293](../certificates/C1293-5901-u56-a9-mixed-271-307/STATEMENT.md) excludes 76 distinct A9 mixed-three/four alternate words at ranks 271 and 307. A9 now 1,095. No original closure.

[C1283](../certificates/C1283-5901-u56-a7-mixed-three-further-branches/STATEMENT.md) excludes 28 additional A7 three-singleton branches (1,506 resource tuples). Lower multiplicities remain open; no new original or alternate-word closure.

[C1302](../certificates/C1302-5901-u56-a9-final-mixed-one-two/STATEMENT.md) excludes the last six A9 mixed-one/two alternate words in ranks 17,22,25. A9 now 1,089. No original closure.

[C1300](../certificates/C1300-5901-u56-a9-mixed-245-277/STATEMENT.md) excludes 58 distinct A9 mixed-three/four alternate words at ranks 245 and 277. A9 now 1,031. No original closure.

[C1305](../certificates/C1305-5901-u56-rank-pair-triple-filters/STATEMENT.md) reconstructs 99,995 resource multisets of minimum ranks 30,56,59,64,70,102 independently, and excludes 9,897 distinct multisets by incompatible rank pairs/triples. This is a separate resource filter, not an original or alternate-word closure.

[C1307](../certificates/C1307-5901-u56-min102-full-packing-30/STATEMENT.md) excludes 30 remaining resource multisets of minimum rank 102 by six-mask packing; 1,508 remain for that rank. No original closure.

[C1310](../certificates/C1310-5901-u56-min102-full-packing-100/STATEMENT.md) proves 100 further minimum-rank-102 resource multisets fail exact six-mask packing. The rank's residual resource scope is 1,408. No original closure.

[C1313](../certificates/C1313-5901-u56-rank-quad-57/STATEMENT.md) excludes 939 additional resource multisets in six scoped minimum ranks, including 84 at rank 102. The latter resource frontier is now 1,324. No original closure.

[C1316](../certificates/C1316-5901-u56-min102-full-packing-hard2/STATEMENT.md) excludes two formerly capped minimum-rank-102 resource multisets; 1,322 remain. No original closure.

[C1315](../certificates/C1315-5901-u56-min102-full-packing-198/STATEMENT.md) excludes 198 selected minimum-rank-102 six-mask packings; 182 distinct new exclusions after overlap leave 1,140 resource multisets. No original closure.

[C1320](../certificates/C1320-5901-u56-min102-full-packing-242/STATEMENT.md) excludes a further 242 exact minimum-rank-102 six-mask packings; 898 resource multisets remain. No original closure.

[C1322](../certificates/C1322-5901-u56-min102-full-packing-hard21/STATEMENT.md) excludes 21 formerly capped minimum-rank-102 resource packings; 877 remain. No original closure.

[C1326](../certificates/C1326-5901-u56-rank-quad-19/STATEMENT.md) excludes 19 additional rank quadruples, removing 156 distinct scoped resource multisets, including 110 from minimum rank 70. No original closure.

[C1325](../certificates/C1325-5901-u56-minimum-rank102-complete/STATEMENT.md) closes minimum rank 102 completely: 1,739/1,739 resource multisets excluded and the five original rank-102 words mapped to thirty previously open pattern-position hypotheses. The distinct original U56 coverage is now 1,224/1,548, with 324 remaining. This is an original minimum-rank closure, not an unrestricted lower-bound closure.

[C1328](../certificates/C1328-5901-u56-min70-full-packing-250/STATEMENT.md) rules out 250 minimum-rank-70 resource packings by independent exact geometry; 3,650 remain at that rank. No original closure.

[C1330](../certificates/C1330-5901-u56-min70-paired-resource-checkpoint/STATEMENT.md) independently excludes 887 more minimum-rank-70 resources in eight exact paired batches; 2,763 remain. No original closure.

[C1329](../certificates/C1329-5901-u56-min70-full-packing-500/STATEMENT.md) independently excludes 500 additional resource packings at minimum rank 70; after C1330 2,263 remain. No original closure.

[C1331](../certificates/C1331-5901-u56-min70-paired-resource-checkpoint/STATEMENT.md) independently excludes 742 further minimum-rank-70 resource multisets; 1,521 remain. No original closure.

[C1334](../certificates/C1334-5901-u56-min70-paired-resource-checkpoint/STATEMENT.md) independently excludes 665 additional minimum-rank-70 six-mask packings. The rank's resource frontier is 856; no original closure.

[C1311](../certificates/C1311-5901-u56-a9-mixed-256-258/STATEMENT.md) excludes 51 more distinct A9 alternate words at B256 and B258, leaving 980. [C1317](../certificates/C1317-5901-u56-a7-mixed-three-18-branches/STATEMENT.md) excludes 18 A7 mixed three-copy branches, with 1,480 exact resource cases; no new alternate-word or original closure.

[C1335](../certificates/C1335-5901-u56-rank-quint-158/STATEMENT.md) independently excludes 158 rank quintuples, removing 248 resource multisets and leaving 608 at rank 70. No original closure.

[C1336](../certificates/C1336-5901-u56-minimum-rank70-complete/STATEMENT.md) closes least profile rank 70: all 5,270 resource multisets excluded, and four original rank-70 words mapped to 24 previously open hypotheses. Distinct original U56 coverage 1,248/1,548; 300 remain. This does not establish an unrestricted lower bound.

[C1337](../certificates/C1337-5901-u56-rank-quint-484/STATEMENT.md) excludes 484 additional rank quintuples, removing 1,541 complete minimum-rank-56 resource multisets. 15,331 remain at that rank; no original closure.

[C1338](../certificates/C1338-5901-u56-six-mask-packing-1000/STATEMENT.md) excludes 1,000 exact six-mask packings (722 new after overlap). [C1340](../certificates/C1340-5901-u56-rank-quint-910/STATEMENT.md) excludes 910 rank quintuples, removing another 2,372 resource multisets; 12,237 remain at minimum rank 56. No original closure.

[C1341](../certificates/C1341-5901-u56-rank56-quint-checkpoint/STATEMENT.md) independently excludes 532 further rank quintuples, removing 1,391 resource multisets and leaving 10,846 at minimum rank 56. No original closure.

[C1343](../certificates/C1343-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes 957 further rank quintuples, removing 2,542 complete minimum-rank-56 resource multisets and leaving 8,304. No original closure.

[C1345](../certificates/C1345-5901-u56-min56-six-mask-checkpoint/STATEMENT.md) excludes 950 exact six-mask packings, 714 additional distinct resource cases after overlap. 7,590 remain at rank 56; no original closure.

[C1346](../certificates/C1346-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another 541 rank quintuples, removing 435 distinct resource multisets and leaving 7,178 at rank 56. No original closure.

[C1348](../certificates/C1348-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 608 more rank-56 full six-mask resource cases, leaving 6,570. No original closure.

[C1349](../certificates/C1349-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes 524 more exact rank quintuples, removing 505 distinct minimum-rank-56 resource multisets and leaving 6,065. No original closure.

[C1350](../certificates/C1350-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 199 distinct rank-56 full six-mask resource cases, leaving 5,866. No original closure.

[C1352](../certificates/C1352-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 537 more rank quintuples, removing 557 distinct minimum-rank-56 resource multisets and leaving 5,309. No original closure.

[C1354](../certificates/C1354-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 219 distinct rank-56 full six-mask resource cases, leaving 5,090. No original closure.

[C1355](../certificates/C1355-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 56 further rank quintuples, removing 112 distinct minimum-rank-56 resource multisets and leaving 4,978. No original closure.

[C1357](../certificates/C1357-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 294 distinct rank-56 full six-mask resource cases, leaving 4,684. No original closure.

[C1358](../certificates/C1358-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 373 distinct rank-56 full six-mask resource cases, leaving 4,311. No original closure.

[C1361](../certificates/C1361-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 191 distinct rank-56 full six-mask resource cases, leaving 4,120. No original closure.

[C1363](../certificates/C1363-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 242 distinct rank-56 full six-mask resource cases, leaving 3,878. [C1364](../certificates/C1364-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another 66 quintuples, removing 66 distinct minimum-rank-56 resource cases and leaving 3,812. No original closure.

[C1365](../certificates/C1365-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 172 rank-56 full six-mask resource cases, leaving 3,640. [C1367](../certificates/C1367-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes 40 further quintuples, removing 40 distinct minimum-rank-56 resource cases and leaving 3,600. No original closure.

[C1369](../certificates/C1369-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 93 rank-56 full six-mask resource cases, leaving 3,507. No original closure.

[C1371](../certificates/C1371-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 147 rank-56 full six-mask resource cases, leaving 3,360. [C1372](../certificates/C1372-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another 106 quintuples, removing 106 distinct minimum-rank-56 resource cases and leaving 3,254. No original closure.

[C1373](../certificates/C1373-5901-u56-rank-directed-seam-incompatibilities/STATEMENT.md) verifies 1,560 directed seam incompatibilities in 15,057 independently matched cases. Testing both exact long-join budgets against the 3,812-case rank-56 study snapshot leaves every rank multiset with some abstract rank order; this is a necessary path-order filter, not a resource exclusion.

[C1375](../certificates/C1375-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 218 rank-56 full six-mask resource cases, leaving 3,036. [C1376](../certificates/C1376-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another 32 quintuples, removing 32 distinct minimum-rank-56 resource cases and leaving 3,004. No original closure.

[C1378](../certificates/C1378-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 206 rank-56 full six-mask resource cases, leaving 2,798. [C1379](../certificates/C1379-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another 29 quintuples, removing 29 distinct minimum-rank-56 resource cases and leaving 2,769. No original closure.

[C1380](../certificates/C1380-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 223 rank-56 full six-mask resource cases, leaving 2,546. [C1381](../certificates/C1381-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another 31 quintuples, removing 32 distinct minimum-rank-56 resource cases and leaving 2,514. No original closure.

[C1383](../certificates/C1383-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 84 rank-56 full six-mask resource cases, leaving 2,430. [C1385](../certificates/C1385-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another 29 quintuples, removing 29 distinct minimum-rank-56 resource cases and leaving 2,401. No original closure.

[C1386](../certificates/C1386-5901-u56-fractional-packing-obstruction/STATEMENT.md) verifies an exact fractional packing for one anchor of an integrally excluded resource tuple. This demonstrates why simple additive class-weight separators cannot replace the integral search in general.

[C1387](../certificates/C1387-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 304 rank-56 full six-mask resource cases, leaving 2,097. [C1389](../certificates/C1389-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another 63 quintuples, removing 63 distinct minimum-rank-56 resource cases and leaving 2,034. No original closure.

[C1390](../certificates/C1390-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 212 rank-56 full six-mask resource cases, leaving 1,822. [C1391](../certificates/C1391-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another 24 quintuples, removing 24 distinct minimum-rank-56 resource cases and leaving 1,798. No original closure.

[C1393](../certificates/C1393-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 141 rank-56 full six-mask resource cases, leaving 1,657. [C1394](../certificates/C1394-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another 2 quintuples, removing 2 distinct minimum-rank-56 resource cases and leaving 1,655. No original closure.

[C1396](../certificates/C1396-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 91 rank-56 full six-mask resource cases, leaving 1,564. No original closure.

[C1399](../certificates/C1399-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 67 rank-56 full six-mask resource cases, leaving 1,497. [C1401](../certificates/C1401-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes another exact quintuple, leaving 1,496 resource cases. No original closure.

[C1402](../certificates/C1402-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 103 rank-56 full six-mask resource cases, including an instance previously interrupted by memory limits. The deferred-slot method uses exact relabeling intersection without materializing the largest mask group. This leaves 1,393. No original closure.

**Separate minimum-rank-16 resource family.** Independent ascending enumeration and descending resource counting yield 795 full multisets. C1305's pair/triple filters remove 39 and 15; C1313 removes a further 3. [C1405](../certificates/C1405-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) excludes 111 further exact complete masks. [C1406](../certificates/C1406-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 76 quintuples, removing 24 beyond those filters. The independently overlap-checked residual is 603 of 795 (SHA-256 `e86b0cba9d116604b061a709a2841a2faba852ec6f46e2e195969ee9cdb2df2e`). No original closure, and the separate rank-56 frontier is unchanged by these records.

[C1407](../certificates/C1407-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 85 rank-56 full six-mask resource cases, leaving 1,308. No original closure.

[C1410](../certificates/C1410-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) excludes another 89 complete rank-16 resource cases, leaving 514; [C1411](../certificates/C1411-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes 174 additional quintuples, removing 143 further cases. Independent census and overlap audit now cover 424 of 795 original resource multisets, leaving 371 (SHA-256 `69e6054fbdaf92b3e87fa0ad07d6ee9b66539487a7c741ac8e0c611c53affb9d`). No original-anchor or lower-bound closure.

[C1412](../certificates/C1412-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes another 186 rank quintuples, removing 113 additional minimum-rank-16 resource cases. The residual is 258 of 795 (SHA-256 `ae1808098d5004c3d6757a17ee303ef4ddd2b3c2dda73b8413531c0a4f9c5d70`). These new quintuples do not remove any further cases from the separate four-rank frontier.

[C1414](../certificates/C1414-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 104 rank-56 full six-mask resource cases, leaving 1,204. No original closure.

[C1416](../certificates/C1416-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 64 additional rank quintuples and removes 61 more minimum-rank-16 resource cases. The audited independent original census of 795 is now 598 excluded with 197 remaining (SHA-256 `f32f910a110a91183ae4df96a8795bca23a9e657137160bc5ab1f26726878883`).

**Separate minimum-rank-15 family.** Independent ascending and descending resource census yields 3,177 multisets. C1305 pair/triple exclusions remove 336 and 94; C1313 removes 12 and C1326 removes one, leaving 2,734. [C1417](../certificates/C1417-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes 350 further rank quintuples, each removing one resource case. The residual is 2,384 (SHA-256 `696dae7c42a93c2686e5bea70a1ff78628fca33a0214a5c7dd2b3a34086a2eb8`). No original closure in either family.

[C1418](../certificates/C1418-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) excludes another 17 minimum-rank-16 resource cases, leaving 180. [C1419](../certificates/C1419-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes 28 more quintuples, removing 9 additional cases. The rank-16 residual is 171 of 795 (SHA-256 `15ee10fd49a18e09d2256d88729ea62a1e2c61e329cf2fb0e6e8c97f70d323dc`).

[C1420](../certificates/C1420-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 136 rank-56 full resource cases, leaving 1,068. [C1421](../certificates/C1421-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes 3 further quintuples, removing 3 distinct rank-56 resource cases and leaving 1,065. No original closure.

[C1422](../certificates/C1422-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes another 99 quintuples, removing 73 further minimum-rank-16 resource cases. The residual is 98 of 795 (SHA-256 `ccc135e98da94431dc4d408da097966759d37243f01ad031daec8dbd1872ab1c`). [C1423](../certificates/C1423-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 525 more quintuples, removing 525 further minimum-rank-15 cases and leaving 1,859 (SHA-256 `a4eaaea46758c5b260e26437c9965f8ad9930f354599bffa1ed127c50d23d09b`). Cross-filter audits found no overlap with the other rank frontiers. No original closure.

[C1424](../certificates/C1424-5901-u56-rank-quint-checkpoint/STATEMENT.md) removes another 71 of 98 minimum-rank-16 resource cases. [C1427](../certificates/C1427-5901-u56-rank-quint-checkpoint/STATEMENT.md) removes the remaining 27. [C1428](../certificates/C1428-5901-u56-minimum-rank16-complete/STATEMENT.md) independently reconstructs the full 795-case census, exact dependency coverage and twelve original hypotheses, closing minimum rank 16 in this family. [C1425](../certificates/C1425-5901-u56-rank-quint-checkpoint/STATEMENT.md) removes 275 further minimum-rank-15 cases, leaving 1,584 (SHA-256 `0796ea6ddc3b47b5e330768bfbb2fa9483b519620526401a43456bc3cb1c78e8`). These quintuples remove no additional resource cases in the separate four-rank frontier. The unrestricted lower bound is unchanged.

[C1429](../certificates/C1429-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes a further 218 complete rank-56 resource cases, leaving 847. The residual across the four scoped ranks is 67,497 (SHA-256 `9f3654f98d7f4d8e5f7277f34f9524e10041fd02ec19f50d66ba9113ae65439b`). No original closure.

[C1430](../certificates/C1430-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 219 additional rank-15 quintuples, removing 219 resource cases and leaving 1,365 (SHA-256 `e463d4f90ad16349778614e0873b6394cd4d4813827d86b43b622943f25d7bed`). No original closure or change to the other four scoped ranks.

[C1431](../certificates/C1431-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 181 additional quintuples, removing 181 minimum-rank-15 resource cases, leaving 1,184 (SHA-256 `9ab742ad3a36e922484c8486a0723ad9e25b2e261fbb4f46c00bf877e327c55c`). [C1432](../certificates/C1432-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 114 minimum-rank-56 resource cases, leaving 733 (67,383 across the four scoped ranks, SHA-256 `663f6b24b0bbeeabe38d64774ffefb3486773bbdcf246b07a1a2363be691a333`). No original closure.

[C1434](../certificates/C1434-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 91 additional quintuples, removing 91 minimum-rank-15 resource cases and leaving 1,093 (SHA-256 `d8dbf0b84f30abbc33283ecf35a6e277855f1a96a2cc0f81fb266dec0e49202c`).

**Separate minimum-rank-5 family.** Independent ascending enumeration and descending resource counting yield 7,179 multisets. C1305 pair/triple filters remove 2,181 and 214; C1313 removes another 3, leaving 4,781. [C1436](../certificates/C1436-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 291 quintuples, removing 291 resource cases and leaving 4,490 (SHA-256 `98c9f0a0c958b53a7e7c7e7086a02c62b08287c83e7b809f88d00201889393bf`). Neither certificate removes cases in the earlier four-rank resource frontier. No original closure.

[C1435](../certificates/C1435-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 66 further rank-56 complete resource cases, leaving 667 and 67,317 across the earlier four scoped ranks (SHA-256 `43636fc5b2f8b156526ff6f04cf5a0defde1b4ac677d04729d9e4663b6198d0a`). [C1437](../certificates/C1437-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 109 further rank-5 quintuples, removing 109 more resource cases and leaving 4,381 (SHA-256 `0aadede0461bcba37d467dc2e576234a9ad0cf11ce2fa2575bef62fcb2e665c1`). No original closure.

[C1438](../certificates/C1438-5901-u56-rank-quint-checkpoint/STATEMENT.md), [C1441](../certificates/C1441-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1443](../certificates/C1443-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 494, 142 and 73 additional minimum-rank-15 resource cases, leaving 384 (SHA-256 `d22cb4096e2446afd409245c5e06aa9488e99bbf4d73cbfb9a85644e23084154`). [C1439](../certificates/C1439-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 400 additional minimum-rank-5 cases, leaving 3,981 (SHA-256 `5716ea278535c2e3fbc2024bd6e0be157aefa7c9470d2f730a11a6d7e266a072`). [C1442](../certificates/C1442-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 66 minimum-rank-56 cases, leaving 601 and 67,251 across the earlier four scoped ranks (SHA-256 `60e93b808f791b9b8d171a5d994f68829e1990a2e387cd739601e5d6b6321ba1`). Exact cross-scope residual audit found no other effects. No original closure.

[C1444](../certificates/C1444-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 400 further quintuples, removing 400 minimum-rank-5 resource cases and leaving 3,581 (SHA-256 `b94c178ce3c8338c4442bb9fd11f235dcb81941411945449fea67a68d2e6cc56`). [C1446](../certificates/C1446-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 162 minimum-rank-56 full resource cases, leaving 439 and 67,089 across four earlier scoped ranks (SHA-256 `2532f955a2ab9b02e72d2af1746ac838e425cc6ce16c320daa1ff45289beb7d3`). No cross-scope effect or original closure.

[C1447](../certificates/C1447-5901-u56-rank-quint-checkpoint/STATEMENT.md), [C1449](../certificates/C1449-5901-u56-rank-quint-checkpoint/STATEMENT.md), [C1450](../certificates/C1450-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1451](../certificates/C1451-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude another 108, 43, 20 and 76 minimum-rank-15 resource cases, leaving 137 (SHA-256 `fbeae8e209eaab22ca539aea4ed64b260423d8f4b5b30327ced1a991717e9cf3`). The deferred-largest-rank exact traversal provides the new independent paired searches. [C1448](../certificates/C1448-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 61 more minimum-rank-56 resource cases, leaving 378 and 67,028 across the earlier four scoped ranks (SHA-256 `4f6e7a48928e22489418873e1527d3ccb95bc4c8224eba9cc5e34a3ea410662b`). No cross-scope effects or original closure.

[C1452](../certificates/C1452-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes 31 further minimum-rank-15 resource cases; [C1455](../certificates/C1455-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes the final 106. [C1456](../certificates/C1456-5901-u56-minimum-rank15-complete/STATEMENT.md) independently reconstructs the complete 3,177-case resource census, dependency coverage, and twelve open original hypotheses, closing minimum rank 15 in this family. [C1453](../certificates/C1453-5901-u56-rank-quint-checkpoint/STATEMENT.md) excludes 83 additional minimum-rank-5 cases, leaving 3,498 (SHA-256 `75484ad2583f52a3bac137a4cbdcbd3faf981c107b6538a623ae564e42490b4d`). [C1454](../certificates/C1454-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) excludes another 80 minimum-rank-56 cases, leaving 298 and 66,948 across four scoped ranks (SHA-256 `805987d244baa48e7acfa88b400ca77f1b018e6af2f933e29053a0e99a81ab7c`). Exact cross-scope audit found no other effects; the unrestricted range remains unchanged.

[C1457](../certificates/C1457-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 139 additional full minimum-rank-56 resource cases, leaving 159 and 66,809 across four earlier scoped ranks (SHA-256 `d82784ae1d9c6d8da869faebaf026ea2e1d346cf2fc154da912a41ee8216e420`). [C1458](../certificates/C1458-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1460](../certificates/C1460-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude another 317 and 310 minimum-rank-5 resource cases respectively, leaving 2,871 (SHA-256 `4364ea6a049af09cbe55953cb0a3b98c32445697a121d7f0c985edff1a7a7216`). No cross-scope effects or original closure.

[C1461](../certificates/C1461-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 24 further minimum-rank-56 resource cases, leaving 135 and 66,785 across four earlier scoped ranks (SHA-256 `2e6a092848dcbfe47b1204865c4b5ac8db5ea2508d759d344ff86c514ed56434`). [C1462](../certificates/C1462-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 197 more minimum-rank-5 cases, leaving 2,674 (SHA-256 `cf1770d9684e9578dfb3e02ba7e08ba4a5d464ecb680f3620a4a0764df9197bf`). No cross-scope effects or original closure.

[C1463](../certificates/C1463-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1466](../certificates/C1466-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 293 and 10 further minimum-rank-5 resource cases, leaving 2,371 (SHA-256 `81c30080b06a31d825405ac14665e897173d10fc85c78faa90d4b4512fae5c33`). [C1464](../certificates/C1464-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) and [C1465](../certificates/C1465-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently exclude another 20 and 31 minimum-rank-56 full resource cases. The residual is 84 at rank 56 and 66,734 across four earlier scoped ranks (SHA-256 `8c9dce7600efb945015eaa223f311e0bde13c92c2135c919fd87e22ac0b1b08f`). Exact overlap audit finds no other effects. No original closure.

[C1468](../certificates/C1468-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 16 further minimum-rank-56 full resource cases, leaving 68 and 66,718 across four earlier scoped minimum ranks (SHA-256 `cbed3ae8d7a3f9a30be75fe151c2dda3eaf99191ea903d795fc59fa040a1c533`). [C1469](../certificates/C1469-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1471](../certificates/C1471-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 169 and 32 further minimum-rank-5 resource cases, leaving 2,170 (SHA-256 `7a7c4d15898aa98ecca323df72e729fb5d92bd6961dd7b3652cf21485a9de0ec`). Exact cross-scope audit finds no other effects. No original closure.

[C1472](../certificates/C1472-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes one further minimum-rank-56 full resource case, leaving 67 and 66,717 across four earlier scoped ranks (SHA-256 `51e0a2a25a79d6152878ab355496f2d2a176e64b9287ce835c39e584380de263`). No original closure.

[C1474](../certificates/C1474-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1478](../certificates/C1478-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 111 and 89 further minimum-rank-5 resource cases, leaving 1,970 (SHA-256 `2445a54fddd048c0f7477e7d54bce8883b6f410d08cbccd9abfcd678ba8dff6c`). [C1477](../certificates/C1477-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes eight further minimum-rank-56 full resource cases, leaving 59 and 66,709 across four earlier scoped ranks (SHA-256 `9590f8dd65a1a467ea46f994802a53b0a170f1cc324aa1e62dd11026c7750c74`).

**Separate minimum-rank-20 family.** Independent ascending enumeration and descending counting yield 4,620 resource multisets. Prior C1305 pair/triple filters remove 372 and 91; C1313 removes 11, C1326 four, and C1349 and C1352 five each, leaving 4,132. [C1475](../certificates/C1475-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) and [C1480](../certificates/C1480-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently exclude 59 and 41 complete cases, leaving 4,032 (SHA-256 `27d3324d7852aecc1590e885b7059d508165d39d9d4dc24ea76924006116715a`). Cross-scope audit confirms no other effects. No original closure.

[C1481](../certificates/C1481-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 19 further minimum-rank-56 full resource cases, leaving 40 and 66,690 across four earlier scoped minimum ranks (SHA-256 `8f50f11a1150c3c9af09716671bc24e8d91e7c9ffb70d6a2686adc4c4ddbd9c2`). [C1482](../certificates/C1482-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 589 further minimum-rank-5 resource cases, leaving 1,381 (SHA-256 `1a9a11047c1356faecc30bc1d8ef7bd19e56a835f6e4ab79c1d9e48f2a4d4297`). Exact cross-scope audit finds no other effects. No original closure.

[C1483](../certificates/C1483-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) and [C1486](../certificates/C1486-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently exclude 16 and two further full minimum-rank-56 resource cases, leaving 22 and 66,672 across four earlier scoped ranks (SHA-256 `8e67df0d090d0851f08a2ceb24120629a133248dfead0daafc73fe891a32601d`). [C1484](../certificates/C1484-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1485](../certificates/C1485-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 680 and 285 further minimum-rank-5 resource cases, leaving 416 (SHA-256 `6e2c90eba11e2343c2c9a88ab58007543aa0f1ebdb05e83c1855c6955e351010`). Exact cross-scope audit finds no other effects. No original closure.

[C1488](../certificates/C1488-5901-u56-rank-quint-checkpoint/STATEMENT.md), [C1489](../certificates/C1489-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1491](../certificates/C1491-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude the remaining 35, 205 and 176 minimum-rank-5 resource cases. [C1492](../certificates/C1492-5901-u56-minimum-rank5-complete/STATEMENT.md) independently reconstructs the complete 7,179-case resource census, dependency coverage and six open original hypotheses, closing minimum rank 5 in this family. [C1490](../certificates/C1490-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 200 further minimum-rank-20 cases, leaving 3,832 (SHA-256 `f37660d17397d58cc181a63adba589e1eaea614fd794c8e783a0a52adb41e08b`). Exact overlap audit found no other effects. The unrestricted range remains unchanged.

[C1493](../certificates/C1493-5901-u56-rank-six-mask-checkpoint/STATEMENT.md), [C1494](../certificates/C1494-5901-u56-rank-six-mask-checkpoint/STATEMENT.md), [C1496](../certificates/C1496-5901-u56-rank-six-mask-checkpoint/STATEMENT.md), [C1498](../certificates/C1498-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) and [C1499](../certificates/C1499-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently exclude 8, 3, 5, 2 and 2 further minimum-rank-56 resource cases respectively. Only two cases remain at this rank, and 66,652 across the four earlier scoped minimum ranks (SHA-256 `f8f7b0d318de57614c85c1a39101c03e7fe28753c5dfc657e8d3d592b4082d58`). [C1495](../certificates/C1495-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 200 further minimum-rank-20 cases, leaving 3,632 (SHA-256 `9240cfdd3f1cb6b5ac2c572ea2fe94211e24ac47c476d9e8a5919cf9af58b892`). No original closure.

[C1500](../certificates/C1500-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 200 minimum-rank-20 full resource cases using generalized deferred geometry, leaving 3,432 (SHA-256 `4f7427de6b016e3c376829813a45f8a4d0a7242cd1dadb906f4a01b2008ebbbb`). No original closure.

[C1502](../certificates/C1502-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes one further minimum-rank-56 full resource case. Only one case remains at that rank, and 66,651 across the four earlier scoped ranks (SHA-256 `e8f6bd309fd01d53546fd8e6b8526c6dd06773d52aeb803398f1dbb7cd9b5f68`). [C1503](../certificates/C1503-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 105 minimum-rank-20 cases, leaving 3,327 (SHA-256 `b9ef5bff1ef486605dd31e933bdfee8e3af7ee1993a2b0f29a428d400ec8a138`). No original closure.

[C1509](../certificates/C1509-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes the final minimum-rank-56 full resource case using a larger identity anchor. [C1510](../certificates/C1510-5901-u56-minimum-rank56-complete/STATEMENT.md) independently reconstructs all 20,655 resource multisets, their complete dependency coverage and the eighteen original hypotheses, closing minimum rank 56 in this family. Across the three other earlier scoped ranks 66,650 remain (SHA-256 `9b35048c3647ac3df018e3c8c023e146beb7b92cee63f041940a6bbae7049825`). [C1505](../certificates/C1505-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 95 further minimum-rank-20 cases, leaving 3,232 (SHA-256 `b74947d6f6b13de87316c7692db360334eb274816cda7613dd521ad9c58c3947`).

**Separate minimum-rank-14 family.** Independent ascending enumeration and descending counting yield 11,020 resource multisets. Prior C1305 pair and triple filters remove 1,540 and 289; C1313 removes ten and C1326 five, leaving 9,176. [C1507](../certificates/C1507-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1508](../certificates/C1508-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude another 100 and 100 complete minimum-rank-14 cases, leaving 8,976 (SHA-256 `e56970c831a91f2907865e383baa84ac1abc12f53dc57cecb09e78badcb0bb8e`). The unrestricted range remains unchanged.

[C1511](../certificates/C1511-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) and [C1514](../certificates/C1514-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently exclude 200 and 400 more minimum-rank-20 resource cases, leaving 2,632 (SHA-256 `9b97154d2e03c6f7ed8952fdcccb7b6b59b08a321bfdf69f52f2cd90f3fa579a`). [C1513](../certificates/C1513-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1515](../certificates/C1515-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 100 and 100 more minimum-rank-14 cases, leaving 8,776 (SHA-256 `8b83d68e840c10ea1295bb7d2bcedbf7a0100744288b3be610555734892f80c5`). These are scoped resource exclusions only; no original closure or unrestricted bound change.

[C1516](../certificates/C1516-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) and [C1518](../certificates/C1518-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently exclude another 200 and 400 minimum-rank-20 resource cases respectively, leaving 2,032 (SHA-256 `57251b95104c08525f8c9ebc11e111cc2358c308954d5b2fff221393cbec463a`). [C1517](../certificates/C1517-5901-u56-rank-quint-checkpoint/STATEMENT.md), [C1519](../certificates/C1519-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1520](../certificates/C1520-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 300, 100 and 100 minimum-rank-14 cases, leaving 8,276 (SHA-256 `3c2c5d5e2ca40de945423f7f6be00652dc2ae3d0282bdebc486bb5bea09c24b3`). The original frontier and unrestricted range remain unchanged.

**Separate minimum-rank-24 family.** Independent ascending enumeration and descending counting yield 6,643 full resource multisets. The C1305 pair and triple filters, C1313 quadruples, C1326 six-tuples and C1337, C1340, C1341, C1343, C1346, C1349, C1352 and C1355 exclusions leave 5,788. [C1521](../certificates/C1521-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 100 quintuples, removing 146 further rank-24 cases and leaving 5,642 (SHA-256 `bec65adce26decf72385cdf2e748a9d5b99d263d60a4c94f43435d0fd6956776`). The same quintuples remove 40 minimum-rank-30 and two minimum-rank-64 cases, leaving 66,608 combined across the three earlier ranks (SHA-256 `91a82bb9b602532710d9c367cba7676f501fb5ee34e74705cf3e187ab2b1021e`).

[C1522](../certificates/C1522-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) and [C1524](../certificates/C1524-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently exclude another 200 and 100 minimum-rank-20 cases, leaving 1,732 (SHA-256 `d8e9605a43f3242966cb5140a523b06901bcdbe1a7de3e9f38224170c0a3e2f1`). [C1523](../certificates/C1523-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 300 more minimum-rank-14 resource cases, leaving 7,976 (SHA-256 `6e20729978b5381367efbd217517da1eb8cfe6b6f66582d83549ba7f17447ba1`). None is an original-hypothesis closure or unrestricted bound change.

[C1525](../certificates/C1525-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes another 300 minimum-rank-14 resource cases, leaving 7,676 (SHA-256 `d6783cc0115dddd8da42c33078a1f8e30b631ba4cd042782a2ddffa662c9e666`). [C1526](../certificates/C1526-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 100 quintuples, removing 102 minimum-rank-24 cases, leaving 5,540 (SHA-256 `3783a4a7a2a1fb6a85ee6a03c617514733330429302512e30206eaae3e28d0a6`); the same exclusions remove 30 minimum-rank-30 and ten minimum-rank-64 cases, leaving 66,568 combined across the three earlier ranks (SHA-256 `0eb58da017547b95a3bb559f6e47fb7d2305a55d8604f9e6e5b02fe8168fec76`). [C1527](../certificates/C1527-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 100 minimum-rank-20 cases, leaving 1,632 (SHA-256 `b1847ab28415e2b0e0fd44c6c6c69450f5c68caa38fa056bbb1c821b9aed13b4`). No original closure or unrestricted bound change.

[C1528](../certificates/C1528-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes another 400 minimum-rank-20 cases, leaving 1,232 (SHA-256 `00b212568fc25e88face847ff4042c08d19a987de8d7b0ed59c53775c9702d2b`). [C1529](../certificates/C1529-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes another 100 minimum-rank-14 cases, leaving 7,576 (SHA-256 `46725cdf01369481d2c2dce06a792bf9a397555a7443dd96eb24710a135200e6`). [C1530](../certificates/C1530-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 100 quintuples, removing 108 minimum-rank-24 cases, leaving 5,432 (SHA-256 `3afce3c89d6fcb69d58a9881da3ab4be11772a2c09c94cc207eaa20b5ee71d44`); the same exclusions remove 30 minimum-rank-30 and two minimum-rank-64 cases, leaving 66,536 combined across the three earlier ranks (SHA-256 `73e1672cea57593089ce5eac152d66be6c9aae26f7102b1a7133b5fa0f23c789`). No original closure or unrestricted bound change.

[C1531](../certificates/C1531-5901-u56-rank-six-mask-checkpoint/STATEMENT.md), [C1533](../certificates/C1533-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) and [C1535](../certificates/C1535-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently exclude 400, 200 and 245 respectively from minimum rank 20, leaving 387 (SHA-256 `4ba9deece7a924ce2ac8ebb5022c274c7860582e30e8254381f407c9185eb97f`). [C1532](../certificates/C1532-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 300 minimum-rank-14 cases, leaving 7,276 (SHA-256 `3e981ba274d20a5da2f4c9f7d0aa5e3fd6d4719f6dac34703a9754e1fcf22f8a`). [C1534](../certificates/C1534-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 100 quintuples removing 100 minimum-rank-24 cases, leaving 5,332 (SHA-256 `f2952bb031b37f3e391f25aab17a431c810e8924d98ebcd298efabd2b7e3400c`); the same exclusions remove ten minimum-rank-30 and eight minimum-rank-64 cases, leaving 66,518 combined across the three earlier ranks (SHA-256 `e7c63ef2830fe3d7027bc9fadc0b72789810447d2867510522f67a200f613bbf`). No original closure or unrestricted bound change.

[C1536](../certificates/C1536-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1540](../certificates/C1540-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 100 minimum-rank-14 cases each, leaving 7,076 (SHA-256 `38abc68007a40fa75b434be4ce5f8cba4984c1bc94c49da6a5770942111c3182`). [C1538](../certificates/C1538-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 225 more minimum-rank-20 cases, leaving 162 (SHA-256 `a794b875fec84da67b4dfa9a6f3dd9ca3d2c714f6cc1f85e7913bca34e265cbe`). [C1539](../certificates/C1539-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 100 quintuples, removing 100 minimum-rank-24 cases, leaving 5,232 (SHA-256 `ae72fabe53eacb3aaef168968f034df51b47754ac9eb744bddc0c396f50a6d55`); the same exclusions remove 24 minimum-rank-30 and six minimum-rank-64 cases, leaving 66,488 combined across the three earlier ranks (SHA-256 `5ce97fab8d8eff584ed5bbbcd3fb9aad83d4ba08c033dac93e3d898eef11e14a`). No original closure or unrestricted bound change.

[C1541](../certificates/C1541-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently excludes 79 more minimum-rank-20 cases, leaving 83 (SHA-256 `cb7bc2d9b122b1bc468a1c19e8ef784b346cfdfc0e1048931ccaa5fb3760d337`). No original closure or unrestricted bound change.

[C1542](../certificates/C1542-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) and [C1546](../certificates/C1546-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently exclude 45 and 29 more minimum-rank-20 cases, leaving nine (SHA-256 `c58b5bd63e7931f2b6ffbbbff590eca2e517eb6ba9b350ad74d5a410022977b4`). [C1543](../certificates/C1543-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 300 minimum-rank-14 cases, leaving 6,776 (SHA-256 `1374b11d3a4f6c7aaf0acb0965b6b86661f085ab9abb2934d11c9ab1592b1f7b`). [C1544](../certificates/C1544-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 300 quintuples removing 300 minimum-rank-24 cases, leaving 4,932 (SHA-256 `164ce0d9fb994415d11a4a6d81fb5e9c8b0f340f05f39cb6c439160e0b0e9d15`); the same exclusions remove 20 minimum-rank-30 and 48 minimum-rank-64 cases, leaving 66,420 combined across the three earlier ranks (SHA-256 `93783aab377aa167fe3247c059f5e5ce4d7e6e7bb2e6c4b07a29128158419aec`). No original closure or unrestricted bound change.

[C1547](../certificates/C1547-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) and [C1548](../certificates/C1548-5901-u56-rank-six-mask-checkpoint/STATEMENT.md) independently exclude the final six and three minimum-rank-20 resource cases. [C1549](../certificates/C1549-5901-u56-minimum-rank20-complete/STATEMENT.md) independently reconstructs all 4,620 multisets and their complete dependency coverage, closing twelve original pattern-position hypotheses. [C1550](../certificates/C1550-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 300 more quintuples, removing 300 minimum-rank-24 cases, leaving 4,632 (SHA-256 `8d1e0dece55f472e8eba18c2aacf37e88a0fdb80cd83d0339979ca9fdceb2754`); it also removes 42 minimum-rank-64 cases, leaving 66,378 combined across three earlier ranks (SHA-256 `978ced9476b4d9e53ba53bd30120928f014fb573f7e6c174333f85cfec4d961c`). The unrestricted range remains unchanged.

[C1552](../certificates/C1552-5901-u56-rank-quint-checkpoint/STATEMENT.md), [C1553](../certificates/C1553-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1555](../certificates/C1555-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 400, 300 and 100 minimum-rank-14 cases, leaving 5,976 (SHA-256 `da706e1040ebfdb128fd2be3d23ccf87fc56f120beee985a27c2821d9cf02171`). [C1554](../certificates/C1554-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1556](../certificates/C1556-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 200 and 400 minimum-rank-24 cases, leaving 4,032 (SHA-256 `423f2f22ff5921ec847d6bbbd376fb64d1e0994e56a9ea3422e3d522ce19d16c`); these also exclude 228 minimum-rank-30, eight minimum-rank-59 and 60 minimum-rank-64 cases, leaving 66,082 across three earlier scoped ranks (SHA-256 `158721e8c4b4be8b6946ceaf2026081aa045944a4be1b58e5920cccec12b62e3`). No original closure or unrestricted bound change.

[C1557](../certificates/C1557-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 400 more minimum-rank-14 cases, leaving 5,576 (SHA-256 `a5f14c994817ecb3b6f5ed56ba8da321f675d5ef3bb37b2fbe7591d49472d54b`). [C1558](../certificates/C1558-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 300 more quintuples removing 300 minimum-rank-24 cases, leaving 3,732 (SHA-256 `9b24b236b5269ac94c6fe66743ccd2029cc4b92c988b11ee991c6b13d76f8f25`); these also exclude 52 minimum-rank-30 and 44 minimum-rank-64 cases, leaving 65,986 across three earlier scoped ranks (SHA-256 `dcc316336c8c2c080aa04976d89ceaa8ae23cca2c98e3e5ef8b72ff0b099592c`). No original closure or unrestricted bound change.

[C1559](../certificates/C1559-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 300 more minimum-rank-14 cases, leaving 5,276 (SHA-256 `b3a4c315b24cec533bd9d0cc23ea6998de12f1f4210b5232ebca0717fbd23293`). [C1560](../certificates/C1560-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 100 more quintuples removing 100 minimum-rank-24 cases, leaving 3,632 (SHA-256 `31757598895d33ffee3781ffe40507278e56c54002d4d9e2f7d75d2414e52dba`); these also exclude 20 minimum-rank-64 cases, leaving 65,966 across three earlier scoped ranks (SHA-256 `e21e5efcc96edefa32856b00e2182fc03d91c0e007cdace862f0842ebbb6053d`). No original closure or unrestricted bound change.

[C1561](../certificates/C1561-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 100 more minimum-rank-14 cases, leaving 5,176. [C1562](../certificates/C1562-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1563](../certificates/C1563-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 500 and 100 minimum-rank-24 cases, leaving 3,032; together they also remove 60 minimum-rank-30 and 92 minimum-rank-64 cases, leaving 65,814 across three earlier scoped ranks. [C1564](../certificates/C1564-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) verifies 200 exact quadruple incompatibilities using larger identity anchors and a deferred mask. Exact subset filtering removes another 181 minimum-rank-14 cases, leaving 4,995 (SHA-256 `136e4008e520faeaefaa8e718e3aa8b9db8851b916cdd927cd65c1f8ca19386b`), and 61 minimum-rank-24 cases, leaving 2,971 (SHA-256 `b38a04ad3b82e0aa5dabf139e8c52fd0cd16a383075c818a845fcb2b6ba9a7e1`). The same quadruples remove 651 minimum-rank-30, 250 minimum-rank-59 and 1,550 minimum-rank-64 cases, leaving 63,363 combined (SHA-256 `8f0c3f47a84549f0b846bfa2319ab76e0daf8e47e564339f660b91a57dc3e17a`). No original closure or unrestricted bound change.

[C1565](../certificates/C1565-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 300 quintuples, removing 290 minimum-rank-14 cases. [C1566](../certificates/C1566-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes another 400 quadruples, removing a further 338 minimum-rank-14 cases, leaving 4,367 (SHA-256 `b5d458da6722e75bfc771de9d28f70dfd4d58f9d0b5f8ff74dad8320e410dc56`), and 98 minimum-rank-24 cases, leaving 2,873 (SHA-256 `aabcad9e39fc475854b6a940dc7aac800cc0797617ca486dd52b6b6c05b6b69f`). The same quadruples remove 551 minimum-rank-30, 308 minimum-rank-59 and 1,184 minimum-rank-64 cases, leaving 61,320 combined (SHA-256 `68e33f21b7208243a8c94da6fe80aadf14258c74d58a2efa94f5a42094830d33`). No original closure or unrestricted bound change.

[C1567](../certificates/C1567-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 400 more quintuples, removing 371 minimum-rank-14 cases after previous quadruple exclusions, leaving 3,996 (SHA-256 `74c4fca6ac5fd35f63a3b4a02efcc11e662cc31fdf886e79c937461143265f24`). No original closure or unrestricted bound change.

[C1569](../certificates/C1569-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 100 quintuples, removing 91 minimum-rank-14 cases, leaving 3,905 (SHA-256 `ed4e333db6f2945659c0367eda031336edb2b253e169f413dfcb79c7214971ab`). [C1570](../certificates/C1570-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 100 quintuples, removing 99 minimum-rank-24 cases, leaving 2,774 (SHA-256 `72910efff521cd01545083409466cac5a8e331dd447b07e1d633fe4b6f7c51d3`); the same exclusions remove 16 minimum-rank-30 cases, leaving 61,304 across three earlier scoped ranks (SHA-256 `b9dbd849defbb881bbee7f3dd1ec46fb35700c44bd00b4fd4095f1d6e0938670`). No original closure or unrestricted bound change.

[C1571](../certificates/C1571-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes another 495 quadruples, removing 511 minimum-rank-14 cases, leaving 3,394 (SHA-256 `5f5eaf26d2cd41bbbd3575705a868cc08f8e3077fa4f32b83ce7eb305158ac5`), and 213 minimum-rank-24 cases, leaving 2,561 (SHA-256 `e21f56a7fc84b55bf28c67e38131eef7c742553a0739ffa0aac31efb5a6a19ef`). The same quadruples remove 137 minimum-rank-59 and 27 minimum-rank-30 cases, leaving 61,140 combined (SHA-256 `ef7a352c49d74ad005494a2599a205f4b9f1886f567a1a07b80edb43203ce2ec`). No original closure or unrestricted bound change.

[C1572](../certificates/C1572-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes 99 further quadruples, removing 95 minimum-rank-14 cases, 31 minimum-rank-24 cases and 55 earlier-rank cases (31 rank 59, 22 rank 64, two rank 30). [C1573](../certificates/C1573-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 500 more quintuples, removing 454 minimum-rank-14 cases after overlap filtering, leaving 2,845 (SHA-256 `c59dc48c8b815bcbf5ca8146ad42938ca4a6e59a84374990364c50afdf5f2c24`). [C1574](../certificates/C1574-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 400 quintuples, removing 368 minimum-rank-24 cases, leaving 2,162 (SHA-256 `e803597118cd85b0c724e05322df9653e1f6c4bc4d0069829c60a6b4afd642fd`), and 54 earlier-rank cases. The combined earlier-rank residual is 61,031 (SHA-256 `ba13a0a22fe08e985857a2f2d81066e46afbd0195ba7c1bfc4eb6a549016df9a`). No original closure or unrestricted bound change.

[C1575](../certificates/C1575-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 200 quintuples, removing 147 minimum-rank-24 cases after overlap filtering, leaving 2,015 (SHA-256 `8a6464ca065a08304c49fa123b7f20d6db112580cdea6e4bd86a0dd3e2818b76`); it also removes 28 minimum-rank-64 cases, leaving 61,003 across three earlier scoped ranks (SHA-256 `ea04706a583e82a762a2eab66ff6b7e26e288be26aaeebc98880e2418bba59ab`). No original closure or unrestricted bound change.

[C1577](../certificates/C1577-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes another 300 quadruples, removing 294 minimum-rank-14 cases, leaving 2,551 (SHA-256 `fb8f2d53fb327c6e7a05d2e0dbc4f389a76513d703437533c9d285223be89c16`), and 84 minimum-rank-24 cases, leaving 1,931 (SHA-256 `aeba5052e8d656720218c9e05a8a1d28c6b54fcded6e10557a1a76931b47a754`). The same quadruples remove 258 minimum-rank-30, 167 minimum-rank-59 and 479 minimum-rank-64 cases, leaving 60,099 combined (SHA-256 `2a380b293bdf8f3a39552c4d329d2a65cc0d51a86a72aac0aa5de36fb98f6751`). No original closure or unrestricted bound change.

[C1578](../certificates/C1578-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes another 199 quadruples, removing 193 minimum-rank-14 cases, leaving 2,358 (SHA-256 `b4e5c7e5cedc2b872771c509aba4b784cbbd91489024491515487b95fa4a71e8`), and 97 minimum-rank-24 cases, leaving 1,834 (SHA-256 `019f32625707904c720f19d32f1ab380e5cd3a214f4109e7cb1d34996bdfa68e`). The same quadruples remove 19 minimum-rank-30, 207 minimum-rank-59 and 400 minimum-rank-64 cases, leaving 59,473 combined (SHA-256 `ff55e85948f5f87e6ea965611cebff6b59eb87bf23ae779fcc9506f406072df0`). No original closure or unrestricted bound change.

[C1579](../certificates/C1579-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes 100 quadruples, removing 90 minimum-rank-14 cases, 46 minimum-rank-24 cases and 195 earlier-rank cases. [C1580](../certificates/C1580-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 100 quintuples, removing three more minimum-rank-14 cases after overlap filtering; 2,265 remain (SHA-256 `133e6f9275db93a8c99b64bde0976d29570fa4343e5014ddf6f8fc6cba46a584`). [C1581](../certificates/C1581-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1582](../certificates/C1582-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 100 quintuples each, removing 61 and 31 minimum-rank-24 cases respectively; 1,696 remain (SHA-256 `38b141730c46c0e2d2cbe609e2fc18b111e5573ae7c8fe85fc88cf80971dd82c`). C1581 also removes eight minimum-rank-64 cases, leaving 59,270 across three earlier scoped ranks (SHA-256 `99df65eccfa0636411bb523aaa53b2fb7af566e1cbeed7a9c1ad9e6df056ea49`). No original closure or unrestricted bound change.

[C1583](../certificates/C1583-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes another 196 quadruples, removing 59 minimum-rank-14 cases, leaving 2,206 (SHA-256 `cab2911dafa020c7fb2b40ba0731c3dc757ab0b5a0831f5f5d2bdaed59273744`), and 178 minimum-rank-24 cases, leaving 1,518 (SHA-256 `99f4ce220fcd4525b9f9962cff77068f2260e64fff8e591b12e4a528daf163d9`). The same quadruples remove two minimum-rank-30, 83 minimum-rank-59 and 51 minimum-rank-64 cases, leaving 59,134 combined (SHA-256 `f198f5d54c6fd6a3d8b42ed1ab019d9bb9b0dbf1df00353087026b56b247469c`). No original closure or unrestricted bound change.

[C1584](../certificates/C1584-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1585](../certificates/C1585-5901-u56-rank-quint-largeanchor-checkpoint/STATEMENT.md) independently exclude 200 and 100 quintuples, removing 64 and 66 minimum-rank-14 cases after overlap filtering; 2,076 remain (SHA-256 `6849b2a8e813049e8469c6255e1ca729e1c7247258199909a674c66eee85782f`). [C1586](../certificates/C1586-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently excludes 200 quintuples, removing 95 minimum-rank-24 cases, leaving 1,423 (SHA-256 `6ca2ea0657f4f50f006c13d07b0c0105d7686358194be2a5b6f59d9a539483d1`), and ten earlier-rank cases, leaving 59,124 combined (SHA-256 `b8de8c86a2be460112c52bc9c0f2a1496d4e5460b6b7919268490765f1ef3538`). No original closure or unrestricted bound change.

[C1587](../certificates/C1587-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1588](../certificates/C1588-5901-u56-rank-quint-largeanchor-checkpoint/STATEMENT.md) independently exclude 627 and 196 quintuples, removing 343 and 157 minimum-rank-24 cases and 28 earlier-rank cases after overlap filtering. [C1589](../certificates/C1589-5901-u56-rank-quint-checkpoint/STATEMENT.md) and [C1590](../certificates/C1590-5901-u56-rank-quint-largeanchor-checkpoint/STATEMENT.md) independently exclude 360 and 105 quintuples, removing 176 and 70 minimum-rank-14 cases. [C1591](../certificates/C1591-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes another 99 quadruples, removing 21 minimum-rank-14 cases, leaving 1,809 (SHA-256 `7c8e8fc536c7c2c8d54cc8874518a7c95187b39f5150a54ed7d7de0e0d33a3e3`), and 14 minimum-rank-24 cases, leaving 909 (SHA-256 `1b5c272265702c6f7f7a341f28f36b342bfebf416f93df09fbb8782aefe5c5b0`). The same quadruples remove six minimum-rank-30, 72 minimum-rank-59 and 62 minimum-rank-64 cases, leaving 58,956 combined (SHA-256 `b4b845c316792ed0caa6a9302fcd11614382b9fbc4f01ea02004d12b031b663b`). No original closure or unrestricted bound change.

[C1592](../certificates/C1592-5901-u56-rank-quint-mixedanchor-checkpoint/STATEMENT.md) independently excludes another 248 quintuples using two exact deferred geometries, removing 69 minimum-rank-14 cases, leaving 1,740 (SHA-256 `751274adb3d78f705b0e839d3775d44ad4715b0c6d63ddd20bd2f2f2e5f38859`), and 125 minimum-rank-24 cases, leaving 784 (SHA-256 `327a703f12bb4237cdc41e816f3afd10abe572909ab17f90e3c4fe6f231e55ed`). The same quintuples remove 76 minimum-rank-64 cases, leaving 58,880 combined (SHA-256 `fc08dc09c2f1b9748981a6bda227be4dfe405f39fcc90bbda5baf604aee0fe5a`). No original closure or unrestricted bound change.

[C1593](../certificates/C1593-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes 200 quadruples, removing 87 minimum-rank-14 cases, leaving 1,653 (SHA-256 `65676b8037801ece3e0c513178bdc151ac1322185eb0c91e2edece3b8d46c0e2`), and 28 earlier-rank cases (25 rank 59 and three rank 64), leaving 58,852 combined (SHA-256 `9a3a6f602e4aa63e51aa46bd379c290884c582f4eaf6616d9d59b5dfdcb98a22`). Minimum rank 24 is unchanged at 784. No original closure or unrestricted bound change.

[C1594](../certificates/C1594-5901-u56-rank-quint-mixedanchor-checkpoint/STATEMENT.md) independently excludes another 347 quintuples, removing 94 minimum-rank-14 cases and 174 minimum-rank-24 cases, together with 26 minimum-rank-64 cases. [C1595](../certificates/C1595-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) independently excludes 192 further quadruples, removing 65 minimum-rank-14 cases, leaving 1,494 (SHA-256 `bfcf0f33406def2f26694b430faed1702cc991f75664ad60efbf610dddea2b79`), and four minimum-rank-24 cases, leaving 606 (SHA-256 `b37beea192d6734794cbe3261a96e039ae67639b6a6696f1f0f662a22e908476`). The same quadruples remove 50 minimum-rank-30, 158 minimum-rank-59 and 210 minimum-rank-64 cases, leaving 58,408 combined (SHA-256 `2fdf3f51fab7ba4cfc91ef4d78984f84fbbfa957d7c13ea785c8d97b2a9112f4`). No original closure or unrestricted bound change.

[C1596](../certificates/C1596-5901-u56-rank-quint-mixedanchor-checkpoint/STATEMENT.md) independently excludes 996 quintuples using paired deferred geometries, removing 291 minimum-rank-14 cases, leaving 1,203 (SHA-256 `945c5903f6bc5ff1899f3129e000a19c6becbe6f80d53ce1af1f5bc37e22f76a`), and 510 minimum-rank-24 cases, leaving 96 (SHA-256 `7ae4fdb50a9b852b133422d60bf27f67dd937b070f548c4f029e222739709114`). The same quintuples remove 84 minimum-rank-64 cases, leaving 58,324 combined (SHA-256 `97bd7a1ad38cdb8a767ad775c422ff32382e54daab5660052b62500e7b34dc3d`). No original closure or unrestricted bound change.

[C1598](../certificates/C1598-5901-u56-rank-quint-mixedanchor-checkpoint/STATEMENT.md) independently excludes the final 96 minimum-rank-24 resource cases and 34 minimum-rank-64 cases. [C1599](../certificates/C1599-5901-u56-minimum-rank24-complete/STATEMENT.md) independently reconstructs all 6,643 multisets and their complete dependency coverage, closing twelve original pattern-position hypotheses. Across three earlier scoped ranks 58,290 remain (SHA-256 `37d6b162c1eccaf88aa7938459e89adcbfbdd442215542dc5c32576c43893525`). The unrestricted range remains unchanged.

[C1600](../certificates/C1600-5901-u56-rank-quint-mixedanchor-checkpoint/STATEMENT.md) independently excludes 1,268 quintuples, removing the final 1,203 minimum-rank-14 resource cases. [C1601](../certificates/C1601-5901-u56-minimum-rank14-complete/STATEMENT.md) independently reconstructs all 11,020 multisets and their complete dependency coverage, closing twelve original pattern-position hypotheses. Across three earlier scoped ranks 58,290 remain (SHA-256 `37d6b162c1eccaf88aa7938459e89adcbfbdd442215542dc5c32576c43893525`). The unrestricted range remains unchanged.

[C1603](../certificates/C1603-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) and [C1604](../certificates/C1604-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 400 quadruples and 800 quintuples. The earlier-rank resource frontier decreases from 58,290 to 58,101 (SHA-256 `cc38567128ac587e53c9d2bcfd59ad23b684543a36de656144c04d32e06d8927`). Minimum rank 19 has a complete 14,654-multiset initial census, 8,919 after earlier certificates, and now 7,659 unresolved (SHA-256 `006bc5219bc5911145c63d8571a2a4cc3309072bd179ee7f7d9a3f826495defa`). Neither certificate closes original hypotheses or changes the unrestricted bound.

[C1605](../certificates/C1605-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md), [C1606](../certificates/C1606-5901-u56-rank-quint-checkpoint/STATEMENT.md), [C1607](../certificates/C1607-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md), and [C1608](../certificates/C1608-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 800 quadruples and 976 quintuples. The earlier-rank resource frontier decreases from 58,101 to 57,112 (SHA-256 `944b1d7de929bae6d070787ba362d3304fa4eef1794cf21cf02ccc488f8dda8c`). Minimum rank 19 decreases from 7,659 to 6,129 (SHA-256 `4d501c722f334f3f2fc801085db1097bb98192f7d27ea3f65d4bc25bc972df17`). These are resource exclusions; original coverage remains 1,332/1,548 and there is no unrestricted bound change.

[C1610](../certificates/C1610-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) and [C1611](../certificates/C1611-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 399 quadruples and 572 quintuples. Earlier-rank resource cases decrease from 57,112 to 56,435 (SHA-256 `72461f4769014b7d870c971891b0315058a9ce5711ea924349e29eaba29bf0d8`); minimum rank 19 decreases from 6,129 to 5,312 (SHA-256 `155f7a9918290c488665713ed86f9ee48322ddc18111d24c4ef924bdd80ea25b`). No original hypotheses or unrestricted bound closure.

[C1612](../certificates/C1612-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md) and [C1613](../certificates/C1613-5901-u56-rank-quint-checkpoint/STATEMENT.md) independently exclude 396 quadruples and 846 quintuples. The earlier-rank resource frontier decreases from 56,435 to 55,552 (SHA-256 `032150b65cf3b645209fd005bffae439b05f406ddf56792f16e75c6368496e52`); minimum rank 19 decreases from 5,312 to 4,137 (SHA-256 `9eb0df6f4dfa5172d7463c2e69f50bbd9c3c9572ed5827e8a1607368dda68c8e`). Original coverage remains 1,332/1,548; no unrestricted bound change.

[C1615](../certificates/C1615-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md), [C1616](../certificates/C1616-5901-u56-rank-quint-checkpoint/STATEMENT.md), and [C1617](../certificates/C1617-5901-u56-rank-quint-largeanchor-checkpoint/STATEMENT.md) independently exclude 264 quadruples and 717 quintuples. The earlier-rank resource frontier decreases from 55,552 to 54,979 (SHA-256 `fbaa56c347a190bea037c53b236696a4148bbe3d8eed21f8a37e0b22665c8714`); minimum rank 19 decreases from 4,137 to 3,245 (SHA-256 `c36042ba6e7bc40ea3971a70d06f288c07017cd831159bd63a09019ea18e6fa0`). Original coverage remains unchanged; no unrestricted bound change.

[C1619](../certificates/C1619-5901-u56-rank-quad-largeanchor-checkpoint/STATEMENT.md), [C1620](../certificates/C1620-5901-u56-rank-quint-checkpoint/STATEMENT.md), and [C1621](../certificates/C1621-5901-u56-rank-quint-largeanchor-checkpoint/STATEMENT.md) independently exclude 169 quadruples and 753 quintuples. Earlier-rank resource cases decrease from 54,979 to 54,640 (SHA-256 `9e886c62d4172c4ab0286b64bca858bff8466df6815d92826e1aa2ef02e97879`); minimum rank 19 decreases from 3,245 to 2,402 (SHA-256 `638694907a138303940c4667e01c82d996a16f8c97809bd3cd2144ce1bb49556`). Original coverage remains unchanged; no unrestricted bound change.
