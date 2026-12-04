# First-interior (6,40) exclusion

This closes the (light holes, heavy holes) pair (6,40) when the heavy chain is in position 1 (zero-based), or in the mirror position by reversal. It applies only to the cost-137 W102/V35, H48/R128, nine-link open nonborrowed slice with even marked shortfalls 3+15 and eight saturated chains. See the [first-interior reduction](residual17-w102-315-first-interior.md). It does not change the unrestricted 5,901–5,905 interval.

| Stage | Count |
|---|---:|
| Arithmetic profiles | 40 |
| Normalized right exterior leaves | 1,920 |
| Relative placements checked for overlap | 9,676,800 |
| Legal exterior placements, after overlap rejection | 418,560 |
| Distinct occupied-mask and exact-left-exit signatures | 13,080 |
| Joint mask-and-boundary equivalence classes | 3,270 |
| Excluded by two-sided phase reachability | 2,620 classes / 335,360 placements |
| Excluded by exact row-and-seam certificates | 650 classes / 83,200 placements |

The right entrance is normalized by alphabet relabeling. The 24 relabelings that preserve its allowed roots act on the occupied mask and left boundary together. The collector compares a literal geometry census with the incidence implementation, including multiplicities. The reachability pass rejects any state with an unoccupied class missing from the intersection of what is reachable from an allowed root and what can still reach an allowed terminal.

For the remaining states the middle chain must cover 380 unoccupied classes in 70 rows. Let $\lambda_c$ charge a class; let $A_q$ and $B_e$ be allowances at the start and end phases of a row in reverse traversal. The verifier checks:
- Each possible row has $\sum_{c\text{ on row}}\lambda_c+A_q+B_e\le P$.
- Each legal inter-row seam from $e$ to $q$ has $B_e+A_q\ge0$.
- The first-row allowance is at least $s$ at every allowed root, and the last-row allowance at least $t$ at every allowed terminal.
- The strict inequality $\sum_c\lambda_c+s+t>70P$ holds.

A valid chain visits each unoccupied class exactly once in this slice. Adding the row inequalities and using the seam and boundary inequalities requires $\sum_c\lambda_c+s+t\le70P$, a contradiction. The optimizer proposes numbers only; the exact verifier reconstructs the graph and checks integer inequalities. Each of the 650 certificates was replayed without the optimizer after reconstructing its phase potentials from compact weights. Removing one required certificate and corrupting one terminal allowance both caused rejection.

## Regenerate and check

These files publish the source used to generate and check the result, not the precomputed weight archive. Run with Node and Python with NumPy/SciPy. From the repository root, set `root` before changing into a scratch directory:

```sh
set -e
root="$PWD/research/dot"
p="$root/residual17-w102-315-interior-6-40"
cd "$(mktemp -d)"
node "$p-collect.cjs" "$root/residual17-w102-nine-link-315-even-2-42-capD.txt" 6 40 12000000
node "$p-reach.cjs" pilot.json
sha256sum pilot.json reach.json
node -e 'require("fs").writeFileSync("input.json",JSON.stringify(require("./reach.json").open))'
node "$p-verify.cjs" flow input.json
: > results.ndjson
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python "$p-solve.py" flow.json results.ndjson
cp "$p-ndjson.cjs" ./ndjson.cjs
node ndjson.cjs
node "$p-verify.cjs" replay input.json results-f.json checked.json
node -e 'const a=require("node:assert/strict"),x=require("./checked.json");a.equal(x.c.length,650);a.equal(x.todo.length,0);a.equal(x.weak.length,0);a.equal(x.c.reduce((s,r)=>s+r.count,0),83200)'
```

The first two expected SHA-256 values are `12f8a0e5dcf65b0f76e3221b4b5e78201d01e3f53a2656bdebef66ac13cae100` and `055ef328c7767657ef93edffe8c0dd91a03cd53f69fc9f9e8198fc0726bd1066`. The calculations originally ran in bounded batches to keep memory and run time manageable; the `reach.json` open array can also be partitioned into disjoint batches. Any weak or untested state is not an exclusion.
