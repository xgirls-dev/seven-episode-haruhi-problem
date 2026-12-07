# C172: An unmarked nine-join exclusion, first deficit 4 and loss 4–9

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, ten A-chains and exactly nine length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 4 with first-chain loss from 4 through 9.

The complete scoped path census gives 452 distinct normalized masks, each with 510 classes. A completion would require 42 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that for every mask the union of all ordinary rings meeting the path in at most one class misses at least one required class.

[C168](../C168-unmarked-eight-join-corridors-06-four-flat-fifth-0-3/STATEMENT.md) closes the preceding eight-join family with C119–C167. [C169](../C169-unmarked-nine-join-first-8-12/STATEMENT.md) covers first deficits 8–12. [C170](../C170-unmarked-nine-join-first-6-7/STATEMENT.md) covers first deficits 6–7. [C171](../C171-unmarked-nine-join-first-5/STATEMENT.md) covers first deficit 5. First deficit 4 with loss 0–3, first deficits 0–3, and other join counts are outside this certificate's scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
