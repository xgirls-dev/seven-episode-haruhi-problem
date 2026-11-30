# Five two-odd ten-link quotas with shortfalls at most two

Scope: retained weight 102, value 35, ten weight-four joins, 42 holes, and 127 rows. Exactly two chains have odd holes. Every shortfall is 0, 1, or 2, so both odd chains have shortfall two and spend four units of the total shortfall twelve. If x of the other nine chains have shortfall two, then 8 − 2x have shortfall one and 1 + x have shortfall zero. The five possible quotas have x = 0 through 4.

The traversal is the parity-constrained version of the [joint even-only search](residual17-w102-ten-link-even-small.md). Generate all 65 normalized templates for the permitted shapes independently with and without the internal cap pruning and compare their full geometry. Walk the 11-chain sequence using exact weight-four joins. At every placement, test circular-class disjointness against the full prefix and check all row caps for intervals ending at the new chain. The unresolved suffix must have the remaining holes, shortfall, and number of odd chains. Reversal also permits requiring its last shape to be no smaller than the initial shape, ordered by (holes, shortfall).

The bit-mask and literal-mark traversals agree at every depth for all 65 normalized first templates. They each visit 160,212,191 states and find no complete sequence. This excludes all five quotas at once.

```sh
node research/dot/verify-residual17-w102-ten-link-two-odd-small-input.js capD.txt capD_r.txt /tmp/haruhi-two-odd-small.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-two-odd-small.cpp -o /tmp/haruhi-two-odd-small
node research/dot/verify-residual17-w102-ten-link-two-odd-small-replay.js /tmp/haruhi-two-odd-small.txt /tmp/haruhi-two-odd-small
```

Append a normalized root index from 0 to 64 to replay one part. This is a scoped exclusion, not a change to the 5,901–5,905 range.
