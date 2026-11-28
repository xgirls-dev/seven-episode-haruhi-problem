# C007. No archived path plus one period-35 cycle completes by ordinary six-cycles

## Claim

Re-run `continuation/scan_long_attachments.py` on `continuation/cycles-7-109.jsonl` for period 35 and minimum cycle score 5, using only the archived path files named in the manifest. The scan emits 7,150 pairs. Re-run `continuation/finish-attachments.py` on those pairs with node cap 250,000. Every pair finishes as an exact cover with no cap and with no word.

Each emitted cycle has period 35. The scan's own summary reports 17,589 paths.

## Scope

This re-derives the candidate list and re-solves it. It is the family of archived simple paths joined to one relabeling of a positive period-35 cycle, then filled by ordinary six-cycles at the slot count the scan records. Paths outside the bank, two or more exceptional cycles, and fillers that are not ordinary six-cycles are outside the claim. The fill note in `certificates/lemmas/six-cycle-fill.md` is not machine-checked.

## Kind

Proof inside that family. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
