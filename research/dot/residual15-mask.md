# Exact masks identify the omitted dear suffix

This is a follow-up to the [residual-weight classification](residual15.md)
and the [boundary check](residual15-join.md). In the dear branch with
zero retained excess, the omitted dear part is a kernel suffix, with
at most one ordinary attachment omitted as well. The exact complement
of the retained classes determines at most one labeled suffix **for each of the two choices** (suffix alone,
or suffix plus ordinary attachment). Those two choices can coincide
on the same complement at W=87 and V=39; see the
[cross-weight certificate](residual15-tail-index.md).

## Certificate

For each of the six normalized chains, enumerate the 5,040 symbol
relabelings. Encode its physical rotation classes as an exact 720-bit
set, by rotating each permutation to put 0 first. The sets for all
30,240 placements are distinct. Thus when a suffix alone fills the
complement, the mask fixes both its template and the relabeling, which
also fixes its entry phase.

When a weight-14 suffix is accompanied by an ordinary weight-1
attachment, the attachment owns five classes, disjoint from the
suffix. Given the retained weight and value, the suffix has a fixed
size: either 46 or 52 classes. If two distinct suffix masks F and G
of that size both fit the complement, every class in G outside F
would have to fall among the five attachment classes. In particular,
the one-sided set difference could not exceed five.

The replay compares each normalized weight-14 mask with all labeled
masks of the same size other than itself. The minimum differences
for the two 46-class templates are both six; for the 52-class
template the minimum is sixteen. These comparisons suffice by
simultaneously relabeling both masks to normalize the first, which
preserves set differences. Hence there can be no two suffixes
in the same complement in the optional-attachment branch either.
This separation is specific to weight 14 and is not asserted for
the weight-15 templates.

A matching suffix must still pass the exact incoming weight-5 seam
test. If needed, check the five remaining classes for an attachment
at an eligible parent phase and slot. The certificate does not
construct or exclude any full retained geometry and does not change
the global lower bound.

```sh
g++ -std=c++17 -O3 verify-residual15.cc -o residual15
python3 -S verify-residual15-mask.py ./residual15
```
