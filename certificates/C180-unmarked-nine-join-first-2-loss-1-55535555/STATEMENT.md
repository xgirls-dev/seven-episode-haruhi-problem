# C180: An unmarked nine-join exclusion, first deficit 2, loss 1 and word 55535555

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, ten A-chains and exactly nine length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 2 with first-chain loss 1 and the bank step word `55535555`.

The complete scoped path census gives 5,348 distinct normalized masks, each with 510 classes. A completion would require 42 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that for every mask the union of all ordinary rings meeting the path in at most one class misses at least one required class.

[C177](../C177-unmarked-nine-join-first-3-loss-2-3/STATEMENT.md) completes first deficit 3 and links the preceding exclusions of higher canonical first deficits in this nine-join branch. [C178](../C178-unmarked-nine-join-first-2-loss-4-9/STATEMENT.md) covers losses 4–9. [C179](../C179-unmarked-nine-join-first-2-loss-2-3/STATEMENT.md) covers losses 2–3. At first deficit 2, loss 0 and the other loss-1 step word `55553555` remain open. First deficits 0–1 and other join counts are outside this certificate's scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
