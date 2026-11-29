# Subset-rank covering certificates on three hard controls

The [shared-pair test](ring-cover-certificates.md) failed on three previously excluded zero-rotor roots from the deficit-23 search. Replacing pair constraints with larger vertex groups yields two exact certificates. One root remains unresolved by this relaxation at the stated round limit. These are completion controls for ordinary rings with zero cycle allowance, not newly excluded defect-17 configurations or a new lower bound.

For a nonempty set \(Q\) of quotient vertices write \(r_Q(A)=\max(0,|A\cap Q|-1)\) for a candidate ring. A forest obeys \(\sum_{A\text{ selected}} r_Q(A)\le |Q|-1\), by restricting the incidence forest to \(Q\) and its incident ring vertices. Suppose all vertices must be covered and the number of rings is exactly \(k\). A certificate gives nonnegative integer vertex weights \(y\), subset weights \(z_Q\), and a positive integer \(d\). It checks on every eligible ring \(A\) that
\[
 \sum_{v\in A} y_v-\sum_Q z_Qr_Q(A)\le d .
\]
Summing selected inequalities and using coverage and the rank constraints gives \(\sum_v y_v-\sum_Q z_Q(|Q|-1)\le dk\). A strict violation excludes the completion.

For a proposed fractional ring selection \(x\), the rank violation less one equals
\[
 \sum_{v\in Q}\big(\textstyle\sum_{A\ni v}x_A-1\big)
     -\sum_{A:A\cap Q\ne\varnothing} x_A .
\]
This is a maximum-closure problem: selecting a vertex forces all its incident ring nodes, whose costs are \(x_A\). Anchor a vertex to exclude the empty set, and use a minimum cut to propose the group \(Q\). Repeating the anchor over vertices searches for useful violated rows. Flow rounding, tolerances, and the iteration limit can miss cuts; none is used to assert completeness. Floating-point optimization only proposes the integer certificate, which is checked separately against the full eligible ring catalogue.

Results from the 12-round run:
- Hard negative roots 2 and 3 (in fixture order) are certified. Their respective exact ring quotas are 96 and 91; each proof uses a subset larger than 100 vertices. Hard negative root 1 remains open under this screen.
- None of the six known-completable positive controls was rejected.
- Both stored certificates pass a solver-free integer replay.

From the repository root, run `python3 -S research/dot/verify-ring-subset-rank.py --check research/dot/ring-subset-rank-certificates.json` (Node provides the existing ring catalogue). To reproduce discovery, omit the check argument and use Python with SciPy. The method is a post-assembly filter; the test does not justify putting a numerical optimization at every search node. Applying it at the global 5,902 frontier still requires the correct complement geometry and allowance for exceptional pieces.
