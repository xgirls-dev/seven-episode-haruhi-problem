# Four more endpoint pairs excluded in the W102 nine-link 3+15 slice

This certificate excludes only four supported pairs of hole counts in the fixed cost-137, W102/V35, H48/R128, one-open-nonborrowed, nine-link branch with even shortfalls 3+15 and eight saturated chains. The heavy chain is at an endpoint, normalized to the first end by reversal. The interior positions and other typed cases are not addressed. The overall 5,901–5,905 interval is unchanged.

| Hole pair | Legal exteriors | Raw masks | Normalized masks | Reachability | Boundary dual | Phase-flow dual |
|---|---:|---:|---:|---:|---:|---:|
| (2,32) | 336 | 41 | 32 | 3 | 29 | 0 |
| (4,36) | 4,640 | 295 | 196 | 18 | 171 | 7 |
| (6,38) | 4,480 | 117 | 62 | 17 | 31 | 14 |
| (6,40) | 1,280 | 20 | 10 | 5 | 2 | 3 |

These take this endpoint slice from 23 to 27 of its 38 supported pairs excluded. There are 11 supported endpoint pairs left, and none of the four heavy-interior positions is excluded by these certificates.

The replay enumerates both literal and bitmask geometries and requires agreement on every mask and multiplicity. The 24 relabelings stabilizing the normalized seam prefix preserve legality and reachability; the checker recomputes the resulting orbits. An omitted class unreachable from the seam rules out the mask. The boundary test bounds the allowed row price with endpoint penalties; the stronger phase-flow test attaches potentials to row start and end phases, so the actual successive phases on the reverse chain constrain the sum. A strictly larger integer weight than the corresponding scaled row budget certifies impossibility. Numerical optimizer statuses are not evidence. The gzip payload is checksum-verified before parsing, followed by exact checks on every orbit, including a deliberately invalid terminal potential as a rejection control.

Run from the repository root with Node.js:

```sh
node research/dot/verify-residual17-w102-nine-link-315-even-36-40.js /path/to/capD.txt
```

The external Halfar cap table is pinned in the verifier by Git blob hash, as are the repository's sequence-cap and shortfall-budget inputs. Neither an optimizer nor network access is needed at replay time.
