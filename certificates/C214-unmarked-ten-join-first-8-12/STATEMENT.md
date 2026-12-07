# C214: An unmarked ten-join exclusion, first deficits 8–12

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, eleven A-chains and exactly ten length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers only canonical first-chain deficits 8 through 12.

Every chain in this slice has deficit at most 16: at least one of the two distinct endpoint chains is elsewhere and contributes at least 8 of the total 24. Each chain has loss at most 9 by nonnegativity and the total path loss of 9, independent of the number of joins. Thus a direct normalized census through deficit 16 and loss 9 suffices. The verifier checks that each odd-deficit bank entry has loss at least two, the prerequisite for the enumerator’s odd-residual pruning.

The complete scoped path census gives two distinct normalized masks, each with 540 classes. A completion would require 36 six-class ordinary rings in the zero-slack incidence tree. Native and independent integer-bitset checks agree that for every mask the union of all ordinary rings meeting the path in at most one class misses at least one required class.

[C213](../C213-unmarked-nine-join-corridors-06-three-flat/STATEMENT.md) closes the preceding nine-join family with C169–C212. Here first-chain deficits 0 through 7 and other join counts are outside scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
