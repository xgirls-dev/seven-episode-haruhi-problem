# Deficit 53 search checkpoint: 17 December 2026

This is an **in-progress search record**, not a certificate or a new lower bound. It follows [C999](../certificates/C999-5901-weight-eight-six-joins-u52/STATEMENT.md), which excludes deficit 52 in both join patterns in this branch.

Scope: a 5,901-play candidate with a class-disjoint seven-block open path, six long joins of total weight eight, excess 13, a combined ordinary-cycle and repeated-run budget of one, and no exceptional cycles. The start census was generated independently in Python and C++; both enumerations agreed on 5,885 normalized starts per join pattern.

| Long-join pattern | Fully checked, no witness | Open |
| --- | ---: | ---: |
| Four T3, two T4 | 5,844 | 41 |
| Five T3, one T5 | 5,828 | 57 |
| Total | 11,672 | 98 |

[Open starts by census ordinal](weight-eight-six-joins-u53-frontier.tsv) records which starts are still outstanding and identifies their first-block spellings. A start is credited only when its entire traversal finishes, or all its first joins are covered. For a first join split further by the spelling of its next block, the audited intervals must cover the entire bank. A timeout or partial traversal does not count toward the exclusion.

The latest pass closed one-T5 start 1086 after filling the last two intervals of its final pending first join, covering bank offsets `[17,900,000, 18,000,000)` and `[19,100,000, 19,200,000)`. The next split one-T5 start, 1417, has first-join keys 3:2 and 3:3 outstanding. Two-T4 starts 1824 and 1915 have 13 and 22 outstanding first joins respectively.

Bank used for this checkpoint: 20,334,270 eligible words; SHA-256 `136d5e8bf0bb32a91e5dd2fab0470c3d39581bb344120eb0ab4eccb5298d7b16`. Frontier snapshot from the two-T4 audit at 17:47 UTC and the one-T5 audit at 18:47 UTC. No shorter word was found in the completed searches. The unrestricted range remains **5,901–5,905**.
