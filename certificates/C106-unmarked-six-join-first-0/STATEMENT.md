# C106: An unmarked six-join exclusion, first deficit 0

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, seven A-chains and exactly six length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 0.

The complete scoped path census gives 478,282 distinct normalized masks, each with 420 classes. A completion would require 60 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that 14 masks pass the necessary union-of-eligible-rings test. Exact incidence-tree search rejects all of those survivors.

Together with C100 through [C105](../C105-unmarked-six-join-first-1/STATEMENT.md), this closes the stated six-join branch: reversal restricts the first deficit to at most 12, since both ends contribute to total deficit 24. Cases with more joins or other structural parameters are outside this certificate. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
