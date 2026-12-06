# C127: An unmarked eight-join exclusion, first deficit 3

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 3.

The complete scoped path census gives 6,548 distinct normalized masks, each with 480 classes. A completion would require 48 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that for every mask the union of all ordinary rings meeting the path in at most one class misses at least one required class.

[C126](../C126-unmarked-eight-join-first-4-loss-0/STATEMENT.md) closes first deficit 4 with C122–C125. C119–C121 cover first deficits 5 through 12. First deficits 0 through 2 and other join counts are outside this certificate. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
