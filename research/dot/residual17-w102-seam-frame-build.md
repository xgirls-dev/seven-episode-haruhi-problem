# Factor the placement bank by seam frame

An ordered weight-four seam fixes the first three entry symbols of the next chain. For each exit permutation (e), let (f_e) be the lexicographically first allowed entry: those three fixed symbols followed by the four remaining symbols in increasing order. The 24 legal entries at that seam are (f_e g), where (g) ranges over permutations fixing the first three positions. This holds in the original placement order, not merely as a set. The builder checks that identity for each of the 5,040 possible exit phases and all 24 choices.

Let (Q) be the occupied circular classes of the old run and (M) be those of the normalized appended chain. The exact disjointness test ((f_e^{-1}Q)cap(g M)=arnothing) is equivalent to (Qcap(f_e g M)=arnothing). The row and typed-budget checks do not change. In place of precomputing 5,040 occupied-class masks per template, the program caches just 24 and maps the newly appended classes back only after an accepted placement. The first chain remains normalized. Since the accepted choices are traversed in the same order, the first representative of each compressed role also remains the same.

An optional AVX2 mode groups up to 256 consecutive candidates with the same chain resource shape. For each circular class, its incidence mask marks exactly the candidates occupying that class. Clearing the union of the incidence masks of the already occupied classes produces exactly the disjoint candidates. Traversal of the remaining bits in increasing order gives the same template and placement order. Non-AVX2 x86 uses the normalized packed test. Neither optimization determines whether surviving roles complete a kernel.

## Checked control

Fixed W102, profile -116, split 1, normalized grid SHA-256 `e024205c6b0946b0420afad03295db4b40cac180b3e715102512aa9d40c4b2a2`. The baseline packed, normalized packed, literal, and normalized incidence modes give the same coarse role bytes, SHA-256 `f8ef27b4af09bfe6257bff0c53f172ddc12037ef00446a6745687884f540b9e8`. The counts are 151 raw left roles, 151 unique left roles, 3,626,496 raw right roles and 295,634 unique right roles. This is a builder-equivalence check; the [separate profile certificate](residual17-w102-ten-link-two-odd-35-even31.md) checks exact geometric completion.

One serial run on a single x86 host measured packed 123.46 s and 254,248 KiB peak RSS, normalized packed 94.23 s and 183,952 KiB, literal 186.49 s and 183,492 KiB, and normalized AVX2 79.58 s and 184,324 KiB. These are local measurements, not a claim about all splits or hardware.

Replay from the repository root with Node.js and an x86 C++20 compiler:

```sh
set -eu
p=research/dot
w=$(mktemp -d)
node "$p/verify-residual17-w102-ten-link-two-odd-five-input.js" capD.txt capD_r.txt "$w/chains.txt"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-seam-frame-build.cpp" -o "$w/build"
node "$p/verify-residual17-w102-seam-frame.js" "$w/chains.txt" "$w/roles" "$w/build"
```

The original pinned role builder and length bounds are unchanged.
