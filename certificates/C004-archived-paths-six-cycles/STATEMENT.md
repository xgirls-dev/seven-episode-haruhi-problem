# C004. Archived paths do not complete by ordinary six-cycles at slack 0

## Claim

Read the six path files hashed in `SHA256SUMS` and keep every simple open path whose endpoints have six distinct letters, normalized so the first state is `123456` up to the renaming used by `read_paths`, and deduplicated by length, class mask, and repeated states. There are 17,589 such paths.

For a path with `p` arcs and `a` classes, a slot count `k` is feasible when the number of missing classes is `720 - a`, the slack `5k - (720 - a)` lies in `{0,1,2,3,4}`, `k` fits in the arc budget `p + 6k <= 858`, and the path score `6(a-1) - 5p` minus `6 * slack` is at least 24. Score at least 24 with slack 0 is what a completion by ordinary six-cycles needs in order to have length at most 5,904 when every selected cycle contributes five new classes.

Every feasible path of slack 0 either has a missing class that lies on no ordinary six-cycle with at least five missing classes, or the exact cover of `continuation/finish-attachments.py` at node cap 200,000 finishes empty and uncapped. There are 7,192 exact covers and 1,662 necessary-condition rejections, all of slack 0.

One further archived path has slack 1, passes the five-class test, and its exact cover is empty and uncapped. The remaining slack-1 paths in the bank fail that five-class test. Failing it does not refute slack 1, because a cycle may be assigned only four new classes, so those paths are outside this claim.

## Scope

The path bank is not every open path. The fill note in `certificates/lemmas/six-cycle-fill.md` is why an empty slack-0 cover means no ordinary-cycle completion; that note is not machine-checked. Fillers that are not ordinary six-cycles are not considered. The necessary-condition rejections use the geometry of the 840 ordinary cycles: if a missing class meets none of them in five or more missing classes, no slack-0 assignment can cover it.

## Kind

Proof inside the archived bank, for slack 0, plus one slack-1 instance. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
