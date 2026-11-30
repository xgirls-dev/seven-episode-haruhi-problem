# The even shortfall 11 + 1 quota is impossible

Scope: weight 102, value 35, ten weight-four joins, 42 holes, and 127 rows. The eleven chains have even holes. One has shortfall 11, one has shortfall 1, and nine have shortfall zero. This is the next exact exclusion after [the single shortfall-12 case](residual17-w102-ten-link-e12.md).

Defer the shortfall-11 chain. The left and right runs together must contain exactly one shortfall-1 chain. The rest of the accounting is the same as for shortfall 12: the chosen runs fix the missing chain's holes and rows, and it must use exactly the circular classes they do not own. The run catalogs now carry cumulative shortfall as well as holes. An interval with k chains, h holes, and total shortfall d has 5k + 2h − d rows. Checking the actual shortfall on each side of the deferred chain is necessary for the interval caps.

Reversal puts the shorter run on the left. With zero chains on the left, the endpoint replay instead puts the deferred chain last. It enumerates 31,592 ten-chain prefixes. Of these, 22,856 contain exactly one shortfall-1 chain and pass the remaining resource and interval caps. The last-chain search visits 3,381,540 states in each ownership mode and finds no completion.

For the interior, generate both run catalogs independently in bit-mask and literal-mark modes. Their serialized output is identical. Normalize the left run's entry and test every relabeling of the independently normalized right run. In each admitted pair, fill the complementary classes with the required chain using the exact two boundary joins. The fill's bit-mask and literal-mark passes have identical counts and neither finds a completion.

| Left chains | Right chains | Resource-compatible normalized pairs | Disjoint relabelings | Fill visits per mode |
|--:|--:|--:|--:|--:|
| 1 | 9 | 127,520 | 4,453,088 | 879,972,792 |
| 2 | 8 | 748,336 | 4,296,952 | 739,935,832 |
| 3 | 7 | 2,386,364 | 4,763,672 | 1,011,920,084 |
| 4 | 6 | 4,890,152 | 7,302,056 | 1,189,201,524 |
| 5 | 5 | 6,127,116 | 6,152,016 | 945,644,820 |

The 32 interior shards test 71,968,619,520 relabelings of 14,279,488 resource-compatible pairs. Of those relabelings, 26,967,784 are disjoint. The fill visits 4,766,675,052 states per mode.

```sh
node research/dot/verify-residual17-w102-ten-link-complement-input.js capD.txt capD_r.txt /tmp/haruhi-e11.bin 11 1 bits
node research/dot/verify-residual17-w102-ten-link-complement-input.js capD.txt capD_r.txt /tmp/haruhi-e11-literal.bin 11 1 literal
cmp /tmp/haruhi-e11.bin /tmp/haruhi-e11-literal.bin
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-complement-fill.cpp -o /tmp/haruhi-complement
node research/dot/verify-residual17-w102-ten-link-e11-replay.js /tmp/haruhi-e11.bin /tmp/haruhi-complement
node research/dot/verify-residual17-w102-ten-link-complement-endpoint.js capD.txt capD_r.txt 11 1
```

The arguments `11 1` select the deferred shortfall and the size of an allowed nonzero shortfall in the remaining runs. Both inputs are about 203 MB. To replay a single interior shard, append its split and starting right-run index, for example `1 0`. This excludes only this quota; the unrestricted 5,901–5,905 range is unchanged.
