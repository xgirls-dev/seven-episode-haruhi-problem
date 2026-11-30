# Three weight-100 kernel slices ruled out by local row shortfalls

Scope: a standard-configuration sequence with 11 exact weight-four links, 34 holes and 124 rows, hence retained weight 100 and value 35. Cutting the links gives twelve link-free chains. These three slices of that sequence stratum are excluded. The other three slices are excluded in the [continuation](residual17-w100-quota.md), which completes this sequence stratum. The unrestricted 5,902 lower bound remains open.

## Partition the local arithmetic

A chain with `h` holes and `r` rows has shortfall `d = 5 + 2h - r`. The required sequence has total shortfall four. The [near-maximum link cap calculation](residual17-near-max-kernel.md) applied to the weight-100 target gives 38 admissible local shapes. All have nonnegative shortfall, and every odd-hole shape has shortfall two. Since the total holes are even, there are either zero or two odd-hole chains.

The replay treats three slices:

1. **Two odd-hole chains.** These spend both units of shortfall two, so every other chain has shortfall zero.
2. **One shortfall-four chain.** This is necessarily an even-hole chain, with all others at shortfall zero.
3. **Four shortfall-one chains.** These are all even-hole chains, with all others at shortfall zero.

For each slice, enumerate every normalized literal chain in its local shapes. Run both the relative-link/bit-mask replay and the full 24-successor replay with explicit class marks. They check class distinctness globally and enforce exactly 12 chains, 34 holes and 124 rows. The two local catalogues agree, and both complete searches agree on the entire depth count.

| Slice | Normalized chains | Prefixes | Deepest prefix | Prefixes at that depth |
|---|---:|---:|---:|---:|
| Two odd-hole chains | 12 | 118,091 | 9 | 80 |
| One shortfall-four chain | 226 | 217,684 | 10 | 16 |
| Four shortfall-one chains | 18 | 835,610 | 10 | 13,844 |

None reaches twelve chains. The remaining slices all have even hole counts, with positive shortfalls partitioned as `3+1`, `2+2`, or `2+1+1`. They are checked separately in the [continuation](residual17-w100-quota.md).

```sh
node research/dot/verify-residual17-w100-slack.js capD.txt
```

The cap table and digest are the same as in the [weight-98/99 replay](residual17-near-max-kernel.md). Use `odd`, `one`, or `four` as a final command argument to replay just one slice. An interrupted run is not a certificate.
