# C996: Six joins at weight eight require deficit at least 50 at 5,901 plays

**Claim.** At 5,901 plays, the family with six long joins of total weight eight must have deficit at least 50. [C995](../C995-5901-weight-eight-six-joins-u44-u47/STATEMENT.md) excludes deficits through 47 in this family; the new search excludes 48 and 49. This does not rule out length 5,901. The unrestricted interval remains **5,901–5,905**.

The capacity identity is C+q+7S=54−U, so S=0 for these deficits. All six long joins lie on the open path and split it into seven class-disjoint blocks. The block excess is U−40 and the open path can use at most 54−U prescribed q endpoint merges. Weight eight and six joins gives two multisets: four T3 plus two T4, or five T3 plus one T5. No exterior-ring placement is needed for the exclusion.

Use the reversal argument in [C986](../C986-5901-weight-nine-seven-joins/STATEMENT.md): rank block profiles by multiplicity then by the profile itself, keeping an orientation with first rank at most last. An independent enumeration of the two endpoint profiles and five intervening profiles checks the ordered root list against the C++ resource recurrence. The C++ search constructs the 8 T3, 44 T4, and 296 T5 endpoints with the required suffix overlap and only bad intermediate windows. It spells each eligible block from the identity, transports its class mask by a bijection of symbols, and rejects occupied-class intersections. To skip a batch of candidate masks it needs a class common to the batch that is already occupied; otherwise it checks the candidates individually.

The two unrestricted-orientation controls at deficit 47 reproduce the literal [C995](../C995-5901-weight-eight-six-joins-u44-u47/STATEMENT.md) depth counts. In the oriented search, every admitted root has an exact zero-terminal result. The initial timed sweeps did not count incomplete roots; each deferred root was rerun to completion.

| Deficit | T3, T4, T5 | Visits by block depth (1 through 7) |
| ---: | --- | --- |
| 48 | 4, 2, 0 | 302; 141,711; 2,203,434; 4,602,152; 485,214; 44; 0 |
| 48 | 5, 0, 1 | 302; 1,436,222; 7,193,888; 8,974,242; 724,464; 50; 0 |
| 49 | 4, 2, 0 | 545; 409,935; 6,850,588; 12,662,295; 1,002,707; 82; 0 |
| 49 | 5, 0, 1 | 545; 3,912,631; 20,747,439; 23,136,658; 1,367,767; 81; 0 |

The tab-separated ledgers have the exact visit vector for each zero-based root. Run `python3 verify.py` for a full replay with no time caps; add `--smoke` for the controls and independent censuses only, or use `--deficit 48 --slice LO HI` for a half-open root interval. The verifier pins source and bank hashes, and compares every replayed root's visit vector.
