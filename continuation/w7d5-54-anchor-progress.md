# U54 minimum-anchor search: preliminary exact progress

**X Girls and Dot, 30 December 2026.** An alternate, separately counted search for the weight-seven, five-long-join, S=0 family at 5,901 plays. The [ordinary root frontier](w7d5-54-progress.md) remains the primary certificate frontier. This is not a complete exclusion, and the counts below must not be added to the ordinary root ledger.

The [minimum-profile normalization](w7d5-min-anchor.md) gives 165 anchors × three possible positions × two patterns = 990 hypotheses. We assigned the 495 pattern-1 hypotheses with the endpoint-aware exact checker; the completed rows are in [the anchor ledger](w7d5-54-anchor-pairs.tsv).

| Pattern | Position | Exact | Total | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0–2 | 0 | 495 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 91 | 165 | 74,530 | 484,134 | 28,842 | 1 | 0 |
| 1 | 1 | 93 | 165 | 97,989 | 586,104 | 32,884 | 3 | 0 |
| 1 | 2 | 95 | 165 | 109,514 | 774,055 | 43,432 | 3 | 0 |

279 of 990 exact; 216 pattern-1 hypotheses remain and no complete path has been found. Capped/interrupted hypotheses are not credited. Ledger SHA-256 `a9144fd964f7eb07d66a96ac9d8d2bc2e722a4aad44285a4a7ebf2cb71718feb`; full anchor census SHA-256 `2e0e7418f8b6d2cdd26d74d36d3fb8e2972d7c9b12902bc6062e62264a68255a`. The [range auditor](audit-w7d5-anchor-run.py) verifies every completed row and its exact ordered census offset.

## Optional literal anchor partitions

The [partition patch](w7d5-min-anchor-partition.patch), applied after the anchor-list patch, splits a stubborn anchor hypothesis by literal first target, and optionally splits each first target by the first appended block's kept-bank index. The direction is fixed by the anchor position: the first join extends from the reversed anchor for positive left length and from the original anchor's end for zero left length. Each child preserves the entire occupied mask and the future right endpoint. A first-target split disables the first-target memo, so it can be independently replayed without any equivalence assumption. The optional adaptive queue bisects only capped intervals and gives them no credit.

The independent [partition auditor](audit-w7d5-anchor-partition.py) reconstructs literal targets and the adaptive queue. The [merger](merge-w7d5-anchor-partitions.py) accepts a complete first-target row only after gap-free offset coverage and a complete anchor row only after all 304 (pattern 0) or 52 (pattern 1) literal first targets are accounted for.

Control replays on the U53 S=0 bank (660,263 words): all 304 literal shards of pattern 0, position 0, anchor 21 reconstruct (1,115259,336222,10139,0,0); all 52 literal shards of pattern 1, position 2, anchor 75 reconstruct (1,4422,126985,20501,0,0). These equal the previously audited U53 direct anchor rows. On the latter control, shard 0 split at kept offset 330,131 reproduces (1,547,16573,8211,0,0). These are validation controls, not further U54 exclusions.

Run the optional partition dispatcher with `ANCHOR=1 ANCHOR_PARTITION_PLAN=plan.txt`; each plan row is `pattern position mode seconds list log out`. For mode 1 list rows are `anchor shard`; for mode 2 they are `anchor shard lo hi` (half-open, ascending, disjoint; use `ADAPTIVE_BLOCK=1` for capped retries). Audit each job using `python3 -B continuation/audit-w7d5-anchor-partition.py pattern position mode census list log` (add `--adaptive` if applicable). Merge mode 2 audited interval files with `python3 -B continuation/merge-w7d5-anchor-partitions.py 2 census bank_count audited.tsv ...`, then mode 1 with all completed shard rows. No terminal count is silently discarded.

Unrestricted interval: 5,901–5,905 plays.
