# Two ways to spell a 51-class completion

The [same-weight separation](residual15-mask.md) gives at most one
labeled candidate for each of the suffix-alone and suffix-plus-ordinary
choices. Those choices are not jointly unique at retained weight 87
and value 39. There are exactly **two** ambiguous patterns up to
relabeling. Both can be handled by trying the longer suffix first.

## Cross-weight check

For a 51-class missing mask, the choices are a weight-15 suffix
(51 classes, cost 11) or a weight-14 suffix (46 classes, cost 10) and
a weight-1 ordinary attachment (five classes, cost 1). Normalize
the first entry of the longer suffix to 0123456. For each of the
three long templates, test containment of all 10,080 relabelings
of the two short templates. The replay finds exactly two containments.
In each, the five remaining classes form an ordinary attachment.

Numbering the original six templates from 1 in catalogue order:

| Long template | Short template | Short symbol relabeling | Common legal predecessor phases |
|---|---|---|---:|
| 4 | 3 | 0123546 | 103 |
| 5 | 1 | 0123456 | 87 |

For each ambiguity the replay verifies two further properties:

1. The **entry permutations**, not just class masks, of the long
   suffix equal the set of entries in the short suffix and the
   ordinary component together.
2. The sets of retained terminal entries (outside the 51 classes)
   with an exact weight-5 seam are identical for the two suffixes.

The removed ordinary component hangs from a class outside all 51
classes. In any valid completion using the short form, substitute
the long suffix, leave the retained kernel untouched, and free the
ordinary component's slot. Any other attachments to the former
ordinary component now hang from the kernel. Their block entry
phases and slots are unchanged by property 1, and redirecting them
to the kernel root does not produce a cycle. Property 2 keeps the
incoming seam legal. Equal cost and class coverage therefore let
us discard the short form in the two ambiguous cases.

## Concrete lookup

The ordinary attachment consists of five entries in one row. Its
only normalized form is indexed by all 5,040 slot relabelings.
Their exact five-class masks are distinct, so a remainder of size
five determines the candidate ordinary slot and phase. The indexed
filter first buckets suffix placements by weight, loss and the
first two symbols, which must match the last two symbols of the
retained block exit. It tests the full exact seam after the mask
comparison and, for an ordinary remainder, tests the parent phase
and any supplied previously occupied slots.

This is a filter for specified retained entries. It does not
generate those entries or rule out a complete length.

```sh
g++ -std=c++17 -O3 verify-residual15.cc -o residual15
python3 -S index-residual15-tail.py ./residual15
```
