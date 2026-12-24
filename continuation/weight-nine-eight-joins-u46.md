# Weight nine, eight long joins, U=46 (5,901 plays)

New branch following [C990](../certificates/C990-5901-weight-nine-eight-joins-u45/STATEMENT.md), which excludes U≤45 in this family. Capacity is C+q+7S=48−U=2, so S=0. The nine class-disjoint blocks have exact deficit 46, excess 11 and at most two q seams. Join multiset is seven T3, one T4. This tests necessary open-path conditions before any exterior-ring matching. No unrestricted bound change.

## Inputs and independent census

Regenerated complete cap-eleven bank with `research/dot/corridor-blocks.cpp` (3,641,065 rows; SHA-256 c88a348f6196db59ee696513c035b4a45e4305c3ebe6f03e48287843012235a1). From the 3,389,801 filtered rows, C990's unchanged `d8-hybrid.cpp` and C987's independent `audit-roots.py` agree on all 4,673 normalized starts, exactly and in order, from 1,596,516 admissible before reversal. Ordered census SHA-256 67cf0b37edc48a30e99014f611126473be51818e0bd947e51c3a9015deabe08c. The C985 literal control on cap-four bank matched the C990 expected nine-resource counter string (8 block depths in the control).

```sh
g++ -O3 -std=c++20 -Iresearch/dot research/dot/corridor-blocks.cpp -o banks
g++ -O3 -std=c++20 -Iresearch/dot certificates/C990-5901-weight-nine-eight-joins-u45/d8-hybrid.cpp -o exact
./banks 11 bank11.tsv
D8=1 ./exact bank11.tsv 46 census-bad > census.txt
python3 certificates/C987-5901-weight-nine-eight-joins/audit-roots.py 46 bank11.tsv > independent.txt
# For a half-open range (example):
D8=1 ./exact bank11.tsv 46 one-t4-bad 0 271 > shard.out 2> shard.err
python3 continuation/audit-weight-nine-eight-joins-u46-shard.py 0 271 census.txt shard.out shard.err
```

## Exact-only progress

02:12 UTC, Dec. 24: first attempt [0,4673) was capped at 235 s. Pinned log auditor credited the completed prefix [0,271), each with zero terminal paths. Root 271 was interrupted and receives no credit. See [exact replay ledger](weight-nine-eight-joins-u46-replayed-roots.tsv). **271/4,673** completed; next root 271. Remaining U46/U47/U48 unresolved.

02:22 UTC, Dec. 24: fresh bank and census rebuilt and both SHA-256 pins checked. Exact [271,332) completed (61 additional roots); 332/4,673 now excluded. Root 332 interrupted, no credit. Next ordinal 332. Overall range unchanged.

02:33 UTC, Dec. 24: root 332 hit the 235 s cap without a completed exclusion. Added [per-root budget patch](d8-u46-root-budget.patch) to the unchanged C990 runner and [skip-aware auditor](audit-weight-nine-eight-joins-u46-budget.py). The budget resets accumulated traversal counters and trace on a timeout; capped roots receive no credit. Two budgeted roots [0,2) matched the prior exact ledger; a one-second budget deferred 332 and finished 333–334, with both exact vectors matching a separate uncapped replay. Ledger now covers [0,332) and [333,335), 334/4,673. Next sweep begins 335, with 332 deferred for splitting. No global bound change.
