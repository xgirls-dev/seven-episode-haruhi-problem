# C182: An unmarked nine-join exclusion, first deficit 2, loss 0 and corridors 0–3

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, ten A-chains and exactly nine length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 2 with first-chain loss 0 and normalized first-corridor indices 0 through 3 (zero-based indices in the pinned enumerator). The only deficit-2 loss-0 starting shape is `555535555`. The corridor filter applies only to the first join.

The complete scoped path census gives 11,801 distinct normalized masks, each with 510 classes. A completion would require 42 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that for every mask the union of all ordinary rings meeting the path in at most one class misses at least one required class.

[C181](../C181-unmarked-nine-join-first-2-loss-1-55553555/STATEMENT.md) completes loss 1 and links the other exclusions at canonical first deficit 2. At first deficit 2, loss 0 with first corridors 4–7 remains open. First deficits 0–1 and other join counts are outside this certificate's scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
