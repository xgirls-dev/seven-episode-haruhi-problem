# Two local second-bank replay workers

The optional Linux fork patch shares the literal bank and geometry pages after initialization. Each of exactly two distinct T3 first-choice workers has separate DFS caches, counters, log streams and exact/skipped manifests. No worker result is inferred from the other. Existing masks, transitions, resource counters and exact auditors are unchanged. A parent deadline can interrupt either child; only completed exact rows from each independent log are credited.

```sh
patch -o second-u48-parallel.cpp second-u48-adaptive.cpp < d8-u48-second-parallel.patch
g++ -O3 -std=c++20 -I. second-u48-parallel.cpp -o second-parallel
```

In addition to the existing adaptive options, set `SECOND_PARALLEL` to a two-line space-delimited job file. Each line contains the T3 first-choice key, requested interval file, exact manifest path, skipped manifest path, stdout log path, stderr log path. Use distinct output paths. Start with the existing fixed T3 first-choice arguments (the worker selects its own key from the manifest). Run the adaptive manifest auditor and exact second-series auditor on each worker independently, using its own actual key and exact manifest.

## Control

On root 7026, with a 1,000,000-node cap, T3/0 replayed [1862709,1866556) and [2228058,2228068), and T3/2 replayed [889268,898486). All four exact rows match the previous independent serial results at every depth, including the two explicit skipped T3/0 child cases. The two-worker run completed in about 57 seconds including shared initialization. No new proof coverage from the controls.

```
7026	7595997	3	0	864	1862709	1866556	1	1276	86395	352852	511512	406796	62402	16	0
7026	7595997	3	0	864	2228058	2228062	1	0	0	0	0	0	0	0	0
7026	7595997	3	0	864	2228064	2228068	1	1	273	987	1214	358	18	0	0
7026	7595997	3	2	866	889268	898486	1	2220	69911	247915	387291	311355	20902	0	0
skipped
2228062 2228063
2228063 2228064
```
