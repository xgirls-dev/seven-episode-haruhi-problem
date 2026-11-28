# C008. Period-93 and period-105 attachments have no ordinary six-cycle completion

## Claim

Each line of `pairs.jsonl` gives an open path, one simple cycle of period 93 or 105 and score 3, and a number of ordinary six-cycle slots. There are 519 lines: the file is exactly the candidate list produced by the archived-path scan for those periods at minimum score 3. For every line the exact-cover search in `continuation/finish-attachments.py`, with node cap 250,000, finishes without a cap and without a word of length at most 5,904.

Slack is in {0, 1, 2, 3, 4}, the supplementary-arc count is at most 858, and the score sum is at least 24.

## Scope

The claim is about these 519 instances only. The filter that extracted them is not re-run. The six-cycle fill note is not machine-checked.

## Kind

Proof for these instances and this slack range. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
