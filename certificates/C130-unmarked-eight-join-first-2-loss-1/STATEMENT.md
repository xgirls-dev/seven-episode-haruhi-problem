# C130: An unmarked eight-join exclusion, first deficit 2, first loss 1

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 2 and first-chain loss 1.

The complete scoped path census gives 18,802 distinct normalized masks, each with 480 classes. A completion would require 48 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that for every mask the union of all ordinary rings meeting the path in at most one class misses at least one required class.

[C127](../C127-unmarked-eight-join-first-3/STATEMENT.md) and C119–C126 cover first deficits 3 through 12. [C128](../C128-unmarked-eight-join-first-2-loss-3-8/STATEMENT.md) covers first losses 3 through 8. [C129](../C129-unmarked-eight-join-first-2-loss-2/STATEMENT.md) covers first loss 2. First deficit 2 with first loss 0, smaller first deficits, and other join counts are outside this certificate. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
