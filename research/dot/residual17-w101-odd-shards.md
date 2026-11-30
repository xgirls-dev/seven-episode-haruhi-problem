# Finish the weight-101 kernel with exact odd-hole shards

The weight-101, value-35 sequence stratum with 11 weight-four links, 35 holes and 125 rows is now excluded. The [first five quotas](residual17-w101-slack.md) and the two quotas below exhaust it. This does not prove a new unrestricted lower bound for playlist length.

The last two quotas use the same unique odd-hole chain as before. Its exact hole count gives a disjoint subdivision of full candidate sequences. For odd shortfall two, the complete local shape list allows only 1, 3 or 5 holes. For odd shortfall three, it allows only 1, 3, 5, 7, 9 or 11. The verifier regenerates these lists and checks literal catalogue equality before the geometric searches.

| Remaining quota | Odd-hole counts covered | Prefix checks in each replay |
|---|---|---:|
| o2 + e2 + e1 | 1, 3, 5 | 4,600,121 |
| o3 + e1 + e1 | 1, 3, 5, 7, 9, 11 | 3,805,251 |

For a pair of successive normalized chains, both versions test all 24 exact weight-four literal successor choices. One tabulates local compatibility with class bit masks and uses those masks on the full prefix. The other builds a separate table using explicit local class sets, then checks every previous class with direct occupancy marks. Their full depth vectors agree in all nine shards. No shard reaches depth eleven or twelve. The sum counts checks in separately constrained searches, not unique full playlists.

## Weight 95: the ten-link cap drops below value 35

Take any real eleven-chain sequence with 35 holes and value between 35 and 38; the pinned ten-link cap already rules out greater values at that hole count. [Pad it arithmetically](residual17-prefix-padding.md) by one zero-hole chain with respectively five, four, three or two rows. The padded target is weight 101, value 35. Its arithmetic passes the corresponding exact quota, including the odd-hole shard when applicable. Because all of the weight-101 replays are empty at depth eleven, such an eleven-chain sequence does not exist. The cap at weight 95 and ten links is therefore **value at most 34**. The virtual padding need not join physically; this deduction uses only the resource check made before visiting the real prefix.

```sh
node research/dot/verify-residual17-w101-slack.js capD.txt
node research/dot/verify-residual17-w101-odd-shards.js capD.txt
```

Use the same pinned cap table as the [98/99 replay](residual17-near-max-kernel.md). The second command accepts an optional quota and odd-hole count, for example `o2+e2+e1 5`. Incomplete runs are not certificates.
