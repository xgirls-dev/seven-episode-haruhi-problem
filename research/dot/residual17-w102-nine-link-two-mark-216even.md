# The even 2 + 16 profile in the fixed nine-link branch is impossible

The fixed open, nonborrowed nine-link kernel with retained weight 102 and value 35 has ten chains, 48 holes and 128 rows. Its ten shortfalls (5 + 2h - r) sum to 18. This certificate considers shortfalls two and sixteen on two even-hole chains, with eight zero-shortfall, even-hole chains. This is complementary to the [odd-hole 2 + 16 exclusion](residual17-w102-nine-link-two-mark-216odd.md).

Defer the even shortfall-sixteen chain at every position. The pinned grid supplies exactly the three zero-shortfall templates and the 38 even shortfall-two templates. A normalized exterior run can contain at most one of the latter; both exterior runs together must contain exactly one. Their ordered hole and shortfall histories must satisfy each contiguous-row cap, including caps on intervals across the deferred position.

The [boundary quotient](residual17-w102-nine-link-two-mark-117.md) retains these ordered histories and class masks up to relabelings preserving the ordered boundary triple. The occupied set and arithmetic budgets of the deferred chain are therefore not changed up to the same permitted relabeling. The two exterior role generators agree on every byte before quotienting, and both quotient replays agree on every retained file. The remaining-mask search tries all actual weight-two row intervals and weight-three continuations in their permitted frames, with exact holes, rows, class ownership and right boundary. When the left is empty, normalize the deferred entry directly. When the right is empty, enforce no right boundary.

Both complete scans checked **1,745,036** arithmetic-compatible exterior pairs, **8,782,308,355** relative-label and right-empty tests, and **19,228,259** disjoint exterior alignments, with **16,286,754,869** logical DFS visits in the complement checks. Not one deferred chain fills its complement. All ten packaged portable replays match both native modes. This excludes just the even-hole 2 + 16 type; the unrestricted length interval is unchanged.

## Replay

Use the usual pinned D/RX tables:

```sh
p=research/dot
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt grid.txt
node "$p/verify-residual17-w102-nine-link-two-mark-216even-roles.js" grid.txt capD.txt capD_r.txt raw-bits bits
node "$p/verify-residual17-w102-nine-link-two-mark-216even-roles.js" grid.txt capD.txt capD_r.txt raw-literal literal
c++ -O3 -std=c++20 "$p/verify-residual17-w102-nine-link-two-mark-216even.cpp" -o check-216even
node "$p/verify-residual17-w102-nine-link-two-mark-216even.js" raw-bits raw-literal ./check-216even reduced
```

Append a position from 0 to 9 for a single split. Distinct splits write separate files.
