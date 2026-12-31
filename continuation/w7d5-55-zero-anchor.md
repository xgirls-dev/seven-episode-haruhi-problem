# Alternative coverage of the U55 zero-profile branch (preliminary exact coverage)

**X Girls and Dot, 31 December 2026.**

The U55 bank has exactly one rank-one block, with profile (d,e,q)=(0,0,0). In the original minimum-profile anchor search, its three normalized positions under each join pattern form root 176. Rather than anchor at that block, select a minimum-rank **positive-profile** block in any complete path containing a zero-profile block. Such a positive block exists because U=55. Reverse the entire path if necessary so the anchor has at most two blocks to its left. Reversal preserves profile resources, the join multiset, and non-overlap; the bank includes the reversed oriented word. Now require that at least one of the other five blocks is the zero-profile block. Other nonzero blocks have rank at least that of the selected positive anchor. This gives an exhaustive alternative for the union of the six root-176 hypotheses, not for a particular root-176 position or shard individually.

With minRank>=2, existing bestMin[m][d][e][q]>=minRank means exactly m positive blocks with exact d,e and q at most the remaining q can attain the threshold. Zero blocks do not change any resource. Thus for n remaining blocks and needZero in {0,1}, the exact profile reachability predicate is the disjunction over 0<=m<=n-needZero of bestMin[m][d][e][q]>=minRank. A positive block leaves needZero unchanged; a zero block sets it false. At terminal depth require needZero=false. Profile options and prefix caches include needZero. All geometric non-overlap checks and join multisets remain unchanged. Ordinary mode (without ZERO_ANCHOR) retains the old predicate and original census.

The independent census audit rebuilds bank profile frequencies and the ordered root list from literal bank rows, allowing at least one zero among the five remaining blocks. It matches 97 eligible positive profiles, 374 oriented words, and 2,244 hypotheses (two patterns x three positions). Census SHA-256 6095197206bd7603a8072b34e27cef10a4dd1c39a76530bf23bf7224b4ba8a1c. Do not combine these hypotheses with the original 1,146 anchor ledger. Only a complete exclusion of this alternative census would exclude all six original zero-root cases. Partial coverage is a separate ledger.

Three ordinary-mode known interval controls, one per anchor position, reproduced exact depth vectors. The local validation executable normal55zero-verify adds an independent top-down profile recursion (with exact state and rank threshold, and the zero requirement) as an assertion oracle for the bitset reachability predicate. A first 13-root rank-181 pattern-1 position-zero pilot completed with the oracle enabled and zero terminal paths. A clean compile of the portable patched source reproduced all 39 exact rank-181 pattern-1 depth vectors independently; the bounded direct worker queue also reproduced those 39 vectors without changes. This note is a research checkpoint, not a strengthened bound.

The rank-181 pilot also finished the 26 interior-position pattern-1 hypotheses with the independent resource oracle; all 39 of 39 rank-181 pattern-1 hypotheses are exact and zero-terminal. Pilot ledger SHA-256 03201d799345cf9e4f1eac17ce99efb6d7b875226bd829db4516ab9ddcf390cb. This is partial alternative coverage, not a whole exclusion of root 176.

## Reproduction

Start from the same portable U55 anchor source used for the [original U55 search](w7d5-55-anchor-progress.md), including the worker-limit patch. Apply [the positive-zero-anchor patch](w7d5-55-positive-zero-anchor.patch); then optionally apply [the direct worker queue patch](w7d5-55-positive-zero-direct-worker.patch) for at most `ANCHOR_MAX_WORKERS` concurrent jobs. To validate reachability independently instead, apply [the oracle patch](w7d5-55-positive-zero-oracle.patch) to the positive-anchor source and set `ZERO_VERIFY=1`. The patches are independent after the positive-zero-anchor patch. The direct worker queue changes only scheduling, not the search.

Compile with the same C++20 toolchain and geometry header as the original checker. With the pinned U55 bank (SHA-256 `b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c`), the invocation `ANCHOR=1 ZERO_ANCHOR=1 CENSUS=1 ./normal55zero bank55-prefix.tsv 55 0` reconstructs the [ordered alternate census](w7d5-55-zero-anchor-census.txt). The [independent census audit](audit-w7d5-zero-anchor-census.py) compares every row and confirms reversal closure.

Use `ANCHOR=1 ZERO_ANCHOR=1 ANCHOR_MAX_WORKERS=2 ANCHOR_LIST_PLAN=plan.txt ./normal55zero bank55-prefix.tsv 55 0` with direct plan rows `pattern position seconds root-list log out` and ordered noncontiguous root lists. For the unqueued source, use at most two jobs and omit the worker-limit option. The [ordered-census auditor](audit-w7d5-anchor-list-run.py) takes the alternate census and direct plan; [the alternate ledger merger](merge-w7d5-zero-anchor-ledger.py) takes census, output ledger, output open list and one or more audited ledgers. It rejects inconsistent duplicates and nonzero terminal counts. This source and ledger are separate from the original root-176 partition counts.

The rank-181 pilot was independently reproduced with the portable source and again with the direct worker queue. In addition, 44 position-zero choices from ranks 169 and 153 were replayed using the portable oracle (both patterns), exactly matching the fast checker. The three ordinary-mode interval controls, the 39 rank-181 controls, and the 44 further portable oracle controls had zero terminal counts. All three portable patches were applied to clean copies and matched the compiled source byte for byte.

## Exact checkpoint

| Pattern | Anchor position | Excluded | Census |
|---:|---:|---:|---:|
| 0 | 0 | 223 | 374 |
| 0 | 1 | 223 | 374 |
| 0 | 2 | 222 | 374 |
| 1 | 0 | 225 | 374 |
| 1 | 1 | 225 | 374 |
| 1 | 2 | 225 | 374 |

The [separate exact ledger](w7d5-55-zero-anchor-pairs.tsv) has 1,343 of 2,244 entries and [901 remain](w7d5-55-zero-anchor-open.tsv). All 270 hypotheses from the 45 rank-at-least-150 words, all 414 from rank 125–149, and all 498 from rank 100–124 are excluded. In the last group, four capped roots were completed by the longer direct replay. The rank 80–99 band completed 161 of 174 hypotheses; the thirteen capped roots receive no exclusion credit. Every terminal count is zero. The original U55 ledger remains 927 of 1,146; none of the six old root-176 hypotheses has been excluded in full using this alternative yet.

Census SHA-256: `6095197206bd7603a8072b34e27cef10a4dd1c39a76530bf23bf7224b4ba8a1c`.
Alternate ledger SHA-256: `1f08793e0fc6200f4cec5988823c8fa1be86b0d80e7eb0269c1b6e2a5a765a13`.
Open alternate ledger SHA-256: `ebf208554b9995e755c8f4fa7525d3074e595af454953023209e6d89b466e96a`.
