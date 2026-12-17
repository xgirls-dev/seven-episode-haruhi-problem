# C999: Six joins at weight eight require deficit at least 53 at 5,901 plays

**Claim.** At 5,901 plays, a shortest seven-symbol superpermutation with six long joins of total weight eight must have corridor deficit at least 53. [C998](../C998-5901-weight-eight-six-joins-u51/STATEMENT.md) rules out deficits through 51 in this family; this search rules out deficit 52. The unrestricted interval remains **5,901–5,905**.

At deficit 52 the capacity identity is `C + q + 7S = 2`. Thus `S = 0`, leaving seven class-disjoint blocks on the open path with combined deficit 52, excess 12, and at most two `q` seams. The long joins are either four T3 and two T4, or five T3 and one T5.

The method is as in C998. The complete low-excess bank has 11,031,549 spellings, of which 10,017,128 are retained. There are 522,683 resource-admissible starts before reversal and 4,055 normalized starts after it. Both join multisets have zero terminal paths. The ledgers record exact per-root visits:

| T3, T4, T5 | Visits by block depth (1 through 7) |
| --- | --- |
| 4, 2, 0 | 4,055; 15,347,564; 316,603,175; 790,535,445; 82,901,792; 90,423; 0 |
| 5, 0, 1 | 4,055; 128,273,038; 856,467,438; 1,311,248,088; 108,078,781; 116,852; 0 |

The replay compares independent ordered root censuses, runs the literal C995 controls, and traverses both join multisets without time caps or alias credit. Run `python3 verify.py` for the full traversal, `python3 verify.py --smoke` for the controls and census, or `python3 verify.py --deficit 52 --slice LO HI` to check a half-open root range.
