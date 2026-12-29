# Adaptive second-bank replay

The window patch leaves the per-index checks and DFS unchanged, but skips sorted batches outside the second-index interval. The optional adaptive patch applies a deterministic node cap to each valid second-block child. On a cap, it restores the depth counters, finishes the exact prefix before that index, records the capped singleton as unexcluded, and resumes from the next index without rebuilding the bank. The lookup caches remain unchanged; a terminal path causes the search to stop rather than silently roll back evidence. All scope restrictions of the second-series replay are retained.

Build on the existing `second-u48.cpp`:

```sh
patch -o second-u48-window.cpp second-u48.cpp < d8-u48-second-window.patch
patch -o second-u48-adaptive.cpp second-u48-window.cpp < d8-u48-second-adaptive.patch
g++ -O3 -std=c++20 -I. second-u48-adaptive.cpp -o second-adaptive
```

For a requested sorted half-open interval series, set `SECOND_NODE_CAP`, `SECOND_EXACT_MANIFEST`, `SECOND_SKIPPED_MANIFEST` in addition to the existing fixed first-choice selectors. Audit the combined manifests with `audit-weight-nine-eight-joins-u48-second-adaptive.py requested exact skipped`, then invoke the unchanged exact second-series auditor with the **exact** manifest and both logs. Only completed exact rows are credited; skipped singletons and interrupted/unprocessed ranges remain open. A node cap is a scheduling tool, never an exclusion.

## Control (root 7026, T3/0, node quota 1,000,000)

Requested intervals [1862709,1866556), [1937056,1939840), [2228058,2228068). All four completed exact slices match prior or fresh independent unbounded-window replays at every recorded depth. The capped singletons 2228062 and 2228063 receive no adaptive credit. The first is already covered by a separate prior complete interval. The manifest audit confirmed the union of exact and skipped ranges partitions all three requested intervals. No new coverage is claimed from the control.

```tsv
7026	7595997	3	0	864	1862709	1866556	1	1276	86395	352852	511512	406796	62402	16	0
7026	7595997	3	0	864	1937056	1939840	1	585	36219	154387	284410	297196	36379	8	0
7026	7595997	3	0	864	2228058	2228062	1	0	0	0	0	0	0	0	0
7026	7595997	3	0	864	2228064	2228068	1	1	273	987	1214	358	18	0	0
2228062 2228063
2228063 2228064
```
