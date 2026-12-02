# Odd shortfalls (2, 5), even shortfalls (2, 1, 1, 1) at W102

This profile is excluded in the fixed open, nonborrowed retained sequence with weight 102, value 35, ten weight-four links, eleven chains, 42 holes, and 127 rows. It has two odd-hole chains of shortfalls 2 and 5, four even-hole chains of shortfalls 2, 1, 1, and 1, and five saturated chains. This does not address borrowed or multi-piece configurations.

Use the [maximum-five table](residual17-w102-ten-link-two-odd-max5-index.md), profile -111, and defer the odd shortfall-five chain. Reversal leaves five interior splits and the endpoint. Bitset and literal outer-role generation matched byte for byte at all six splits. The exact joins use 946 normalized deferred chains and 22,704 embeddings.

| Chains left | Left roles | Right roles | Embedded mask tests | Disjoint partials | Signature hits |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 64 | 691,362 | 810,168 | 9,196 | 0 |
| 2 | 2,385 | 2,572,170 | 31,681,008 | 145,427 | 0 |
| 3 | 39,837 | 3,550,157 | 435,293,544 | 660,819 | 0 |
| 4 | 301,966 | 2,557,403 | 2,843,735,856 | 1,250,386 | 0 |
| 5 | 1,169,056 | 1,169,056 | 8,067,559,728 | 1,101,877 | 0 |

At the endpoint, 30,556 outer runs reduced to 2,664 roles. Both occupancy representations gave the same negative result for all 2,526 eligible roles, whether checked by exhaustive deferred-chain DFS or by the exact catalogue. The catalogue agreed with DFS on 20 positive and 20 negative controls in each occupancy mode. The [certificate](two-odd-25-even2111-catalogue-certificate.json) records the five verified joins and the endpoint results. These checks ran separately by split; the combined replay below is the reproducible alternative.

This brings the ten-link W102 ledger to 210 of 211 exact profiles excluded. The sole remaining profile has odd shortfalls (2, 5) and even shortfalls (1, 1, 1, 1, 1). The unrestricted range remains 5,901 to 5,905 plays.

## Reproduce

Use the same pinned Halfar inputs and commands as in the [profile -110 replay](residual17-w102-ten-link-two-odd-25-even221.md). Replace the build parameter `-110` with `-111` and provide `two-odd-25-even2111-catalogue-certificate.json` to the replay script. The combined build requires several gigabytes of scratch space.
