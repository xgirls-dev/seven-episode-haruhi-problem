# C189: An unmarked nine-join exclusion, first deficit 0 and loss 2

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, ten A-chains and exactly nine length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 0 with first-chain loss 2.

The complete scoped path census gives 4,874 distinct normalized masks, each with 510 classes. A completion would require 42 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that for every mask the union of all ordinary rings meeting the path in at most one class misses at least one required class.

[C186](../C186-unmarked-nine-join-first-1-loss-2-3/STATEMENT.md) completes first deficit 1 and links the preceding exclusions. [C187](../C187-unmarked-nine-join-first-0-loss-4/STATEMENT.md) covers loss 4 and verifies that the bank has no first deficit 0 shapes above loss 4. [C188](../C188-unmarked-nine-join-first-0-loss-3/STATEMENT.md) covers loss 3. First deficit 0 with losses 0–1 and other join counts are outside this certificate's scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
