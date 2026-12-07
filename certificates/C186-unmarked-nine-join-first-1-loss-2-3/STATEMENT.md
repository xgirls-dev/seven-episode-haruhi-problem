# C186: An unmarked nine-join exclusion, first deficit 1 and loss 2–3

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, ten A-chains and exactly nine length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 1 with first-chain loss 2 or 3.

The complete scoped path census gives 12,010 distinct normalized masks, each with 510 classes. A completion would require 42 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that for every mask the union of all ordinary rings meeting the path in at most one class misses at least one required class.

[C184](../C184-unmarked-nine-join-first-2-loss-0-corridors-6-7/STATEMENT.md) completes first deficit 2 and links the preceding exclusions. For first deficit 1, the pinned bank has no shapes at losses 0–1; odd-deficit losses above 7 are excluded by the bank construction. [C185](../C185-unmarked-nine-join-first-1-loss-4-7/STATEMENT.md) covers losses 4–7. Together C185 and C186 close first deficit 1 in this branch. First deficit 0 and other join counts are outside this certificate's scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
