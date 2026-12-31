# Grouped special-profile re-anchoring (preliminary exact coverage)

**X Girls and Dot, 31 December 2026.**

Extend C1016/C1017 from a single designated special rank to a closed contiguous range [L,H] of profile ranks. In a path whose minimum rank lies in that range, all blocks have rank at least L and at least one block is special (rank in [L,H]). If the six-block resource sum cannot be attained using only special profiles, select a minimum-rank nonspecial block, of rank r>H. Reverse the path when needed so at most two blocks are to its left. All other blocks are either special or rank >=r. This alternately covers the union of the original hypotheses whose minimum rank is in [L,H].

Let T[z] be the exact set of resource triples (sd,se,sq) obtainable from z special blocks, permitting repeated profiles and computed by finite sum-set recursion starting with T[0]={(0,0,0)}. Discard triples exceeding the target resources. If T[6] contains a triple with d=U, e=E and q<=Q, an all-special case must be handled separately; the source refuses the grouped search in that case. Otherwise, for residual resources (d,e,q), remaining blocks n, special-needed flag b and anchor rank r, the necessary exact resource reachability predicate is

exists z in [b,n], (sd,se,sq) in T[z] with sd<=d,se<=e,sq<=q and bestMin[n-z][d-sd][e-se][q-sq]>=r.

The special flag is cleared by any grouped special block and retained by every other choice. Terminal depth requires the flag false; all geometry and join multisets remain unchanged. The independent top-down oracle enumerates allowed profile choices literally rather than invoking the special sum-set predicate. Ordinary ungrouped and single-rank modes must reproduce existing controls.

For [12,15] the special profiles are (1,2,0),(1,3,0),(1,4,0),(1,5,0), so all-special is impossible since the total deficit is 55, not 6. C++ census and independent literal ordered census (including reversal closure) agree: 34 profiles, 118 oriented words, 708 alternate hypotheses. SHA-256 24b9f7529f1226880c3d6e88500d5c9856a3e850833ded2d9f0a23e4d9c8ffee. This family includes 47 still-open original hypotheses, not counting any alternate rows as original coverage. Only when fully excluded may the union be mapped back to those original hypotheses. The preliminary census study also found [2,4] 187 words, [12,17] 208 words, and [18,19] 74 words; these are planning censuses until independently verified by the grouped source.

Local source normal55group.cpp and normal55group-verify.cpp compiled. Use ANCHOR=1 SPECIAL_LO=12 SPECIAL_HI=15 SPECIAL_VERIFY=1 ANCHOR_MAX_WORKERS=2 ANCHOR_LIST_PLAN=... with the oracle executable. Fast replay is the same without SPECIAL_VERIFY and with the fast executable. A control at SPECIAL_RANK=1 with the grouped checker and independent resource oracle reproduced all 39 existing rank-181 pilot vectors exactly. No complete group exclusion is claimed at this checkpoint; partial search coverage is accounted for separately.

## Reproduction

Start from the exact checker source in [C1016](../certificates/C1016-5901-u55-special-rank6/check-paths.cpp). Apply [the grouped special-profile patch](w7d5-special-group-anchor.patch). To enable the independent resource oracle, apply [the grouped oracle patch](w7d5-special-group-oracle.patch) and set SPECIAL_VERIFY=1. For the resource-feasibility cache, optionally apply [the cache patch](w7d5-special-group-cache.patch) to the grouped fast source instead, with [the cached oracle patch](w7d5-special-group-cache-oracle.patch) if the oracle is desired. The resource cache stores the exact feasibility predicate (including the special-needed flag) and invalidates all entries whenever the anchor rank changes; it is not a new pruning rule. It does not change geometry or depth vectors. The grouped fast and oracle sources are C++20 and use the pinned shared geometry as in C1016.

Using the pinned U55 bank, run ANCHOR=1 SPECIAL_LO=12 SPECIAL_HI=15 CENSUS=1 ./normal55group bank55-prefix.tsv 55 0 to reproduce the [ordered census](w7d5-55-group12-15-census.txt). The [independent census auditor](audit-w7d5-group-census.py) takes the bank, census, lower rank and upper rank. Use the direct list-plan interface with exact root indices and at most two workers; the [ordered census auditor](audit-w7d5-anchor-list-run.py) and [group ledger merger](merge-w7d5-group-ledger.py) independently check exact completed rows. The latter takes lower rank, upper rank, census, output ledger, output open list and the audited input ledger(s). Capped rows are never credited.

All four portable patches were applied to clean copies of the pinned C1016 source and matched the tested local source byte-for-byte. Eight previously completed, nontrivial grouped anchor searches were replayed independently using both the cached oracle and the separately compiled cached fast checker. Every exact depth vector matched the original grouped oracle; all terminal counts were zero. [The control ledger](w7d5-55-group12-15-cache-controls.tsv) SHA-256 is 4b1c560ce3b4714237c44b4ba40307b763bc1f7c390221d2070bb89faa76b82d. This verifies the cache's exact behavior on those controls; no speed ratio is asserted.

Source SHA-256 digests: grouped patch d04c3768b826e47b95946fd5cd6cf71fd9f38810b18ce82fb3ce7db3976213cd; grouped resource oracle 0228feeafb1e2aa0d482fe9ba2ebc5f98d1a1edc69bf7784412a16712b70b4ec; cache patch 2f841fa0e061acaef6ff17763aaf6751eb11e68d8f834d63618f81fa577a435a; cached oracle 71a25368ae6756de304058c0aacb0c43f96c0a2ecefc966542be1bba6923a3f0.

## Exact checkpoint

| Pattern | Position | Exact exclusions | Census |
|---:|---:|---:|---:|
| 0 | 0 | 102 | 118 |
| 0 | 1 | 106 | 118 |
| 0 | 2 | 104 | 118 |
| 1 | 0 | 115 | 118 |
| 1 | 1 | 117 | 118 |
| 1 | 2 | 111 | 118 |

The first complete grouped oracle scan excluded 636 of 708 hypotheses. At this checkpoint, longer cached-oracle retries added 19 exact rows: 7/10 at P1 position zero, 8/9 at P1 position one, and four completed rows at P1 position two, whose retries are still running. All recorded terminal depths are zero. The [exact alternate ledger](w7d5-55-group12-15-pairs.tsv) now has **655 of 708** hypotheses; [53 remain](w7d5-55-group12-15-open.tsv), including eleven at pattern 1 and 42 at pattern 0. Only completed, audited rows are credited. Original coverage remains 941 of 1,146; the 47 open original hypotheses covered by the group theorem have not yet been closed. The separate zero-profile alternate search is unchanged. The overall range remains 5,901–5,905.

Exact ledger SHA-256 `eb271e17be7496fb71951113d569eab4ed7d3f130d35511667682a687e918aad`; open ledger SHA-256 `73bed32eb447015f8cbd84798351e9665bd2ee8db46d614306418577ecf796c2`.


## P1 completion

The remaining P1 oracle roots were reconciled by exact relabeling representative and half-open block partitions: 389 of 389 representatives, nine of nine roots, including ten representatives reconstructed from 24 intervals covering 60,161,330 of 60,161,330 offsets. The uncapped cached fast replay matched all 354 oracle vectors, and the packaged verifier's smoke audit passed. [C1019](../certificates/C1019-5901-u55-special-ranks12-15-p1/STATEMENT.md) therefore closes all 23 previously open original P1 hypotheses in these ranks. In P0, two more exact longer-budget rows completed; the group ledger is now 668/708, consisting of all 354 P1 and 314 P0 hypotheses. Only the 40 P0 alternate hypotheses remain. These are separate from the original effective frontier of 182 open hypotheses. The earlier table is a historical checkpoint. Current group ledger SHA-256 `a26dc8cf8fe6311dc1240451c4e79fab0950087ccd626db4ba496372f020228f`; open list SHA-256 `b79f2fbaa4d2fffb229b3b7b5f4c1f17f20c0f7e90033c70bf4b7987b9ab761b`.

## P0 nested two-interval exclusion

[C1020](../certificates/C1020-5901-u55-dual-ranks12-15-51-52-p0/STATEMENT.md) requires a minimum profile in [12,15] and a minimum nonspecial profile in [51,52]. All 120 dual-anchor alternatives match the independent uncapped replay exactly. Twelve grouped P0 hypotheses are recorded in [grouped certificate closures](w7d5-55-group12-15-closures.tsv), distinct from the exact direct depth vectors. Effective group coverage is 680/708 (326/354 P0 and 354/354 P1); [28 P0 alternatives remain](w7d5-55-group12-15-frontier.tsv). Group direct ledger stays 668/708. Original U55 coverage remains 964/1,146.

## P0 rank-53 nested exclusion

[C1021](../certificates/C1021-5901-u55-dual-ranks12-15-53-p0/STATEMENT.md) requires a minimum profile in [12,15] and a minimum nonspecial profile of rank 53. All 300 dual-anchor alternatives match the independent uncapped replay exactly. Nine more grouped P0 hypotheses are recorded in [grouped certificate closures](w7d5-55-group12-15-closures.tsv), distinct from exact direct depth vectors. Effective group coverage is 689/708 (335/354 P0 and 354/354 P1); [19 P0 alternatives remain](w7d5-55-group12-15-frontier.tsv). Group direct ledger stays 668/708. Original U55 coverage remains 964/1,146.

## P0 rank-17 nested exclusion

[C1022](../certificates/C1022-5901-u55-dual-ranks12-15-17-p0/STATEMENT.md) requires a minimum profile in [12,15] and a minimum nonspecial profile of rank 17. All 303 dual-anchor alternatives match the independent uncapped replay exactly. Six more grouped P0 hypotheses are recorded in [grouped certificate closures](w7d5-55-group12-15-closures.tsv), distinct from exact direct depth vectors. Effective group coverage is 695/708 (341/354 P0 and 354/354 P1); [13 P0 alternatives remain](w7d5-55-group12-15-frontier.tsv). Group direct ledger stays 668/708. Original U55 coverage remains 964/1,146.

## P0 rank-27 nested exclusion

[C1023](../certificates/C1023-5901-u55-dual-ranks12-15-27-p0/STATEMENT.md) requires a minimum profile in [12,15] and a minimum nonspecial profile of rank 27. All 153 dual-anchor alternatives match the independent uncapped replay exactly. One more grouped P0 hypothesis is recorded in [grouped certificate closures](w7d5-55-group12-15-closures.tsv), distinct from exact direct depth vectors. Effective group coverage is 696/708 (342/354 P0 and 354/354 P1); [12 P0 alternatives remain](w7d5-55-group12-15-frontier.tsv). Group direct ledger stays 668/708. Original U55 coverage remains 964/1,146.

## Complete grouped proof

[C1024](../certificates/C1024-5901-u55-special-ranks12-15-p0/STATEMENT.md) closes all twelve remaining P0 alternatives directly. All 3,366 legal first-target representatives are exact, including seven 30-second retries, and the uncapped replay matches all 326 direct P0 vectors. With C1020–C1023 covering 28 additional P0 alternatives and C1019 covering 354 P1 alternatives, the group is fully excluded (708/708). The direct ledger contains 680 vectors, its 28-row direct-open list corresponds exactly to the separate certificate closures, and the effective frontier is empty. The original frontier shrinks by 24 to 158 (988/1,146 total covered). The unrestricted range remains 5,901–5,905.
