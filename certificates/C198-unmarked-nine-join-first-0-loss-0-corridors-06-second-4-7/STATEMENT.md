# C198: An unmarked nine-join exclusion, zero start and second deficit 4–7

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, ten A-chains and exactly nine length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers canonical first-chain deficit and loss 0, normalized first corridors 0 and 6, and second-chain deficit from 4 through 7.

Enumerating corridor 0 gives 19,718 distinct normalized masks of 510 classes. A completion requires 42 ordinary rings. Native and independent integer-bitset checks agree that rings meeting each path in at most one class cannot cover all required classes.

As in [C147](../C147-unmarked-eight-join-first-0-loss-0-corridors-06-second-8-24/STATEMENT.md), the verifier checks the label swap 5 ↔ 6 in zero-based labels. This preserves the first chain’s class set, exchanges the two ordered corridor targets, and maps the ordinary-ring catalogue to itself. Applying the swap to every subsequent permutation preserves overlaps, join count, deficits and losses, and disjointness from the first chain’s class set. Thus it transfers the exclusion to corridor 6 without transferring any eight-join census to this nine-join case.

[C196](../C196-unmarked-nine-join-first-0-loss-0-corridors-1-7/STATEMENT.md) links the exclusions of all other first corridors at a zero start. [C197](../C197-unmarked-nine-join-first-0-loss-0-corridors-06-second-8-24/STATEMENT.md) covers second deficits 8–24. Second-chain deficits 0–3 for corridors 0 and 6 remain open. Other join counts are outside this certificate's scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
