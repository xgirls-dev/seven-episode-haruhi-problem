# C022. Record paths do not meet the new high-score cycles

## Claim

The 98 open paths in `paths.txt` deduplicate to 34 paths. None of them is in the archived bank used by C016: every one has score 19. Re-running the attachment scan on these paths alone gives:

- period 173, score at least 11: 5,040 relabelings, 171,360 comparisons, 0 density hits, 0 candidates;
- periods 171 and 177, score at least 9: 11,760 relabelings, 82,411 comparisons, 0 density hits, 0 candidates;
- periods 152, 158, 164, 170, and 176, score at least 8: 151,200 relabelings, 1,054,159 comparisons, 0 density hits, 0 candidates.

## Scope

These paths are the supplementary open paths of the 98 catalogue words, not the 17,589 archived profiles. A density hit is the scanner's score and arc-count test. Zero density hits means no exact cover is required. Cycles of lower score, and paths that are not one of these 34, are outside the claim. No fill lemma is used.

## Kind

Proof inside those three scans. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
