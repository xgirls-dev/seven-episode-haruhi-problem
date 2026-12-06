# C124: An unmarked eight-join exclusion, first deficit 4, first loss 2

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 4 and first-chain loss 2.

The complete scoped path census gives 4,435 distinct normalized masks, each with 480 classes. A completion would require 48 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that for every mask the union of all ordinary rings meeting the path in at most one class misses at least one required class.

[C122](../C122-unmarked-eight-join-first-4-loss-4-9/STATEMENT.md) covers first losses 4–9 at first deficit 4. C119–C121 cover first deficits 5 through 12. [C123](../C123-unmarked-eight-join-first-4-loss-3/STATEMENT.md) covers first loss 3. First deficit 4 with first loss 0 or 1, smaller first deficits, and other join counts are outside this certificate. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
