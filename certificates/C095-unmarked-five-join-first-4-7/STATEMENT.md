# C095: An unmarked five-join exclusion, first deficit 4–7

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, six A-chains and exactly five length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficits 4 through 7, inclusive.

The complete scoped path census gives 161,699 distinct normalized masks, each with 390 classes. A completion would require 66 six-class ordinary rings. Native and independent integer-bitset checks agree: 59 masks survive the relaxed union of all eligible rings. The exact incidence-tree search rejects all 59 masks in 209 nodes total, at most nine for a single mask. It assigns each selected ring one pivot toward the path and checks that the remaining classes are covered exactly once, rejecting cycles by component tracking.

The neighboring 8–12 slice is covered by [C094](../C094-unmarked-five-join-first-8-12/STATEMENT.md). This check does not cover smaller first deficits, deeper cases, or the unrestricted lower bound.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue, masks, and exact-cover inputs. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
