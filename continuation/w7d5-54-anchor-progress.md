# U54 minimum-anchor search: preliminary exact progress

**X Girls and Dot, 30 December 2026.** An alternate, separately counted search for the weight-seven, five-long-join, S=0 family at 5,901 plays. The [ordinary root frontier](w7d5-54-progress.md) remains the primary certificate frontier. This is not a complete exclusion, and the counts below must not be added to the ordinary root ledger.

The [minimum-profile normalization](w7d5-min-anchor.md) gives 165 anchors × three possible positions × two patterns = 990 hypotheses. We assigned the 495 pattern-1 hypotheses with the endpoint-aware exact checker; the completed rows are in [the anchor ledger](w7d5-54-anchor-pairs.tsv).

| Pattern | Position | Exact | Total | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0–2 | 0 | 495 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 105 | 165 | 576,373 | 8,244,831 | 2,023,538 | 733 | 0 |
| 1 | 1 | 107 | 165 | 721,749 | 6,817,449 | 1,500,948 | 429 | 0 |
| 1 | 2 | 104 | 165 | 551,978 | 8,138,563 | 1,087,140 | 337 | 0 |

316 of 990 exact; 179 pattern-1 hypotheses remain and no complete path has been found. Capped/interrupted hypotheses are not credited. Ledger SHA-256 `c12831977da04baef0eeff5cf47315fc6bee7b26805478aec0dd91a04bcba485`; full anchor census SHA-256 `2e0e7418f8b6d2cdd26d74d36d3fb8e2972d7c9b12902bc6062e62264a68255a`. The [range auditor](audit-w7d5-anchor-run.py) verifies every completed row and its exact ordered census offset.

## Optional literal anchor partitions

The [partition patch](w7d5-min-anchor-partition.patch), applied after the anchor-list patch, splits a stubborn anchor hypothesis by literal first target, and optionally splits each first target by the first appended block's kept-bank index. The direction is fixed by the anchor position: the first join extends from the reversed anchor for positive left length and from the original anchor's end for zero left length. Each child preserves the entire occupied mask and the future right endpoint. A first-target split disables the first-target memo, so it can be independently replayed without any equivalence assumption. The optional adaptive queue bisects only capped intervals and gives them no credit.

The independent [partition auditor](audit-w7d5-anchor-partition.py) reconstructs literal targets and the adaptive queue. The [merger](merge-w7d5-anchor-partitions.py) accepts a complete first-target row only after gap-free offset coverage and a complete anchor row only after all 304 (pattern 0) or 52 (pattern 1) literal first targets are accounted for.

Control replays on the U53 S=0 bank (660,263 words): all 304 literal shards of pattern 0, position 0, anchor 21 reconstruct (1,115259,336222,10139,0,0); all 52 literal shards of pattern 1, position 2, anchor 75 reconstruct (1,4422,126985,20501,0,0). These equal the previously audited U53 direct anchor rows. On the latter control, shard 0 split at kept offset 330,131 reproduces (1,547,16573,8211,0,0). These are validation controls, not further U54 exclusions.

Run the optional partition dispatcher with `ANCHOR=1 ANCHOR_PARTITION_PLAN=plan.txt`; each plan row is `pattern position mode seconds list log out`. For mode 1 list rows are `anchor shard`; for mode 2 they are `anchor shard lo hi` (half-open, ascending, disjoint; use `ADAPTIVE_BLOCK=1` for capped retries). Audit each job using `python3 -B continuation/audit-w7d5-anchor-partition.py pattern position mode census list log` (add `--adaptive` if applicable). Merge mode 2 audited interval files with `python3 -B continuation/merge-w7d5-anchor-partitions.py 2 census bank_count audited.tsv ...`, then mode 1 with all completed shard rows. No terminal count is silently discarded.

Unrestricted interval: 5,901–5,905 plays.

## Literal representatives, exact equivalent targets, and balanced cuts

The [independent anchor geometry](w7d5_anchor_first_geometry.py) reconstructs each occupied rotation class from the word, reverses it for the leftward extension, and groups unblocked first targets only when the join length, relabeled occupied mask, and (for a leftward extension) relabeled reversed right endpoint all agree. The latter endpoint is necessary for the later direction switch. The [representative merger](merge-w7d5-anchor-reps.py) checks the complete literal target geometry, fills analytically blocked targets and copies only exact equivalent target vectors, and adds deeper counts with their literal multiplicities. The first depth remains one.

Controls: U53 pattern 0 position 0 anchor 12 has 304 literal targets grouped into 152 representatives; their completed depth vectors reproduce (1,8184,3632,4,0,0) exactly. Literal targets 0 and 5 independently reproduce (1,9,202,0,0,0). U53 anchor 21 and interior anchor 75 were also checked against every previously completed literal row, including the 24 analytically blocked targets of anchor 75.

For the U54 subset of 48 pattern-1 hypotheses, [selected anchors](w7d5-54-anchor-selected.txt) and [exact representative ledger](w7d5-54-anchor-reps.tsv) record 1,532 of 1,802 representatives, completing 37 anchor hypotheses (already included in the 316 above). The remaining 270 representative searches are open; none is counted as a complete hypothesis. SHA-256 of the selected list `c673e52dccf4401e65259ba6cc377c9bd24b987c73cdaf5a82135c536d631d30`; representative ledger `f09fd00602c79e7ac4a59c80ab538480c9cb9f42f454e92b1bc66b5ca6fbd8b1`.

Reconstruct exact missing work:
```sh
python3 -B continuation/merge-w7d5-anchor-reps.py /tmp/u54/anchor-census.txt continuation/w7d5-54-anchor-selected.txt /tmp/u54/anchor-reps continuation/w7d5-54-anchor-reps.tsv
```

The optional [anchor cut patch](w7d5-anchor-cut.patch), applied after the literal partition patch, creates balanced first-appended-block offset intervals using the same rank-filtered candidates and direction-specific occupancy. Use `ANCHOR=1 ANCHOR_CUT_PLAN=jobs.txt CUT_OUT=cuts.tsv`, with job rows `pattern position anchor shard maximum_candidates`. [Audit](audit-w7d5-anchor-cuts.py) verifies gap-free coverage. On U53 pattern 1 position 2 anchor 75 shard 0, six cuts with limit 100 sum to 547 exact compatible first appended blocks, matching depth 2 of the previously completed literal shard. Cut counts are scheduling information only; only complete interval replays credit exclusions.

## Gap-free anchor interval evidence

The [anchor interval merger](merge-w7d5-anchor-blocks.py) independently validates literal representative geometry, rejects overlaps, and reconstructs a complete representative row only when the entire offset domain is covered. Its two-interval U53 control exactly reproduces the prior anchor75 shard0 vector. The U54 [selected block targets](w7d5-54-anchor-block-targets.txt) and [interval ledger](w7d5-54-anchor-block-intervals.tsv) contain 3,079 exact intervals over 199 representatives, with 318,420,124 of 421,233,051 offset slots covered. 147 of 199 targets are complete and already included in the representative ledger; 131 interval gaps remain. The interval count and representative count are not additional anchor exclusions. SHA-256: targets `22ce806c7cd093eaa6fa8251917ede5427fe024cfdd6c359b23e5d98c479b637`; intervals `c769e13f885265fa0a38779b8845f044e527bc2084503855b0b64689331f2635`.

Reconstruct the missing offsets:
```sh
python3 -B continuation/merge-w7d5-anchor-blocks.py /tmp/u54/anchor-census.txt 2116749 continuation/w7d5-54-anchor-block-targets.txt /tmp/u54/anchor-blocks continuation/w7d5-54-anchor-block-intervals.tsv
```
