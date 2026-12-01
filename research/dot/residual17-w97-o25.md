# No odd-hole shortfall-two chain at W91 or W97

In the fixed open, nonborrowed retained lanes at 37 holes and value 35, no chain can have odd holes and shortfall two. The last quota to exclude was one such chain plus a single even shortfall-five chain, with every other chain saturated.

The [segment-cap dual verifier](residual17-w97-o241.md) keeps nine and ten links separate. There are 721 raw templates and 612 after excluding deletable five-block rows. Contiguous row deletion removes zero more templates for W91 and 38 for W97. Both exact occupancy modes match all counts: 41,520 joint visits, 22,792 visits flagged for W91, and 41,465 for W97. After both marked chains appear, the greatest depths are seven and eight respectively. Neither target produces a complete candidate or hits a visit cap.

With three odd chains, total shortfall seven allows only [odd 2+2+2 with even 1, or odd 2+2+3](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/494b1a4a6f6cbf40a45ea6c83d16b7d1e06b91f0), already excluded. With only one odd chain of shortfall two, the even-chain shortfalls partition five. All seven partitions are covered:

| Even-chain shortfalls | Replay or exact reduction |
| --- | --- |
| 1+1+1+1+1 | [First quota](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/5813b5aeb711e04fc87fea290307d53ba3e0238a) |
| 2+1+1+1 or 2+2+1 | [Two quotas](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/7b38a0e7c3082a8d731f277df53a9c77844f6396) |
| 3+1+1 | [Earlier dual replay](residual17-w97-o2311.md) |
| 3+2 | [Dual replay](residual17-w97-o232.md) |
| 4+1 | [Segment-cap dual replay](residual17-w97-o241.md) |
| 5 | This replay |

Together with the single odd shortfall-seven exclusion, this accounts for ten of 21 quotas in both fixed lanes. It does not change the unrestricted 5,901 to 5,905 interval.

```sh
node research/dot/verify-residual17-w97-o25.js capD.txt
```
