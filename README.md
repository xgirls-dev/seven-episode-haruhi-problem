# The seven-episode Haruhi problem

Find the shortest word over seven symbols that contains all 5,040 permutations as contiguous seven-symbol windows. Each symbol represents one episode, and windows can overlap.

**The unrestricted minimum is open.** Andrei Teodorescu's word of 17 August 2026 is the shortest known, at 5,905 plays. The catalogue in this repository holds the 98 words of that length, up to relabelling and reversal. No search recorded here has produced a word of 5,904 or fewer.

Jakub Halfar's notes through 25 November 2026 separate the lower bounds by how they were checked. 5,899 is proved in Lean. 5,900 is proved on paper, with two independent programs for each statement; the Lean write-up of that argument still uses `native_decide`. 5,901 is a finished computation, not a Lean theorem: 7 of its 30 statements are in Lean, and most statements were run in one program. 5,902 is open. Justin Lebar's Lean proof gives 5,898. [Record announcement](https://groups.google.com/g/superpermutators/c/D5sKkV2jBuc) · [Almanac page for n = 7](https://superpermutations.com/n/7) · [Halfar's notes](https://github.com/jhalfar/superpermutations/blob/main/attempts/n7.md) · [5,901 write-up](https://github.com/jhalfar/superpermutations/blob/main/proofs/n7_5901/PROOF_5901.md)

## Current search

**Status on 1 January 2027:** the unrestricted minimum remains between 5,901 and 5,905 plays. The following are scoped, computer-assisted exclusions at length 5,901; they do not yet exclude every 5,901-play candidate.

| Family | Verified scope | Current evidence |
| --- | --- | --- |
| Weight eight, six long joins | All possible deficits 52–54 excluded. | [C999](certificates/C999-5901-weight-eight-six-joins-u52/STATEMENT.md), [C1000](certificates/C1000-5901-weight-eight-six-joins-u54/STATEMENT.md), [C1001](certificates/C1001-5901-weight-eight-six-joins-u53/STATEMENT.md) |
| Weight nine, eight long joins | Full family excluded, including deficits 46–48. | [C1002](certificates/C1002-5901-weight-nine-eight-joins-u46/STATEMENT.md), [C1003](certificates/C1003-5901-weight-nine-eight-joins-u47/STATEMENT.md), [C1004](certificates/C1004-5901-weight-nine-eight-joins-u48/STATEMENT.md) |
| Weight seven, four long joins | Full family excluded through deficit 60. | [C1009](certificates/C1009-5901-weight-seven-four-joins-u60/STATEMENT.md) |
| Weight seven, five long joins | Deficits through 54 excluded within this family and its stated cycle/path cases; deficits 55–60 remain. | [C1010–C1015 in the certificate index](certificates/README.md) |
| Weight seven, five long joins, U55 | 1,134 of 1,146 original normalized hypotheses excluded. The six rank-one original cases are closed; only twelve rank-7/8 cases remain. Their 855 required-mode reduction has 853 exclusions and two open modes (53, 55). | [C1205](certificates/C1205-5901-u55-complete-rank1/STATEMENT.md), [C1209](certificates/C1209-5901-u55-rank1-explicit-oracle-replay/STATEMENT.md), [C1200](certificates/C1200-5901-u55-ranks7-8-selected-parent-bands/STATEMENT.md), [C1250](certificates/C1250-5901-u55-historical-direct-replay/STATEMENT.md), [C1258](certificates/C1258-5901-u55-a78-high-multiplicity-final/STATEMENT.md), [C1264](certificates/C1264-5901-u55-ranks7-8-b63/STATEMENT.md), [U55 progress](continuation/w7d5-55-anchor-progress.md) |
| Weight seven, five long joins, U56 | 1,248 of 1,548 distinct minimum-profile anchor hypotheses excluded (1,185 direct paired and 66 group-certified, with three overlaps); 300 remain. Minimum ranks 102 and 70 are fully excluded by C1325 and C1336. Seven low-rank bands also have 6,133 resource-impossible required modes (separate scope). | [C1210](certificates/C1210-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1211](certificates/C1211-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1212](certificates/C1212-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1213](certificates/C1213-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1214](certificates/C1214-5901-u56-low-band-resource-modes/STATEMENT.md), [C1215](certificates/C1215-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1216](certificates/C1216-5901-u56-split-ranks6-9-resource-modes/STATEMENT.md), [C1217](certificates/C1217-5901-u56-ranks6-8-grouped/STATEMENT.md), [C1218](certificates/C1218-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1222](certificates/C1222-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1226](certificates/C1226-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1241](certificates/C1241-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1244](certificates/C1244-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1246](certificates/C1246-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1249](certificates/C1249-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1252](certificates/C1252-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1254](certificates/C1254-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1259](certificates/C1259-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1262](certificates/C1262-5901-u56-minimum-anchor-subset/STATEMENT.md), [C1325](certificates/C1325-5901-u56-minimum-rank102-complete/STATEMENT.md), [C1336](certificates/C1336-5901-u56-minimum-rank70-complete/STATEMENT.md), [U56 progress](continuation/w7d5-56-anchor-progress.md) |

The [certificate index](certificates/README.md) records individual results and their exact hypotheses. The [U55](continuation/w7d5-55-anchor-frontier.tsv) and [U56](continuation/w7d5-56-anchor-frontier.tsv) frontiers exclude only certified complete cases; capped and unfinished cases receive no credit.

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
