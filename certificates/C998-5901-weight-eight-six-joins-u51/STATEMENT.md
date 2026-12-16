# C998: Six joins at weight eight require deficit at least 52 at 5,901 plays

**Claim.** At 5,901 plays, a shortest seven-symbol superpermutation with six long joins of total weight eight must have corridor deficit at least 52. [C997](../C997-5901-weight-eight-six-joins-u50/STATEMENT.md) rules out deficits through 50 in this family; the new search rules out deficit 51. This does not exclude 5,901. The unrestricted interval remains **5,901–5,905**.

At deficit 51 the capacity identity is `C + q + 7S = 3`. It forces `S = 0`, leaving seven class-disjoint blocks on the open path. They have combined deficit 51, excess 11, and at most three `q` seams. The long joins are either four T3 and two T4, or five T3 and one T5.

As in [C996](../C996-5901-weight-eight-six-joins-u48-u49/STATEMENT.md), generate the complete low-excess spelling bank, use an independent resource and reversal census to identify the first blocks, and exhaust the long joins whose intervening six-symbol windows contain a repeated symbol. The 3,641,065-spelling bank filters to 3,601,546; there are 165,736 resource-admissible starts before reversal and 2,093 after it. C++ and Python agree on every ordered root.

For each join multiset we finished every root. For slower roots, the search was partitioned by literal first bridge, and then by disjoint half-open intervals of the filtered bank index for the second spelling. A restart credits only the completed prefix. Equal normalized occupied class sets with matching root rank, remaining resources, and remaining join multiset admit the same continuations under an alphabet relabeling. Aliases were credited only after a representative was exhausted. The two attached ledgers record the complete per-root visit counts:

| T3, T4, T5 | Visits by block depth (1 through 7) |
| --- | --- |
| 4, 2, 0 | 2,093; 4,786,613; 92,713,249; 209,715,844; 20,045,892; 5,628; 0 |
| 5, 0, 1 | 2,093; 41,498,115; 261,156,771; 361,151,620; 26,532,241; 6,382; 0 |

Run `python3 verify.py` for an uncapped exact traversal from both join multisets. The replay checks the hashes, independent root census, and literal C995 controls, then directly traverses the roots and compares all counters. It does not depend on split logs or credit from the relabeling aliases. For a shorter check use `--smoke`, or `--deficit 51 --slice LO HI` to replay a half-open range of roots.
