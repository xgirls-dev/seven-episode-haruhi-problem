# Two more weight-102 eleven-link quotas, using the tighter caps

Scope: a sequence with eleven weight-four links, 36 holes and 126 rows, giving weight 102 and value 35. The [first three quotas](residual17-w102-slack.md) are already excluded. This checks two additional quotas of the sixteen: one even-hole chain of shortfall six, and an even-hole shortfall-four chain plus an even-hole shortfall-two chain. Eleven quotas and the unrestricted lower-bound target remain open.

## Use the caps before literal joins

At every extension, every already-built consecutive interval of chains is itself a sequence of the inherited kind. A span of `q` chains has `q-1` weight-four links. Its holes and rows are the sums for those chains. Compare its row count to the [verified cap overlay](defect17-sequence-cap-overlay.md) at that link/hole count before trying the literal relabellings for the next chain. It suffices to check intervals ending at the new chain, since earlier ones were checked before.

For the even 4+2 quota, check two further necessary conditions **for a complete target**. A first or last shape may occur there only if removing it leaves an eleven-chain sequence within the resulting cap. Also, the as-yet unbuilt suffix itself must fit its cap at its exact remaining holes, links and rows. These tests are valid for the full sequence; unlike the already-built interval check, they cannot be used to assert unfiltered prefix emptiness. The even 6 quota uses just the actual-interval test.

| Quota | Local normalized chains | Prefix checks per replay | Depth-eleven prefixes | Remaining chain at depth eleven |
|---|---:|---:|---:|---|
| e6 | 2,651 | 1,421,661 | 32 | 22 holes, 43 rows, shortfall 6 |
| e4 + e2 | 264 | 502,492 | 64 | 14 holes, 31 rows, shortfall 2 |

Both the relative bit-mask and separate explicit-class stencils agree on the full depth vectors and the cap rejection counts. No prefix accepts the required twelfth chain. The even 4+2 slice previously hit a search cap without the whole-target checks; that earlier partial run is not used here.

```sh
node research/dot/verify-residual17-w102-cap-splice.js capD.txt capD_r.txt
```

The replay rebuilds the combined cap overlay from the pinned D and RX tables, then checks both literal catalogues and both splices. An optional last argument selects `e6` or `e4+e2`.
