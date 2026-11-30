# All four-odd ten-link quotas are excluded at weight 102

Scope: retained weight 102, value 35, ten weight-four links, 42 holes, 127 rows. A chain with h holes and r rows has shortfall 5 + 2h − r. There are eleven chains and twelve units of shortfall. Four odd-hole chains have shortfall at least two each; the other seven chains have even holes and nonnegative shortfall.

The proof checks every sorted multiset of four odd-chain shortfalls and positive even-chain shortfalls with this sum. Unlisted even chains have shortfall zero. There are twenty quotas. The [coverage checker](verify-residual17-w102-ten-link-four-odd-coverage.js) regenerates the arithmetic partition and matches it against the exact replays. One line is split between at most seven and at least nine holes in its unique odd shortfall-four chain. The chain has odd holes, so those two parts exhaust it.

The [shared checker](verify-residual17-w102-ten-link-four-odd.js) covers all but three quotas, which have dedicated replays: [6+2+2+2 on the odd chains](residual17-w102-ten-link-o6.md), [four odd shortfall-three chains](residual17-w102-ten-link-o3-quad.md), and [one even shortfall-four chain](residual17-w102-ten-link-e4.md). The final two quotas are [4+4+2+2](residual17-w102-ten-link-o4-pair.md) and [4+3+3+2](residual17-w102-ten-link-o4-o3-pair.md).

```sh
node research/dot/verify-residual17-w102-ten-link-four-odd-coverage.js
node research/dot/verify-residual17-w102-ten-link-four-odd-coverage.js --replay capD.txt capD_r.txt
```

The first command audits quota coverage; the second also replays all exact searches. The [six-odd branch](residual17-w102-ten-link-six-odd.md) was already excluded. Zero and two odd chains remain open for this target. This does not rule out a playlist length or change the unrestricted 5,901–5,905 interval.
