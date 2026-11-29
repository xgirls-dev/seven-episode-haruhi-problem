# Covering certificates with prescribed exceptional rotor pieces

This is the first extension of the [subset-rank certificate](ring-subset-rank-test.md) to real exceptional pieces from the corridor catalogue. It concerns a fixed root, exact quotas of ordinary rings and A-only rotors, and a connected zero-cycle incidence completion. It is not a complete catalogue for the 5,902 target.

An ordinary ring contributes six incidences and a rotor contributes 30. After contracting the root, let \(n\) be the number of vertices and \(K\) the required rotor count. A tree completion must use exactly \(J=(n-1-29K)/5\) ordinary rings. An object hitting the same quotient vertex twice creates a cycle, so it is ineligible. Enumerate the remaining rings and rotors from the existing literal catalogue.

A certificate assigns nonnegative integer coverage weights \(y_v\), nonnegative integer subset-rank weights \(z_Q\), and signed integer prices \(\beta_t\) for the two types. Check that each eligible object \(A\) of type \(t\) obeys
\[
 \sum_{v\in A} y_v-\sum_Q z_Q\max(0,|A\cap Q|-1)\le\beta_t .
\]
If the objects cover every vertex and form a tree, summation gives
\[
 \sum_v y_v-\sum_Q z_Q(|Q|-1)
 \le J\beta_{\rm ordinary}+ K\beta_{\rm rotor}.
\]
A strict reverse inequality certifies impossibility. Prices may be signed because both quotas are exact. Numerical optimization only proposes weights; the checker rechecks each object and the final strict inequality in integers.

For a future extension with a cycle-rank allowance \(\ell\), retain repeated incidences rather than discarding them, compute intersection sizes with multiplicity, and use \(|Q|-1+\ell\) as each subset rank cap. The cap follows because restricting the incidence multigraph cannot increase its cycle rank. This relaxation works for arbitrary known piece types if their allowed placements, quotas or costs, and residual cycle allowance are justified. The supplied code verifies only the exact-quota, zero-cycle setting above.

## Controls and replay

The ten negatives comprise seven one-rotor masks from the higher-excess deficit-four and deficit-eight replays and three two-rotor masks from the deficit-20 replay. Their ordinary-and-rotor completions were independently rejected by the existing exact ring solver. All ten now have covering certificates: eight need only coverage and the quotas, and two also use shared-pair rank. No larger subset was needed on these controls. All four constructed feasible cases remain unrejected, with one or two rotors and several ordinary rings.

From the repository root, run `python3 -S research/dot/verify-rotor-cover.py --check research/dot/rotor-cover-certificates.json` with Node available to reconstruct the existing catalogue. To reproduce proposal generation, use Python with SciPy and pass `--out certs.json` instead. The next obstacle for the global bound is not this verification step: it is describing which non-ring, non-rotor pieces and overlap budgets a residual defect-17 configuration may actually use.
