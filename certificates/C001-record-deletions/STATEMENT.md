# C001. No short deletion of a catalogue word

## Claim

The file `research/sol/delivery/catalogue.txt` contains 98 words. Each word has length 5,905 and its contiguous seven-symbol blocks include every permutation of its seven symbols.

For every such word, every start index, and every width in {1, 2, 3}, deleting those symbols drops at least one permutation. For every pair of indices at which the same six-symbol block occurs, deleting the symbols strictly between those indices also drops at least one permutation.

## Scope

The check is exhaustive for those deletions on those 98 words. It says nothing about deletions of four or more symbols, about edits that are not deletions of one contiguous block, or about words outside the catalogue.

## Kind

Proof inside the stated family. It does not use the six-cycle fill lemma.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```

`verify.py` recomputes coverage from the catalogue. It does not read a results log.
