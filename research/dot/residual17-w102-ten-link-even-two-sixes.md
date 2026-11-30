# The even shortfall quota 6 + 6 is excluded

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows. All eleven chains have even holes. Two have shortfall six and nine have shortfall zero. This excludes one arithmetic partition within that branch, not a global candidate length.

## Complete split by endpoint resources

The input catalogue is generated twice (with and without local interval pruning). It has 3,717 even templates with shortfalls zero through six. Restricting it to shortfalls zero and six leaves 2,651 normalized root templates. Reversing the entire path permits putting the endpoint with smaller key `(holes, shortfall)` first. A zero-shortfall template has at most four holes; its largest key is `(4, 0)`.

* **First key at most (4, 0).** The root list has exactly ten such ordinals. The native verifier tests all ten, each with an exact histogram of nine zeros and two sixes. It checks suffix resources, every interval cap and every possible disjoint weight-four join. Its optional negative-result cache covers depths two and three only. The key retains the full occupied mask normalized at the current endpoint and the entire ordered hole and shortfall history. A common key preserves the resource counts and future cap checks, and continuation across the next weight-four join transfers by relabeling. Keys are exact, and a cutoff is never cached as a negative.
* **First key larger than (4, 0).** Both endpoints must have shortfall six, since the last key is no smaller than the first. The nine middle chains therefore all have shortfall zero. The compact run generator enumerates all 4,408 normalized nine-chain middle runs, independently in packed and literal modes, with identical output bytes. For each run, select feasible endpoint hole counts and enforce all caps crossing the boundaries. Each left template has 24 placements with exit suffix matching the middle entrance. Once a disjoint placement is fixed, the right template must use exactly the remaining classes. Normalize the middle exit and look up that whole mask among right entrances with the required overlap. No final exit condition is imposed. Reversal allows the restriction `h_left <= h_right`.

The [manifest](defect17-w102-ten-link-even-two-sixes-manifest.json) contains three matching negative low-root shards. The independent endpoint route checks 14,120 viable resource choices across the 4,408 runs. Both modes agree on 114,082,560 attempted left placements, 2,080 disjoint placements and no valid right endpoint. Together the two cases exclude the entire stated partition.

## Replay

```sh
node research/dot/verify-residual17-w102-ten-link-even-max6-input.js capD.txt capD_r.txt /tmp/haruhi-max6-grid.txt
node research/dot/verify-residual17-w102-ten-link-two-odd-max4-input.js capD.txt capD_r.txt /tmp/haruhi-grid.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e9-roles-build.cpp -o /tmp/haruhi-zero-build
/tmp/haruhi-zero-build /tmp/haruhi-grid.txt /tmp/haruhi-zero.bin bits 9 0 1
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-even-two-sixes-low-roots.cpp -o /tmp/haruhi-low
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-even-two-sixes-endpoints.cpp -o /tmp/haruhi-ends
node research/dot/verify-residual17-w102-ten-link-even-two-sixes-replay.js /tmp/haruhi-max6-grid.txt /tmp/haruhi-zero.bin /tmp/haruhi-low /tmp/haruhi-ends
```

Use `literal` rather than `bits` to independently generate the same middle-run input. Append `coverage-only` to check both digests, exact root scope and partition. The low-root verifier builds its phase table in memory, using roughly 1.4 GB at peak.
