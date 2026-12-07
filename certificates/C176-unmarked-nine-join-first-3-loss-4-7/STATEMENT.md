# C176: An unmarked nine-join exclusion, first deficit 3 and loss 4–7

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, ten A-chains and exactly nine length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficit 3 with first-chain loss from 4 through 7.

The complete scoped path census gives 560 distinct normalized masks, each with 510 classes. A completion would require 42 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that for every mask the union of all ordinary rings meeting the path in at most one class misses at least one required class.

[C175](../C175-unmarked-nine-join-first-4-loss-0/STATEMENT.md) completes first deficit 4 and links C169–C174, covering all higher canonical first deficits in the nine-join branch. The pinned bank has no first-chain deficit 3 shapes at losses 0 or 1, and odd-deficit shapes of loss greater than 7 are excluded by the same bank construction. First deficit 3 with losses 2–3, first deficits 0–2, and other join counts are outside this certificate's scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
