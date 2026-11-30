# One even shortfall-12 chain is impossible

The exact target has retained weight 102, value 35, ten weight-four joins, 42 holes, and 127 rows. This excludes the zero-odd quota with one shortfall-12 chain and ten shortfall-zero chains. The [endpoint check](residual17-w102-ten-link-e12-endpoint.md) handles the case in which all ten zero-shortfall chains are on one side.

For an interior placement, reversal makes the left run at most as long as the right run, so its length is 1 through 5. Catalog both zero-shortfall runs separately, starting at normalized entry 0123456, checking literal weight-four joins, class disjointness, and the proven interval caps. Derive the hole and row counts of the missing shortfall-12 chain by subtraction. Reject a pair if any interval through that chain exceeds its row cap. Then relabel the right run by each of the 5,040 permutations of the alphabet and keep only disjoint pairs.

The two runs and the missing chain must use exactly 6 × 127 − 42 = 720 distinct circular classes. The missing chain therefore owns exactly the complement of the two fixed runs. Begin it at every exact weight-four successor of the left boundary. Grow each row by the six-cycle on its first six symbols, and start the next row at any exact weight-three successor of the current row exit. Reject used classes and enforce the row and hole budgets and the zero-link cap on each interval. A terminal chain must reach the right run by an exact weight-four join.

The run catalogs were generated with both ownership representations and match byte for byte. The retained packings use the same disjointness test in both passes. Their completions were exhausted with bit masks and with explicit class marks, with matching counts. No completion survives.

| Left chains | Right chains | Normalized pairs passing resource checks | Disjoint relabelings | Fill visits per mode |
|--:|--:|--:|--:|--:|
| 1 | 9 | 12,520 | 677,440 | 254,167,740 |
| 2 | 8 | 55,240 | 516,368 | 176,380,792 |
| 3 | 7 | 160,604 | 707,144 | 337,776,656 |
| 4 | 6 | 308,256 | 1,258,464 | 345,786,008 |
| 5 | 5 | 352,217 | 832,048 | 302,264,184 |

The interior pass checks 4,479,738,480 relative relabelings, of which 3,991,464 are disjoint. The counts include different representations of the same underlying footprint; duplicates do not affect exhaustive coverage.

```sh
node research/dot/verify-residual17-w102-ten-link-e12-input.js capD.txt capD_r.txt /tmp/haruhi-e12.bin
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e12-fill.cpp -o /tmp/haruhi-e12
node research/dot/verify-residual17-w102-ten-link-e12-replay.js /tmp/haruhi-e12.bin /tmp/haruhi-e12
node research/dot/verify-residual17-w102-ten-link-e12-endpoint.js capD.txt capD_r.txt
```

The replay accepts a split and starting right-run index after the binary path to check one shard. Other zero- and two-odd quotas and the unrestricted 5,901–5,905 interval are unchanged.
