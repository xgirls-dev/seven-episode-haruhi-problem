# All W92/W98 value-35 chains have even hole counts

This is a restriction on the fixed, nonborrowed open retained lanes with H=38 and V=35. W92 has nine weight-four links and 118 rows; W98 has ten links and 123 rows. It does not cover other retained totals or a borrowed or closed kernel.

The total shortfall is eight. It is the sum of local shortfalls d=5+2h−r, where a chain has h holes and r rows. A saturated chain has d=0 and even holes; an odd-hole chain spends at least two shortfall. Since H is even, the number of odd-hole chains is 0, 2 or 4. There is exactly one four-odd quota and there are 17 two-odd quotas. All 18 are now excluded in both targets:

| Positive-shortfall chain types | Exact replay report |
| --- | --- |
| `o2+o2+o2+o2` | [o2222](residual17-w98-o2222.md) |
| `o4+o4` | [o44](residual17-w98-o44.md) |
| `o3+o5` | [o35](residual17-w98-o35.md) |
| `o2+o6` | [o26](residual17-w98-o26.md) |
| `e4+o2+o2` | [e4-o22](residual17-w98-e4-o22.md) |
| `e3+o2+o3` | [e3-o23](residual17-w98-e3-o23.md) |
| `e2+o3+o3` | [e2-o33](residual17-w98-e2-o33.md) |
| `e2+o2+o4` | [e2-o24](residual17-w98-e2-o24.md) |
| `e2+e2+o2+o2` | [e22-o22](residual17-w98-e22-o22.md) |
| `e1+o3+o4` | [e1-o34](residual17-w98-e1-o34.md) |
| `e1+o2+o5` | [e1-o25](residual17-w98-e1-o25.md) |
| `e1+e3+o2+o2` | [e1-e3-o22](residual17-w98-e1-e3-o22.md) |
| `e1+e2+o2+o3` | [e1-e2-o23](residual17-w98-e1-e2-o23.md) |
| `e1+e1+o3+o3` | [e11-o33](residual17-w98-e11-o33.md) |
| `e1+e1+o2+o4` | [e11-o24](residual17-w98-e11-o24.md) |
| `e1+e1+e2+o2+o2` | [e11-e2-o22](residual17-w98-e11-e2-o22.md) |
| `e1+e1+e1+o2+o3` | [e111-o23](residual17-w98-e111-o23.md) |
| `e1+e1+e1+e1+o2+o2` | [e1111-o22](residual17-w98-e1111-o22.md) |

In each report, `e` or `o` means hole parity, not shortfall parity. Each quota replay checks both exact occupancy modes. None reaches a complete kernel or the visit cap. The only cases still open in these lanes are the 22 ordinary integer partitions of eight with all-even hole counts. This does not change the unrestricted interval of 5,901 to 5,905.

```sh
node research/dot/verify-residual17-w98-odd-coverage.js
```

The ledger command checks each typed partition and stored exhaustion result. To recompute geometry, run the verifier in the corresponding report with the pinned cap input.
