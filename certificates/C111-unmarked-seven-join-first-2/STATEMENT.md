# C111: An unmarked seven-join exclusion, first deficit 2

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, eight A-chains and exactly seven length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 2.

The complete scoped path census gives 125,980 distinct normalized masks, each with 450 classes. A completion would require 54 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that 29 masks pass the necessary union-of-eligible-rings test. Exact incidence-tree search rejects all survivors.

[C110](../C110-unmarked-seven-join-first-3/STATEMENT.md) and C107–C109 cover canonical first deficits 3 through 12. Here first-chain deficits 0 and 1 and other join counts are outside scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
