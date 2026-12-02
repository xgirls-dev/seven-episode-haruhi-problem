# Only external root phases matter for ordinary complements

This strengthens the [forced-parent test](defect17-ordinary-forest.md) at cost 137 and retained weights 96 through 102. The test still relaxes the already-retained attachment geometry.

## Internal parents impose no phase test

An ordinary attachment whose slot starts with x owns entries ending with x. If one of those entries is the parent of another ordinary attachment with slot starting with y, then x and y are different. Indeed the two insertion fibers meet in the parent class. Fibers for a fixed symbol are disjoint or identical; identical fibers cannot contain two disjoint five-class supports. The forbidden physical parent entry is the one-step left rotation of the child's slot, which ends in y. The actual parent ends in x, so they are unequal.

Thus a disjoint support partition passes the promoted-root test exactly when its parent graph is a forest with each external slot present at a legal retained phase. Internal parent phases cannot disqualify it. This applies to all ordinary complement sizes in the stated range, not only to the two-attachment case.

## At W100 there is at most one rootable support partition

For ten missing classes, take any partition into two supports and let F and G be their insertion fibers. A third fiber meets F and G in at most two classes each, so it cannot supply five missing classes. If F and G are disjoint, both supports are forced. If they intersect in one class, either that class is absent and both supports omit it, or one support must cover it and the other must omit it; the five classes on the fiber that covers it force which is which. If they intersect in two classes, both supports must omit different shared classes to be disjoint. Either split makes each attachment's slot owned by the other, a cycle. Thus a success has the unique support partition and just one or two explicit external slot tests. The five-missing-class W101 case also has a unique support whenever any exists.

Normalize the first slot to `0123456`; exhaustive enumeration of the second finds 4,900 disjoint supports. Their external-root shapes are 4,854 distinct-root pairs, 4 shared-root-class pairs, 40 parent-and-child pairs, and 2 cycles. These are counts in a normalized attachment experiment, not exclusions of real kernels.

```sh
python3 -S research/dot/verify-defect17-two-ordinary.py
```

The replay enumerates both-support fits and checks uniqueness or the two cyclic alternatives, verifies the internal phase comparison, and checks both legal and forbidden external phases against the prior forest implementation on a deterministic slice. It does not change the unrestricted 5,901 to 5,905 interval.
