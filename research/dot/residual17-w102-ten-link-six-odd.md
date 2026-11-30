# The six-odd branch at weight 102 and ten links

Start the ten-link continuation after [closing the eleven-link branch](residual17-w102-final-quotas.md). Here the target has value 35, 42 holes, 127 rows, and eleven link-free chains. A chain with h holes and r rows has shortfall 5 + 2h − r. The total shortfall is 12.

Shortfalls are nonnegative, and a chain with odd h has shortfall at least two by the pinned zero-link cap table. The total 42 holes is even, so the number of odd chains is 0, 2, 4, or 6. At six, every odd chain must have shortfall two and every even chain shortfall zero.

The literal local catalogues show that the only eligible pairs of holes and rows are (1, 5), (3, 9), (5, 13) for odd chains and (0, 5), (2, 9), (4, 13) for even chains. The verifier derives this support from the tables and literal generator without assuming it.

Both searches exhaust 16,524 prefixes with matching counters and no full sequence. They apply the proven [row caps](defect17-sequence-cap-overlay.md) to intervals, endpoints, and resource suffixes. This rules out six odd-hole chains in this exact target; zero, two, or four remain open. It does not improve the unrestricted bound.

```sh
node research/dot/verify-residual17-w102-ten-link-six-odd.js capD.txt capD_r.txt
```
