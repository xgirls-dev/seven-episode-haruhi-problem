# The single shortfall-12 chain cannot be an endpoint

Scope: weight 102, ten weight-four joins, 42 holes, 127 rows, and eleven link-free chains. The one chain with shortfall 12 is even; all ten others have shortfall zero. This excludes only an endpoint placement of the marked chain.

Reversing the word preserves the chain resources, circular-class disjointness, and join weights. It puts any endpoint occurrence at the end. Start by generating the normalized zero-shortfall templates from the pinned zero-link cap. Only holes 0, 2, and 4 are possible, and each has exactly one normalized template. Enumerate every ten-chain prefix with the exact joins, disjoint circular classes, and the existing interval caps. Its final boundary and the remaining holes and rows are then fixed.

The ten-chain prefix owns exactly its measured circular classes. The missing chain must cover the entire complement: the target uses 6 × 127 − 42 = 720 distinct classes. Start the last chain at every exact weight-four successor of the prefix. Walk its rows with exact weight-three joins and reject any class already owned either by the prefix or by an earlier row. The usual row caps hold on all intervals of this last chain.

The bit-mask and explicit-mark replays agree. They check 3,776 prefixes of ten chains, 3,520 of which meet the last-chain resource and suffix caps. The last-chain search visits 710,192 states per mode and finds no completion.

```sh
node research/dot/verify-residual17-w102-ten-link-e12-endpoint.js capD.txt capD_r.txt
```

Interior placements of the shortfall-12 chain remain open, as do the other zero-odd and two-odd quotas in this target. The unrestricted 5,901–5,905 range is unchanged.
