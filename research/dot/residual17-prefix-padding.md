# Eight shorter strata from arithmetic-only prefix padding

A search for an exact kernel target checks an earlier prefix as long as the prefix can still meet the target **arithmetically**. It does not require any actual continuation to exist before visiting that prefix. Thus the absence of an entire prefix depth is stronger than the absence of full leaves.

For a sequence with `n` link-free chains, `h` holes and value `v`, the row count is `h + 5(n-1) + v`. Suppose a searched target has `N > n` chains, the same holes, and value 35. To see that the sequence would be admitted as an arithmetic prefix, append `N-n` **virtual** zero-hole chains with between one and five rows each. Their total rows must be `5(N-n) - (v-35)`. This is possible for `35 <= v <= 35 + 4(N-n)`; the required zero-hole shapes exist as normalized chains, using prefixes of the five-row shape. No physical seam or class-disjoint placement is asserted for these virtual chains.

The original cap test cannot remove a chain of the proposed prefix: that chain's actual row count plus the actual or virtual row counts of the other chains meets the target arithmetically. The exact suffix arithmetic check likewise allows each step toward the prefix. For the split weight-100 replay, the local shortfalls of the virtual shapes are counted in the relevant published slice. Hence if the searched depth `n` is empty, no such shorter sequence exists.

| Holes | Links | Weight | Values eliminated | Source |
|---:|---:|---:|---|---|
| 30 | 7 | 72 | 35 | Tight cap case |
| 30 | 8 | 78 | 35 | Tight cap case |
| 30 | 9 | 84 | 35 | Tight cap case |
| 30 | 10 | 90 | 35 | Tight cap case |
| 32 | 10 | 92 | 35 to 37 | Empty depth 11 at weight 98 |
| 33 | 9 | 87 | 35 to 36 | Empty depth 10 at weight 99 |
| 33 | 10 | 93 | 35 to 36 | Empty depth 11 at weight 99 |
| 34 | 10 | 94 | 35 to 39 | Empty depth 11 at weight 100 |

For the tight 30-hole cases, using the same padding to reach the [weight-96 tight target](residual17-max-link-kernels.md) shows that all the prefix chains would have to be the three saturated types (holes 0, 2 and 4). The independently checked unrestricted splice histogram of those types has at most 16 holes at every depth through twelve. The [98/99 replay](residual17-near-max-kernel.md) and the [complete weight-100 replay](residual17-w100-quota.md) give the other empty depths. The pinned mixed-link cap table bounds each of the listed shorter strata by the top value in the table above; higher values were already excluded there.

These are new consequences for the specified sequence geometries, not a new unrestricted playlist-length bound.
