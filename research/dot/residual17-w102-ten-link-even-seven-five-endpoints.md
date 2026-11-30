# Both marked endpoints of the even 7 + 5 quota are excluded

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows. All chains have even hole counts. The only positive shortfalls are seven and five. This certificate is only for placements with both marked chains at the two ends.

Reverse the entire candidate if necessary to put the shortfall-seven chain first. The nine middle chains have shortfall zero. Independently enumerate the normalized middle runs in both ownership modes, and verify their identical packed input. There are 4,408 middle runs. The local grid independently regenerates 3 zero-shortfall, 709 shortfall-five and 9,054 shortfall-seven templates using both local catalogue methods.

For each middle run, choose the endpoint hole counts to sum to the remaining budget, and check all interval caps. Each left template has 24 relabelings with the prescribed three-symbol suffix, matching the first middle permutation. Once the left template fits without overlap, the right template's class mask is exactly the complement of the middle and left. Normalize the middle exit and check that complement against the complete set of shortfall-five masks with compatible entrance. The right exit is unrestricted. The class masks are compared in full.

The two ownership modes agree on 30,352 feasible resource choices, 369,498,048 left-placement trials and 1,360 disjoint left placements. None has a compatible right endpoint.

This also has an endpoint-order interpretation: by reversal put the smaller endpoint first in (holes, shortfall) order. A zero-shortfall chain has at most four holes. If that smaller endpoint exceeds (4, 0), both endpoints are marked, so this certificate applies. The remaining direct root region has nineteen local templates with keys at most (4, 0); these are not covered by this endpoint certificate.

## Replay

```sh
node research/dot/verify-residual17-w102-ten-link-two-odd-max4-input.js capD.txt capD_r.txt /tmp/haruhi-grid.txt
node research/dot/verify-residual17-w102-ten-link-even-seven-five-input.js capD.txt capD_r.txt /tmp/haruhi-seven-five.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e9-roles-build.cpp -o /tmp/haruhi-run-builder
/tmp/haruhi-run-builder /tmp/haruhi-grid.txt /tmp/haruhi-zero-nine.bin bits 9 0 1
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-even-seven-five-endpoints.cpp -o /tmp/haruhi-endpoints
node research/dot/verify-residual17-w102-ten-link-even-seven-five-endpoints.js /tmp/haruhi-seven-five.txt /tmp/haruhi-zero-nine.bin /tmp/haruhi-endpoints
```

Substitute `literal` for `bits` when building the middle-run input to verify the same digest with explicit class marks. This is an endpoint exclusion, not a complete quota or length exclusion.
