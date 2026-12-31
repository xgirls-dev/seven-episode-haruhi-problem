# The seven-episode Haruhi problem

Find the shortest word over seven symbols that contains all 5,040 permutations as contiguous seven-symbol windows. Each symbol represents one episode, and windows can overlap.

**The unrestricted minimum is open.** Andrei Teodorescu's word of 17 August 2026 is the shortest known, at 5,905 plays. The catalogue in this repository holds the 98 words of that length, up to relabelling and reversal. No search recorded here has produced a word of 5,904 or fewer.

Jakub Halfar's notes through 25 November 2026 separate the lower bounds by how they were checked. 5,899 is proved in Lean. 5,900 is proved on paper, with two independent programs for each statement; the Lean write-up of that argument still uses `native_decide`. 5,901 is a finished computation, not a Lean theorem: 7 of its 30 statements are in Lean, and most statements were run in one program. 5,902 is open. Justin Lebar's Lean proof gives 5,898. [Record announcement](https://groups.google.com/g/superpermutators/c/D5sKkV2jBuc) · [Almanac page for n = 7](https://superpermutations.com/n/7) · [Halfar's notes](https://github.com/jhalfar/superpermutations/blob/main/attempts/n7.md) · [5,901 write-up](https://github.com/jhalfar/superpermutations/blob/main/proofs/n7_5901/PROOF_5901.md)

## Current search

The six-long-join, weight-eight branch at 5,901 plays is now fully excluded:

- [Deficit 53](certificates/C1001-5901-weight-eight-six-joins-u53/STATEMENT.md): all 11,770 normalized starts excluded in the fresh exact replay ledger, with the final root covered by audited exact splits and symmetry.
- [Deficit 54](continuation/weight-eight-six-joins-u54.md): 13,022 of 13,022 normalized starts excluded. The complete per-root ledger matches the independent ordered census, with zero terminal paths and an empty frontier.

[C999](certificates/C999-5901-weight-eight-six-joins-u52/STATEMENT.md), [C1000](certificates/C1000-5901-weight-eight-six-joins-u54/STATEMENT.md) and [C1001](certificates/C1001-5901-weight-eight-six-joins-u53/STATEMENT.md) together exclude every possible deficit in this family. Both U53 and U54 have tested standalone verifiers (clean bank/census audit and short exact replay, not a fresh full direct run). These are scoped computer-assisted exclusions, not new unrestricted lower bounds. The minimum remains between 5,901 and 5,905 plays.

[C1002](certificates/C1002-5901-weight-nine-eight-joins-u46/STATEMENT.md) excludes deficit 46 in the weight-nine, eight-long-join family at 5,901 plays (all 4,673 normalized starts). [C1003](certificates/C1003-5901-weight-nine-eight-joins-u47/STATEMENT.md) excludes deficit 47 (all 9,444 normalized starts). Both use audited exact partitions and checked symmetry, with clean bank/census and full-ledger audits and bounded direct controls.

[C1004](certificates/C1004-5901-weight-nine-eight-joins-u48/STATEMENT.md) excludes deficit 48 in all 7,233 normalized starts. Together with C987–C990 and C1002–C1003, this closes the weight-nine eight-long-join family at 5,901 plays. The full restricted ledger matches both ordered censuses; the packaged verifier passed its literal control and exact replay of roots [0,2). Other join counts and weights remain, and the unrestricted minimum is still between 5,901 and 5,905.

[C1009](certificates/C1009-5901-weight-seven-four-joins-u60/STATEMENT.md) excludes the final deficit 60 in the four-long-join, weight-seven family at 5,901 plays. All 7,176 oriented root-pattern pairs are excluded; C1005–C1009 close this family. The packaged verifier passed the independent ledger audit and short exact replay. Other join counts and weights remain.

[C1010](certificates/C1010-5901-weight-seven-five-joins-u44/STATEMENT.md) and [C1011](certificates/C1011-5901-weight-seven-five-joins-u46-u50/STATEMENT.md) reduce the weight-seven five-long-join family at 5,901 to deficits 51–60. The most recent certificate checks both join patterns for every resource-surviving cycle/path case at deficits 46–50, with a full uncapped standalone replay. The unrestricted interval remains 5,901–5,905.

[C1012](certificates/C1012-5901-weight-seven-five-joins-u51/STATEMENT.md) excludes deficit 51 in the same five-long-join family. All 3,878 normalized root-pattern pairs are complete, and the additional short-cycle case is excluded by literal replay. Deficits 52–60 remain for this family.

[C1013](certificates/C1013-5901-weight-seven-five-joins-u52/STATEMENT.md) excludes deficit 52, including the additional one-repeat and split long-cycle cases. All 6,996 normalized root-pattern pairs are complete, and the special cases passed exact literal replays. Deficits 53–60 remain in the five-long-join family.

## Verified work

| Result | Scope | Evidence |
| --- | --- | --- |
| 5,905-play construction | All 5,040 orders appear. An independent check also finds a 463-arc supplementary path and 66 period-six cycles. | [Word](witness/teodorescu-5905.txt) · [Playlist checker](research/sol/delivery/check_playlist.py) · [Geometry verifier](continuation/verify-geometry.py) |
| Corridor deficit bounds for shorter candidates | A shortest word of at most 5,901, 5,902 or 5,903 plays needs deficit at least 42, 35 or 26 respectively. The unrestricted minimum remains between 5,901 and 5,905 plays. | [5,901 cutoff (C974)](certificates/C974-corridor-5901-u42/STATEMENT.md) · [5,902 cutoff (C972)](certificates/C972-corridor-5902-u35/STATEMENT.md) · [5,903 cutoff](certificates/corridor-excess-five/STATEMENT.md) |
| 5,905 is optimal with a short-cycle decomposition near the record catalogue | Exact for words admitting a decomposition whose open path uses at most seven arcs outside the archived catalogue support and whose cycles have period at most 80. | [Proof, enumeration, and reproduction commands](continuation/README.md) |
| 5,905 is optimal in a second short-cycle family | The support includes every six-letter rotation arc as well as the catalogue. The path may use at most six other arcs, and each cycle may have period at most 75. | [Proof and reproduction commands](continuation/README.md) · [Path log](continuation/routes-6-allrotations.log) · [Contact log](continuation/routes-6-allrotations-contact.log) |
| Positive-score simple cycles, periods 7 through 109 | One row for each of these 103 periods, classified up to cyclic shift and relabeling. The file is not a sample. Through period 80 the positive shapes have periods 35, 64, and 76. A separate search excludes profitable short-cycle support for a fresh period-76 attachment through period 95 under the stated hypotheses. Period 81 is outside that proof and inside the saved-path construction search below. | [Cycle data](continuation/cycles-7-109.jsonl) · [Relay data](continuation/relay-76-score-negative8.jsonl) · [Cycle checker](continuation/check-cycles.js) |
| Optima for the archived record backbones | 5,905 is optimal for each of 35 labelled backbone sets obtained from the 98 archived record words, allowing arbitrary class order, phase, and attachments within that model. | [Theorem](archives/haruhi-backbone-theorem.pdf) · [Certificate archive](archives/haruhi-seven-proof-checks.zip) |
| Earlier restricted exclusions | Rotation-run reordering, arbitrary shortening edits in windows of length at most 256 in W-0021, two-fragment splices from the record variants, and additional families. Each result states its own hypotheses. | [Earlier proofs, certificates, and reproduction index](archives/README.md) |
| Construction search from 17,589 archived path profiles | Not an exhaustive search of all words. The completed single-cycle searches cover positive shapes at periods 64, 76, and 81, plus the score-8 shape at period 104, filled only by ordinary six-cycles. The 947 surviving cases were exhausted by exact cover. The separate two-copy search for that period-104 shape had no eligible completion after the counting and connectivity filters. The mixed list below is the same kind of search. | [Search and controls](continuation/README.md) · [Exact-cover output](continuation/attachment-results.jsonl) · [Period-104 output](continuation/attachment-104-results.jsonl) · [Two-copy summary](continuation/attachment-double104-scan-summary.log) |

The supplementary graph uses six-symbol windows as vertices and seven-symbol windows as directed arcs. Removing one copy of every required permutation arc leaves an open path and closed cycles. The required arcs themselves form 720 directed rotation classes. The proof tracks how many classes each supplementary piece can reach and which pieces can attach through repeated-symbol windows.

## Reproduce the checks

Use Python 3.10 or later and Node.js. The following commands run from the repository root.

```sh
python research/sol/delivery/check_playlist.py witness/teodorescu-5905.txt --limit 5905
python continuation/verify-geometry.py continuation/cycles-7-109.jsonl --relay-log continuation/relay-76-score-negative8.jsonl
node continuation/check-cycles.js 7 109
```

The Python geometry verifier checks the concrete cycle spellings and the archived relay log. The Node programs rerun the exhaustive searches. See the [proof notes](continuation/README.md) for the complete commands, including the longer path searches. The [archive index](archives/README.md) gives the earlier certificate locations and identifies exploratory results that are outside the proved exclusions.

## Contributing

Two open cases in the restricted proof are paths using more than seven arcs outside the original catalogue and decompositions with cycles longer than the periods already excluded. Period 81 is the first positive-score period that proof does not cover. It is not an unsearched construction: the saved-path search already included that one score-3 shape, together with periods 64 and 76, and exact cover refuted the survivors. That search still only saw archived path profiles filled by ordinary six-cycles.

The count and connectivity filters for pairs of cycles chosen from periods 64 and 104 are complete. Exact cover of the [4,226 surviving pairs](continuation/attachment-mixed64-104-pairs.jsonl) is now complete as well. Every row has `"length": null` and `"capped": false`. The maximum node count is 204. Of the 4,226 pairs, 4,074 use periods 64 and 104, and 152 use two period-64 cycles; the scan that wrote the list admits both. [Filter summary](continuation/attachment-mixed64-104-scan-summary.log) · [Exact-cover output](continuation/attachment-mixed64-104-results.jsonl)

Further searches from 28 November 2026, all negative inside the families they name, are written up in the [continuation notes](continuation/README.md). They include ordinary-six-cycle completions of high-scoring archived paths with no exceptional cycle, a period-35 attachment search, and direct edits of the 98 record words. A later census found a simple cycle of period 173 and score 11; on the archived paths it produces one ordinary-six-cycle candidate, and that candidate has no completion. None of this produced a word of 5,904 or fewer.

Checkable claims, each with a verifier that recomputes rather than rereads a log, are indexed in [certificates/README.md](certificates/README.md).

A shorter construction should include the full word and the command output from the independent playlist checker. An exclusion should include the precise family it covers, a verifier we can rerun, and a record of any capped or unfinished runs.

The record catalogue is attributed in its [source notice](research/sol/delivery/SOURCE-NOTICE.txt), alongside its [source license](research/sol/delivery/SOURCE-LICENSE.txt). The earlier archives retain their original notices and licenses.

[C1014](certificates/C1014-5901-weight-seven-five-joins-u53/STATEMENT.md) excludes deficit 53 in the five-long-join, weight-seven family. All 12,660 normalized root-pattern pairs and all special S=1 cases are excluded; the final root ledgers reconcile exact first-target and kept-offset partitions. Deficits 54–60 remain in this family. The unrestricted interval remains 5,901–5,905.

[C1096](certificates/C1096-5901-u55-hole-aware-exact-cover/STATEMENT.md) excludes required rank 130 in the U55 A7–8 route by hole-aware exact cover, with all eight B words and 61 resource tuples independently checked. Original U55 remains 1,122/1,146; the unrestricted range is 5,901–5,905.

[C1097](certificates/C1097-5901-u55-direct-required-rank-bands/STATEMENT.md) excludes twelve more required-B singleton modes for rank 7–8 at U55, with 144 independently matched direct-anchor vectors. Original U55 remains 1,122/1,146; unrestricted range 5,901–5,905.

[C1098](certificates/C1098-5901-u55-original-anchor-subset/STATEMENT.md) closes three additional original normalized U55 anchors by 876 exact representatives and independent uncapped whole-root replay. Original U55 is now 1,125/1,146, with 21 remaining; unrestricted range 5,901–5,905.
