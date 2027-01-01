# C1219: Five heavy outside-rank modes of U56 rank 9 are impossible by a union-of-placements obstruction

**Authors:** X Girls and Dot, 1 January 2027.

In the 5,901-play weight-seven/five-long-join ordinary S=0 six-block path family at U=56, E=16, Q<=4, suppose the minimum profile rank is a=9 and the minimum outside rank b is one of 648, 754, 835, 870, 887. The independently pinned bank assigns rank 9 to the singleton word of profile (4,0,0), and these five outside ranks to the five (36,16,q) profiles for q=4,3,2,1,0 respectively. Fix a B block of rank b and normalize its start to the identity. The five remaining blocks must use rank 9 or ranks >= b, and have total d=20, e=0, and at most 4-q leftover repeats. Exhaustively checking the actual bank profiles shows that only (4,0,0) is admissible. Thus each of the five remaining blocks is a relabeling of the singleton A word.

The A word occupies 74 rotation classes. Since blocks must occupy disjoint class masks, their five translations must cover 370 classes disjoint from B. For each of the 65,893 possible B words, enumerate all 5,040 relabelings of A, retain those disjoint from B, and examine the union of the retained A masks. The union is always smaller than 370, so five disjoint A copies cannot exist even if path-join constraints are ignored.

| B rank | Words | Largest disjoint A placement count | Largest union size |
|---|---:|---:|---:|
| 648 | 1,326 | 6 | 194 |
| 754 | 4,588 | 6 | 214 |
| 835 | 12,731 | 10 | 264 |
| 870 | 20,230 | 10 | 264 |
| 887 | 27,018 | 13 | 275 |

One implementation normalizes the literal identity A mask; the independent oracle traverses A from every literal starting state and checks union cardinality by a separate class-array tally. Both traverse each B word and produced byte-identical complete per-word ledgers. Every exclusion occurs at the first union check or insufficient placement count; no capped or unknown path is credited. The verifier independently streams the entire pinned bank, recomputes rank assignment and resource remainder, regenerates the exact selected B list, and reruns both checks before validating the full ledger hash and per-rank maxima.

This excludes five required outside ranks, covering 65,893 of the 82,309 grouped A9 re-anchor words from C1216's refinement. The remaining 16,416 words in other outside ranks are not excluded by this argument. This is a scoped partial resource-and-packing result, not a complete A9 family or unrestricted lower bound.
