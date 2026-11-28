# C016. No archived path completes by ordinary six-cycles at slack 0 or 1

## Claim

Read the six archived path files and keep the 17,589 simple open paths with distinct-letter endpoints, normalized and deduplicated as in `read_paths`. For a path with `p` arcs and `a` classes, a slot count `k` is feasible when the slack `5k - (720 - a)` lies in `{0,1,2,3,4}`, `p + 6k <= 858`, and the path score `6(a-1) - 5p` minus `6 * slack` is at least 24. No archived path has a feasible slot of slack 2 or more. The feasible instances are exactly:

| Slack | Score | Missing class on no ordinary cycle with at least `5 - slack` missing classes | Exact covers, all empty and uncapped |
| --- | --- | --- | --- |
| 0 | 24 | 1,638 | 7,179 |
| 0 | 29 | 24 | 13 |
| 1 | 30 | 5,413 | 1,002 |

The node cap is 200,000. None of the 8,194 covers hits it, and none returns a word.

A missing class that lies on no ordinary six-cycle with at least `5 - slack` of its classes still missing cannot be assigned to any row the solver would generate. That rejection is necessary for an ordinary-cycle completion at that slack. The 1,002 slack-1 covers are the paths C004 left unchecked because they fail the stricter five-class test and pass the four-class test, together with the one slack-1 path C004 already covered.

## Scope

This is every ordinary six-cycle completion of an archived path that the score identity can bring to length at most 5,904 inside slack 0 through 4. The six-cycle fill note is not machine-checked. Paths outside the bank, and fillers that are not ordinary six-cycles, are outside the claim.

## Kind

Proof inside the archived bank and this slack model. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
