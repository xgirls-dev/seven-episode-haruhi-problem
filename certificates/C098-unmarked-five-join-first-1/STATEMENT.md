# C098: An unmarked five-join exclusion, first deficit 1

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, six A-chains and exactly five length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 1.

The complete scoped path census gives 32,240 distinct normalized masks, each with 390 classes. A completion would require 66 six-class ordinary rings. Native and independent integer-bitset checks agree: eight masks survive the relaxed union of all eligible rings. The exact incidence-tree search rejects all eight in 18 nodes total, at most three for a single mask. It assigns each selected ring a pivot toward the path and checks that the remaining classes are covered exactly once, rejecting cycles by component tracking.

The neighboring first deficit 2 is covered by [C097](../C097-unmarked-five-join-first-2/STATEMENT.md). This check does not cover first deficit zero, deeper cases, or the unrestricted lower bound.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue, masks, and exact-cover inputs. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
