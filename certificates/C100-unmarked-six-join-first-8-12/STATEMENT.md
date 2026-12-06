# C100: An unmarked six-join exclusion, first deficit 8–12

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, seven A-chains and exactly six length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficits 8 through 12, inclusive.

The complete scoped path census gives 5,880 distinct normalized masks, each with 420 classes. A completion would require 60 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that even the union of all rings touching the path in at most one class misses a required class for every mask.

The [five-join family](../C099-unmarked-five-join-first-0/STATEMENT.md) is already excluded in this scope. Other six-join cases and all deeper cases are outside this certificate. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
