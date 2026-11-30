# Both 10 + 2 shortfall quotas are impossible

Scope: retained weight 102, value 35, ten weight-four joins, 42 holes and 127 rows. Exactly two chains have positive shortfall, one 10 and one 2. The other nine have shortfall zero and even holes. Since the total hole count is even, the two marked chains are either both even or both odd. These are two separate quotas; both are excluded here.

Apply the [exact complement method](residual17-w102-ten-link-e11-e1.md), now deferring the shortfall-10 chain. Of the other ten chains, precisely one has shortfall two. Generate the left and right runs with its specified hole parity and track their cumulative holes and shortfall. In the odd case, the 42-hole budget forces the deferred chain to have odd holes as well. The remaining number of rows follows from the shortfall formula. The two runs and the deferred chain together must own all 720 circular classes without overlap.

Reversal puts the shorter run at the left for interior placements and the deferred chain last for endpoint placements. The interior replay visits all resource-compatible normalized pairs, exhausts all relative relabelings of the right run, and fills the complementary classes using the required exact joins at both boundaries. Bit-mask and explicit-mark fills agree on each shard. The two versions of each input catalogue also agree byte for byte.

| Hole parity of the two marked chains | Endpoint candidates | Endpoint visits | Interior shards | Interior disjoint relabelings | Interior fill visits |
|:--|--:|--:|--:|--:|--:|
| Both even | 53,944 | 4,315,848 | 33 | 45,931,672 | 3,596,401,768 |
| Both odd | 18,448 | 2,116,216 | 32 | 17,521,584 | 2,284,062,912 |

The even interior has 33,574,349 resource-compatible normalized pairs and 169,214,718,960 relative relabelings; the odd interior has 14,898,260 pairs and 75,087,230,400 relabelings. Neither parity has any completion.

```sh
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-complement-fill.cpp -o /tmp/haruhi-complement
node research/dot/verify-residual17-w102-ten-link-complement-input.js capD.txt capD_r.txt /tmp/haruhi-e10.bin 10 2 bits
node research/dot/verify-residual17-w102-ten-link-complement-input.js capD.txt capD_r.txt /tmp/haruhi-o10.bin 10 2 bits odd
node research/dot/verify-residual17-w102-ten-link-10-2-replay.js e10-e2 /tmp/haruhi-e10.bin /tmp/haruhi-complement
node research/dot/verify-residual17-w102-ten-link-10-2-replay.js o10-o2 /tmp/haruhi-o10.bin /tmp/haruhi-complement
node research/dot/verify-residual17-w102-ten-link-complement-endpoint.js capD.txt capD_r.txt 10 2
node research/dot/verify-residual17-w102-ten-link-complement-endpoint.js capD.txt capD_r.txt 10 2 odd
```

Use `literal` instead of `bits` in the input commands to build the same catalogues with explicit marks. The two inputs are about 506 MB and 258 MB. To replay one shard, append its split and starting right-run index to the relevant interior command. This does not close the other shortfall quotas or change the unrestricted 5,901–5,905 range.
