# Two odd chains of shortfalls 3 and 4, with even shortfall 5, are excluded

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes, and 127 rows. The two odd-hole chains are exactly the chains of shortfalls 3 and 4. The unique chain of shortfall 5, deferred here, has even holes. The other eight chains have even holes and shortfall zero. This excludes one maximum-five profile with exactly two odd-hole chains. It does not exclude an all-even profile or change a global playlist-length bound.

The input enumerator generates the normalized chain catalogue with the established row caps. Its two construction modes agree on every entry and exit and occupied set, including all 709 even-hole shortfall-five templates. Each of the 24 possible embeddings at the ending triple is tested, for 17,016 template/embedding combinations before pruning. All five interior splits and the endpoint represent every position of the deferred chain up to reversal.

An outer run can contain at most one odd-hole shortfall-three chain and at most one odd-hole shortfall-four chain. Its recorded ordered cumulative hole and shortfall histories distinguish the two marked types and their positions. The [necessary arithmetic test](residual17-w102-ten-link-profile-arithmetic-pruning.md) keeps a run only when the complement of its used hole count could be the sum of the still-needed ordinary hole counts and the deferred hole count. This test ignores geometry and uses a superset for the deferred holes, so it excludes no valid completion. Within each remaining split, the ordinary and literal occupied-set enumerations produce identical coarse bytes. The boundary reduction and [exact deferred-catalogue join](residual17-w102-ten-link-catalogue-method.md) then apply without any assumption of even holes on the outer runs: normalization and relabeling preserve both ordered histories and all hole parities.

| Chains left | Left roles | Right roles | Embedded mask checks | Disjoint left/deferred | Right signature hits |
|---:|---:|---:|---:|---:|---:|
| 1 | 268 | 30,730 | 1,973,400 | 12,543 | 0 |
| 2 | 19,051 | 218,812 | 88,573,800 | 102,536 | 0 |
| 3 | 92,320 | 518,484 | 433,237,176 | 196,052 | 0 |
| 4 | 237,485 | 559,623 | 1,121,272,848 | 164,480 | 0 |
| 5 | 423,587 | 423,587 | 2,053,642,584 | 115,436 | 0 |

Both original occupancy versions of the endpoint DFS and both exact catalogue lookup versions reject all 492 endpoint roles, reduced from 13,152 runs. There is no completion in any split. The full census and pinned digests are in the [certificate](two-odd-34-even5-catalogue-certificate.json).

## Replay

From the repository root, with Node.js and a C++20 compiler:

```sh
set -eu
p=research/dot
w=$(mktemp -d)
node "$p/verify-residual17-w102-ten-link-two-odd-five-input.js" capD.txt capD_r.txt "$w/chains.txt"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-profile-role-build-multiplex.cpp" -o "$w/build"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-five-role-reduce.cpp" -o "$w/reduce"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-five-join.cpp" -o "$w/join"
sh "$p/rebuild-residual17-profile-multiplex.sh" "$w/chains.txt" "$w/build" "$w/reduce" "$w/roles" 5 -35
node "$p/verify-residual17-w102-ten-link-catalogue-replay.js" "$p/two-odd-34-even5-catalogue-certificate.json" "$w/roles" "$w/chains.txt" "$w/join"
```

The full replay validates all role hashes, runs the five interior joins, exhausts the endpoint in both occupancy modes, and checks 20 positive and 20 negative catalogue fixtures in each mode. The argument `coverage-only` checks the input digests and certificate cover without running geometry.
