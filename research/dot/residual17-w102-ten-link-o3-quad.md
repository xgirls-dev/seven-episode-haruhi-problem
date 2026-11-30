# Four shortfall-three odd chains in the ten-link target

The quota `o3+o3+o3+o3` at weight 102, ten links, 42 holes, 127 rows, and value 35 is excluded. The other seven chains have zero shortfall and even holes. This is the second four-odd quota excluded, after [o6+o2+o2+o2](residual17-w102-ten-link-o6.md). The whole four-odd branch remains open.

Partition by the maximum H among the four odd chains' hole counts and by its multiplicity m. The verifier derives the supported H values from the literal catalogue. If a completion exists, at least one chain attaining H can be put in the first six positions by reversal, so the [central replay](residual17-w102-ten-link-o6.md) anchors there. The checker verifies the normalized reversal map preserves the holes and rows of each template. It visits every eligible normalized anchor, allowing duplicates when more than one has the maximum.

The seven even chains can contribute at most 28 holes. Thus H below five is impossible. Four odd chains at H=11 would exceed 42 holes alone. For the other 15 shards, the central bit-mask and explicit-mark modes agree on all visitation counts and find no full sequence.

| Maximum odd hole count H | m=1 | m=2 | m=3 | m=4 |
|--:|--:|--:|--:|--:|
| 1 | Arithmetic | Arithmetic | Arithmetic | Arithmetic |
| 3 | Arithmetic | Arithmetic | Arithmetic | Arithmetic |
| 5 | 11,098 | 139,851 | 380,095 | 214,423 |
| 7 | 453,293 | 953,704 | 446,025 | 46,143 |
| 9 | 1,026,536 | 1,210,322 | 415,072 | 36,973 |
| 11 | 150,656 | 120,539 | 24,220 | Arithmetic |

The table counts 5,628,950 visits per mode across the nonarithmetic shards. The H=9, m=2 shard was independently replayed in its six anchor-position windows and combined here. No unrestricted lower bound changes.

```sh
node research/dot/verify-residual17-w102-ten-link-o3-quad.js capD.txt capD_r.txt
```

Optionally append a case label such as `9/2` for a single shard.
