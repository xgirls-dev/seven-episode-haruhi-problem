# C997: Six joins at weight eight require deficit at least 51 at 5,901 plays

**Claim.** At 5,901 plays, a shortest seven-symbol superpermutation with six long joins of total weight eight must have corridor deficit at least 51. [C996](../C996-5901-weight-eight-six-joins-u48-u49/STATEMENT.md) rules out deficits through 49 in this family; the new search rules out deficit 50. This does not exclude 5,901. The unrestricted interval remains **5,901–5,905**.

At deficit 50 the capacity identity becomes C+q+7S=4. Hence S=0, and there are seven class-disjoint blocks on the open path with combined deficit 50, excess ten, and at most four q seams. There are two long-join multisets: four T3 plus two T4, or five T3 plus one T5.

We use the [C996 method](../C996-5901-weight-eight-six-joins-u48-u49/STATEMENT.md): generate the complete low-excess bank, independently check all possible first-block profiles, choose the direction with first rank at most last, and exhaust the allowable bridges with bad intermediate windows. At deficit 50 the 1,180,617-spelling bank filters to 1,178,938; 55,128 are resource-admissible starts before reversal, and 1,156 remain after it. C++ and Python agree on every ordered root.

Both join multisets were exhausted. The restarts partition some roots by literal first bridge, and some bridges by adjacent, disjoint intervals of the second spelling's filtered bank index. A completion under a fixed first bridge depends only on the normalized occupied class set, remaining resources, root rank and remaining join multiset; exact relabeling equivalences preserve the visit counts. The run recorded aliases only after a representative was exhausted and checked duplicate observed counts when available. Every timed-out slice was either resumed from its completed prefix or independently exhausted; unfinished portions were not credited. The last two roots in the one-T5 case were 1040 and 1129, and both completed without a terminal path.

| T3, T4, T5 | Visits by block depth (1 through 7) |
| --- | --- |
| 4, 2, 0 | 1,156; 1,519,356; 28,578,699; 64,645,108; 6,897,378; 2,948; 0 |
| 5, 0, 1 | 1,156; 13,656,914; 82,917,099; 115,625,350; 9,553,560; 3,134; 0 |

The ledger replays do not require the split logs or the alias algorithm. Run `python3 verify.py` for the uncapped exact traversal from both join multisets. The source, bank, and output hashes are checked, both root censuses are compared, and the literal C995 controls are repeated. Use `--smoke` for the controls and censuses only, or `--deficit 50 --slice LO HI` to replay a half-open range of roots.
