# Complete W92/W98 value-35 coverage and a W98 value cap

Open nonborrowed retained sequences at H=38 and V=35 are impossible at W92 (nine links, ten chains) and W98 (ten links, eleven chains). The total shortfall is eight at both targets: sum the local shortfalls `5+2h-r` across chains. An odd-hole chain costs at least two, and H is even, so there are zero, two or four odd-hole chains. The [typed ledger](residual17-w92-w98-coverage.json) reconciles all 22, 17 and 1 corresponding quota files. The geometry is in the linked-by-name quota reports and replays. The coverage checker consumes their stored exhaustion results; it does not rerun the geometry.

## Descent at W98

For an endpoint chain with more than one row, [trim its outermost row](residual17-terminal-row-trim.md). If that row has x holes, the trim keeps all ten links and changes (H,V) to `(38-x,V-1+x)`. At V≥35, an outer row with x=1,2,3,4,5 would leave value at least 35,36,37,38,39 respectively. The corresponding value caps are 34,34,34,34,32, by the [W97 cap](residual17-w91-w97-complete.md), [W96 cap](residual17-w96-value-descent.md), and the pinned cap table and overlay. Therefore each multirow endpoint must have a full outer row.

At V≥36 the total shortfall is `43-V≤7`. A chain with one row uses at least four shortfall, so both endpoints cannot be single-row chains. Delete a full outer row from a multirow endpoint. This leaves H=38 and decreases V by exactly one. Iteration reaches the impossible V=35 case. The W98 ten-link retained value is thus **at most 34** for open nonborrowed sequences.

For W92 only the exact V=35 exclusion is established here. For example, at V=36 a trim by one hole could leave V=36 at H=37; the W91 exact value-35 exclusion does not forbid that. The proof does not address borrowed or closed arrangements and does not change the unrestricted 5,901 to 5,905 interval.

```sh
node research/dot/verify-residual17-w92-w98-coverage.js capD.txt
```
