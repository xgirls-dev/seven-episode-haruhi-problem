# C009. The 4,226 saved pairs from periods 64 and 104 have no ordinary six-cycle completion

## Claim

Each line of `pairs.jsonl` gives an open path, two simple cycles, and a number of ordinary six-cycle slots. There are 4,226 lines. Every cycle has period 64 or 104 and score at least 4. For every line the exact-cover search in `continuation/finish-attachments.py`, with node cap 250,000, finishes without a cap and without a word of length at most 5,904.

Slack `5 * slots - (missing classes)` is in {0, 1, 2, 3, 4}, and the supplementary-arc count is at most 858.

## Scope

The claim is about these 4,226 instances only. Of them, 4,074 use one period-64 cycle and one period-104 cycle, and 152 use two period-64 cycles; the verifier counts both. The filter that extracted the list is not re-run. The six-cycle fill note is not machine-checked.

## Kind

Proof for these instances and this slack range. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
