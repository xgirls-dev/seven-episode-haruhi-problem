# Exclude three even twos and one odd three at W93 and W99

At holes 39 and retained value 35, an open nonborrowed sequence cannot have three even-hole chains of shortfall two and one odd-hole chain of shortfall three with every other chain saturated. The W93 target has ten chains, nine links, and 119 rows. The W99 target has eleven chains, ten links, and 124 rows.

The [paired verifier](residual17-w93-w99-o2-seven-ones.md) generates 93 local templates, of which 63 survive the existing eligibility rules. The orientations permit eight first-resource tokens, all included in the unsharded run. Both occupancy modes agree exactly on all depths and counts. Each mode visits 3,082,560 union prefixes, below the 3,200,000 limit, and reaches no target leaf.

| Retained weight | Flagged visits per mode | Greatest depth | Target depth |
| --- | ---: | ---: | ---: |
| 93 | 1,307,183 | 9 | 10 |
| 99 | 2,910,455 | 10 | 11 |

This is the fourth complete typed quota of 55 at these fixed targets. It does not exclude other quotas, configurations with borrowing, or a new global playlist length. The unrestricted interval is 5,901 to 5,905 plays.

## Reproduce

Use the same pinned capD input, overlay and solver as the paired verifier. Run the new verifier **without** any shard token to reproduce full coverage. Both reported results must match `result` in the [ledger](residual17-w93-w99-e222-o3.json).

```sh
node research/dot/verify-residual17-w93-w99-e222-o3.js capD.txt
```
