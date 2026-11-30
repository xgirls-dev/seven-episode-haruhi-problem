# Four odd chains with a split even shortfall

These are exact exclusions within weight 102, ten links, 42 holes, 127 rows, and value 35. Each quota has four odd shortfall-two chains, and the two modes agree on all outputs. No full sequence survives in any listed quota. The other ten-link quotas and the unrestricted 5,901–5,905 range are not changed by this result.

Together with [the single even shortfall-four case](residual17-w102-ten-link-e4.md), this closes every case in which all four odd chains have their minimum shortfall of two. They account for eight of the twelve available shortfall units. The remaining four units have exactly the five displayed even distributions. Seven of the twenty four-odd quotas are now excluded.

Partition by the maximum holes among chains of one designated type and the multiplicity of that maximum. The verifier derives each partition from the two literal catalogues and checks reversal preserves every type and shape. If no chain attaining the maximum lies in the first six positions, reversal brings one there. Every eligible template and position seeds the [central search](residual17-w102-ten-link-o6.md). If an exact shard lacks a required category it is empty before the search. Counts are visits per root, not a count of distinct full layouts.

### e3-e1

Marked category: `e3`. Quota: `e3+e1+o2+o2+o2+o2`.

| Maximum holes / multiplicity | Eligible normalized roots | Visited states per mode |
|:--|--:|--:|
| 0/1 | 6 | 212,862 |
| 2/1 | 36 | 601,350 |
| 4/1 | 66 | 758,101 |
| 6/1 | 84 | 958,717 |
| 8/1 | 84 | 437,594 |
| 10/1 | 84 | 295,178 |
| 12/1 | 60 | 85,601 |
| 14/1 | 48 | 35,033 |
| 16/1 | 18 | 1,675 |

### e2-e2

Marked category: `e2`. Quota: `e2+e2+o2+o2+o2+o2`.

| Maximum holes / multiplicity | Eligible normalized roots | Visited states per mode |
|:--|--:|--:|
| 0/1 | No matching category | 0 |
| 0/2 | 0 | 0 |
| 2/1 | 18 | 14,077 |
| 2/2 | 18 | 49,582 |
| 4/1 | 30 | 122,562 |
| 4/2 | 30 | 118,837 |
| 6/1 | 42 | 181,713 |
| 6/2 | 42 | 80,606 |
| 8/1 | 42 | 342,479 |
| 8/2 | 42 | 156,656 |
| 10/1 | 42 | 102,978 |
| 10/2 | 42 | 18,317 |
| 12/1 | 30 | 33,166 |
| 12/2 | 30 | 5,011 |
| 14/1 | 18 | 7,274 |
| 14/2 | 18 | 1,212 |

### e2-e1-e1

Marked category: `e2`. Quota: `e2+e1+e1+o2+o2+o2+o2`.

| Maximum holes / multiplicity | Eligible normalized roots | Visited states per mode |
|:--|--:|--:|
| 0/1 | 6 | 1,898,438 |
| 2/1 | 18 | 2,603,917 |
| 4/1 | 30 | 1,983,449 |
| 6/1 | 42 | 681,029 |
| 8/1 | 42 | 789,877 |
| 10/1 | 42 | 56,383 |
| 12/1 | 30 | 13,913 |
| 14/1 | 18 | 2,960 |

### e1-quad

Marked category: `e1`. Quota: `e1+e1+e1+e1+o2+o2+o2+o2`.

| Maximum holes / multiplicity | Eligible normalized roots | Visited states per mode |
|:--|--:|--:|
| 0/1 | No matching category | 0 |
| 0/2 | No matching category | 0 |
| 0/3 | No matching category | 0 |
| 0/4 | 0 | 0 |
| 2/1 | 0 | 0 |
| 2/2 | 0 | 0 |
| 2/3 | 0 | 0 |
| 2/4 | 0 | 0 |
| 4/1 | 18 | 1,323 |
| 4/2 | 18 | 11,315 |
| 4/3 | 18 | 46,534 |
| 4/4 | 18 | 43,734 |
| 6/1 | 24 | 45,128 |
| 6/2 | 24 | 100,140 |
| 6/3 | 24 | 133,025 |
| 6/4 | 24 | 79,495 |
| 8/1 | 18 | 174,591 |
| 8/2 | 18 | 283,005 |
| 8/3 | 18 | 261,276 |
| 8/4 | 18 | 58,427 |
| 10/1 | 12 | 12 |
| 10/2 | 12 | 12 |
| 10/3 | 12 | 12 |
| 10/4 | 0 | 0 |

```sh
node research/dot/verify-residual17-w102-ten-link-four-odd.js capD.txt capD_r.txt
```

Optionally append a quota label and then a slash-separated shard label to replay only that part.
