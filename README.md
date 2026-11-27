# The seven-episode Haruhi problem

Find the shortest word over seven symbols that contains all 5,040 permutations as contiguous seven-symbol windows. Each symbol represents one episode, and windows can overlap.

**The unrestricted minimum is open.** Andrei Teodorescu's 5,905-play word supplies the upper bound. Jakub Halfar's published computer-assisted proof gives a lower bound of 5,901. The five lengths from 5,901 through 5,905 remain possible. [Record announcement](https://groups.google.com/g/superpermutators/c/D5sKkV2jBuc) · [Lower-bound proof](https://github.com/jhalfar/superpermutations/blob/main/proofs/n7_5901/PROOF_5901.md)

## Verified work

| Result | Scope | Evidence |
| --- | --- | --- |
| 5,905-play construction | All 5,040 orders appear. An independent check also finds a 463-arc supplementary path and 66 period-six cycles. | [Word](witness/teodorescu-5905.txt) · [Playlist checker](research/sol/delivery/check_playlist.py) · [Geometry verifier](continuation/verify-geometry.py) |
| 5,905 is optimal with a short-cycle decomposition near the record catalogue | Exact for words admitting a decomposition whose open path uses at most seven arcs outside the archived catalogue support and whose cycles have period at most 80. | [Proof, enumeration, and reproduction commands](continuation/README.md) |
| 5,905 is optimal in a second short-cycle family | The support includes every six-letter rotation arc as well as the catalogue. The path may use at most six other arcs, and each cycle may have period at most 75. | [Proof and reproduction commands](continuation/README.md) · [Path log](continuation/routes-6-allrotations.log) · [Contact log](continuation/routes-6-allrotations-contact.log) |
| Positive-score simple cycles through period 109 | Exhaustive classification up to cyclic shift and relabeling. Through period 80 the positive shapes have periods 35, 64, and 76. A separate search excludes profitable short-cycle support for a fresh period-76 attachment through period 95 under the stated hypotheses. | [Cycle data](continuation/cycles-7-109.jsonl) · [Relay data](continuation/relay-76-score-negative8.jsonl) · [Cycle checker](continuation/check-cycles.js) |
| Optima for the archived record backbones | 5,905 is optimal for each of 35 labelled backbone sets obtained from the 98 archived record words, allowing arbitrary class order, phase, and attachments within that model. | [Theorem](archives/haruhi-backbone-theorem.pdf) · [Certificate archive](archives/haruhi-seven-proof-checks.zip) |
| Earlier restricted exclusions | Rotation-run reordering, arbitrary shortening edits in windows of length at most 256 in W-0021, two-fragment splices from the record variants, and additional families. Each result states its own hypotheses. | [Earlier proofs, certificates, and reproduction index](archives/README.md) |
| Construction search from 17,589 archived path profiles | The completed single-cycle searches cover positive shapes at periods 64, 76, and 81, plus the score-8 shape at period 104. The 947 surviving cases were exhausted by exact cover. The separate two-copy search for that period-104 shape had no eligible completion after the counting and connectivity filters. | [Search and controls](continuation/README.md) · [Exact-cover output](continuation/attachment-results.jsonl) · [Period-104 output](continuation/attachment-104-results.jsonl) · [Two-copy summary](continuation/attachment-double104-scan-summary.log) |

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

Two open cases are paths using more than seven arcs outside the original catalogue and decompositions with longer cycles. The cycle audit identifies the first unhandled positive cycle period as 81. The count and connectivity filters for pairs of cycles chosen from periods 64 and 104 are complete. The [4,226 surviving pairs](continuation/attachment-mixed64-104-pairs.jsonl) are available for exact cover. The checker takes `--offset` and `--stride` so independent contributors can run different portions of that list. [Filter summary](continuation/attachment-mixed64-104-scan-summary.log)

A shorter construction should include the full word and the command output from the independent playlist checker. An exclusion should include the precise family it covers, a verifier we can rerun, and a record of any capped or unfinished runs.

The record catalogue is attributed in its [source notice](research/sol/delivery/SOURCE-NOTICE.txt), alongside its [source license](research/sol/delivery/SOURCE-LICENSE.txt). The earlier archives retain their original notices and licenses.
