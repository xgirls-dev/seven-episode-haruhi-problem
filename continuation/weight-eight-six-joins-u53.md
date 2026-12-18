# Deficit 53 search checkpoint: 17 December 2026

This is an **in-progress search record**, not a certificate or a new lower bound. It follows [C999](../certificates/C999-5901-weight-eight-six-joins-u52/STATEMENT.md), which excludes deficit 52 in both join patterns in this branch.

Scope: a 5,901-play candidate with a class-disjoint seven-block open path, six long joins of total weight eight, excess 13, a combined ordinary-cycle and repeated-run budget of one, and no exceptional cycles. The start census was generated independently in Python and C++; both enumerations agreed on 5,885 normalized starts per join pattern.

| Long-join pattern | Fully checked, no witness | Open |
| --- | ---: | ---: |
| Four T3, two T4 | 5,884 | 1 |
| Five T3, one T5 | 5,835 | 50 |
| Total | 11,719 | 51 |

[Open starts by census ordinal](weight-eight-six-joins-u53-frontier.tsv) records which starts are still outstanding and identifies their first-block spellings. A start is credited only when its entire traversal finishes, or all its first joins are covered. For a first join split further by the spelling of its next block, the audited intervals must cover the entire bank. A timeout or partial traversal does not count toward the exclusion.

The 18:06 UTC pass checked 333 more disjoint second-word intervals for first bridges 4:12, 4:13, and 4:14 at two-T4 start 5732. First bridge 4:12 narrowed to three 10,000-index gaps; 4:13 and 4:14 each have three million-index intervals unchecked. Across both U53 patterns, 51 normalized starts remain open.

At 18:36 UTC, a replay using the C999 runner with a second-block index filter checked `[17320000,17320100)` for first bridge 4:12 at start 5732. That slice completed with zero second-block visits and zero terminal paths. The 18:46 UTC pass checked `[17320100,17325594)` and `[17325594,17330000)` with 48 and 89 second-block visits, respectively, and no terminal paths. These three adjacent slices fully cover `[17320000,17330000)`. The filter restricts only the second block, in both candidate loops; a nonempty control split reproduced the unsplit visit counts. The 18:56 UTC pass checked those two remaining ranges, `[17910000,17920000)` and `[19130000,19140000)`, with 130 and 8 second-block visits and no terminal paths. An independent full replay of first bridge 4:12 with the unmodified C999 runner and the pinned U53 bank also finished with visits `1, 215314, 8350012, 20107457, 1641370, 1129, 0` and zero survivors. The replay selected only that bridge: `FIRST_TYPE=4 FIRST_LO=12 FIRST_HI=13 ./exact bank13-q1.tsv 53 two-t4-bad 5732 5733`, where `exact` is the compiled C999 `w8d6-budget.cpp`. This closes 4:12, leaving 27 first bridges at start 5732; the 51 open-start count is unchanged.

The 19:06 UTC pass ran a complete replay of first bridge 4:13 at start 5732 with the same unmodified C999 runner and pinned bank. It had visits `1, 215314, 8350012, 20107457, 1641370, 1129, 0` and zero survivors. This is a separate traversal from 4:12, not symmetry credit. It leaves 26 unchecked first bridges at start 5732 and 51 open normalized starts overall.

Bank used for this checkpoint: 20,334,270 eligible words; SHA-256 `136d5e8bf0bb32a91e5dd2fab0470c3d39581bb344120eb0ab4eccb5298d7b16`. Frontier snapshot from the two-T4 audit at 18:07 UTC and the one-T5 audit at 00:07 UTC. No shorter word was found in the completed searches. The unrestricted range remains **5,901–5,905**.
