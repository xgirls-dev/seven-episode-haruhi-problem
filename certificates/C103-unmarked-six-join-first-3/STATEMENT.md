# C103: An unmarked six-join exclusion, first deficit 3

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, seven A-chains and exactly six length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 3.

The complete scoped path census gives 21,144 distinct normalized masks, each with 420 classes. A completion would require 60 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that even the union of all rings touching the path in at most one class misses a required class for every mask.

[C102](../C102-unmarked-six-join-first-4-5/STATEMENT.md), [C101](../C101-unmarked-six-join-first-6-7/STATEMENT.md) and [C100](../C100-unmarked-six-join-first-8-12/STATEMENT.md) cover canonical first deficits 4–12 in this six-join branch. Smaller first deficits and deeper cases are outside this certificate. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
