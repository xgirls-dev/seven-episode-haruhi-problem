# Three weight-102, eleven-link shortfall quotas

Scope: one sequence with eleven weight-four links, 36 holes and 126 rows. The resulting weight is 102 and value is 35. The distinct twelve-link weight-102 sequence is already [excluded](residual17-max-link-kernels.md). Neither the full eleven-link case nor the unrestricted playlist-bound problem is settled here.

Cut into twelve link-free chains. Local shortfall is `5 + 2h - rows` and the total is six. The cap calculation gives 73 local shapes, all with nonnegative shortfall and all odd-hole shapes spending at least two. The even total hole count forces either zero or two odd-hole chains. Even-only shortfalls have eleven partitions of six. The two odd shortfalls may be 2+2, 2+3, 2+4, or 3+3; dividing the remaining even shortfall gives five more quotas.

Use `o<d>` for odd holes and `e<d>` for even holes at shortfall `d`. Unlisted chains have even holes and zero shortfall. Three of the sixteen quotas are excluded here:

| Quota | Normalized chains | Prefixes per replay | Prefixes of length eleven |
|---|---:|---:|---:|
| o3 + o3 | 55 | 1,092,245 | 0 |
| e3 + e3 | 84 | 1,523,805 | 128 |
| o2 + o4 | 243 | 1,667,219 | 0 |

The relative bit-mask and explicit-class procedures independently check all literal seam possibilities and agree on the full depth vectors. In the even 3+3 quota, the 128 depth-eleven states all need a final 16-hole, 34-row chain of shortfall three. No such last chain fits any of them. No quota in this table reaches twelve. Unlike quotas with empty depth eleven, the even 3+3 result cannot be used as a blanket claim that its depth-eleven prefixes are empty.

```sh
node research/dot/verify-residual17-w102-slack.js capD.txt
```

Use the same pinned zero-link cap table as the [98/99 replay](residual17-near-max-kernel.md). The optional final argument names a verified quota, for example `e3+e3`. Two more quotas are excluded in the [cap-based continuation](residual17-w102-cap-splice.md).
