# One even shortfall-four chain in the four-odd ten-link target

The quota `e4+o2+o2+o2+o2` is excluded at weight 102, ten links, 42 holes, 127 rows, and value 35. The six other chains are even and have zero shortfall. This is the third closed four-odd quota, after [o6+o2+o2+o2](residual17-w102-ten-link-o6.md) and [four o3 chains](residual17-w102-ten-link-o3-quad.md).

The unique even shortfall-four chain anchors the same central replay. Split at its hole count, use the sum of the two side caps as a necessary bound, and verify the explicit normalized template catalogue and reversal map. Every complete layout has an orientation with the distinguished chain in the first six positions. The two exact ownership modes agree in every shard and find no full layout.

| Holes in the even shortfall-four chain | Eligible normalized roots | Visited states per mode |
|--:|--:|--:|
| 0 | 6 | 5,961 |
| 2 | 48 | 75,919 |
| 4 | 126 | 159,794 |
| 6 | 246 | 310,016 |
| 8 | 276 | 289,393 |
| 10 | 264 | 230,943 |
| 12 | 168 | 92,533 |
| 14 | 126 | 24,416 |
| 16 | 78 | 24,913 |

```sh
node research/dot/verify-residual17-w102-ten-link-e4.js capD.txt capD_r.txt
```

Append an even hole count from zero through sixteen to run a single shard. Other quotas are not excluded by this replay.
