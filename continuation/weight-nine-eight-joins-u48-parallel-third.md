# Mixed second-bank and third-key workers

The optional `d8-u48-parallel-third.patch` applies to `second-u48-parallel.cpp`. It keeps the ordinary adaptive second-bank worker, and lets the other worker replay a list of fixed-second third-key partitions using the already initialized literal bank. The third-key restriction is identical to the original third-series verifier: T3 keys 0–7 and T4 keys 8–51.

```sh
patch -o second-u48-parallel-third.cpp second-u48-parallel.cpp < d8-u48-parallel-third.patch
g++ -O3 -std=c++20 -I. second-u48-parallel-third.cpp -o second-parallel-third
```

Use the two ordinary T3 worker jobs as before. Set `THIRD_PARALLEL_KEY=2` and `THIRD_PARALLEL_PLAN` to a file whose lines are: second index, requested third-key file, exact manifest path, skipped manifest path, stdout log and stderr log. The selected worker's normal second job is a dummy and its third tasks use the separate named paths. For bounded work request individual third keys. A capped fixed-second child contributes no exact third row; the worker rolls back its counters, records the skipped third interval, and continues. Any terminal witness stops the run. Audit each task with the adaptive manifest checker (exact + skipped must cover a prefix of its request), then the original third-series auditor against the exact manifest and both logs. Aggregate only a complete gap-free 52-key third ledger, with any independently derived rows separately identified.

## Controls

The mixed worker's T3/0 interval [1862709,1866556) matches the prior serial counts exactly. T3/2 second 437968, complete third range [0,52), aggregates to the independently replayed second singleton:

```
7026 7595997 3 2 866 437968 437969 1 1 7122 52994 139369 164204 16973 0 0
```

For second 577004, the 1,000,000-node quota skipped third keys 1 and 2; the worker continued through key 7, whose exact zero-child row matches the independently derived literal collision row, and through all later requested keys. Both manifest and exact log auditors passed. The two skipped keys remain open. Complete second partitions 829267, 1040069, 1047152 and 1052158 were separately audited and aggregated without skipped-key credit.
