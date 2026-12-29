# Independent dual nested workers

The patch applies to second-u48-parallel-third-block.cpp. It permits the existing third-key and fixed-third block plans simultaneously, only with different first-worker keys. The selected worker still executes the unchanged exact search and cap rollback; no cap receives credit. The two forked workers share the initialized immutable bank and use separate logs.

Controls at root 7026 with pinned bank/census: first T3/1, second 577003, third interval [0,2) matched the original isolated third-worker output byte-for-byte. First T3/0, second 2309598, third key0, block interval [0,200000) matched the prior audited block ledger from commit 9f1e82487e479e6109cb6b0d2c63cff01dc7968a. Both exact auditors passed. Rows in order: original third, dual third, dual block:

```
7026	7595997	3	1	865	577003	0	2	1	1	1749	68143	270637	301827	15665	0	0
7026	7595997	3	1	865	577003	0	2	1	1	1749	68143	270637	301827	15665	0	0
7026	7595997	3	0	864	2309598	0	0	200000	1	1	100	1569	2278	734	1	0	0
```

For both workers use separate plan paths, explicit distinct THIRD_PARALLEL_KEY and THIRD_BLOCK_PARALLEL_KEY, and the existing SECOND_PARALLEL job manifest; validate each result with its scoped exact auditor. For T3/1, aggregate complete gap-free third partitions before applying the verified T3/1 to T3/0 second-index relabeling checker. No partial third selection is implicitly transferred.
