# A twelve-hole cover whose holes are not full rows

The [ordinary-row hole lattice](ordinary-row-hole-lattice.md) forces every six-hole multiset of a complete ordinary-row cover to be one full insertion line. This does not extend to a rule that all holes can be grouped into full lines. There are actual ordinary-row covers with twelve distinct holes and **no full line contained among their holes**. This is a statement about ownership covers, not about the existence of a playlist stitching together these rows.

Fix a full line (L), consisting of the six ways to insert the missing symbol (a) into one oriented circle on the other symbols. Two distinct lines cannot share more than two classes. For lines with different missing symbols (a,b), delete both from a class in the intersection. The common oriented five-symbol circle and the respective insertion gaps are then fixed. Distinct gaps give at most one class. In the same gap there are two possible relative orders of (a,b), and they give consecutive insertion positions on both lines. Two lines with the same missing symbol are disjoint. Conversely, each consecutive pair of (L) belongs to one exactly determined second line: the one deleting the symbol that (a) crosses between the two positions.

Choose one of the two perfect matchings of adjacent positions around (L), and let (A,B,C) be the three second lines for those pairs. The multiset
[
 A+B+C-L
]
is nonnegative, since the three pairs partition (L). In the full cover by the 120 lines missing (a), replace (L) by those three two-class rows, each in its own line (A,B,C). Each two-class row is a contiguous run in its insertion order. The 119 unchanged full rows and the three two-class rows cover every class exactly once. The omitted slots are exactly (A+B+C-L).

This exhausts the nontrivial nonnegative expressions of the form “three full lines, minus one”: if none of the three lines equals (L), their intersections with (L) must each have size two and partition (L). Hence they form one of these two perfect matchings. Cases where one of the positive terms equals (L) are the trivial sums of two lines.

The verifier checks both matchings on all 840 lines. There are **1,680 distinct hole multisets**, all with twelve distinct classes, none containing a full line. It independently checks contiguity and ownership in all 1,680 constructed covers. The intersection census counts 20,160 ordered distinct line pairs meeting once and 5,040 meeting twice.

Each of these hole multisets is indecomposable as a sum of two nonzero nonnegative elements of the integer hole lattice. Each summand would have total mass divisible by six, so both would have mass six, and the minimum-support theorem would force both to be lines. This contradicts the absence of even one full line in the support. The check does not classify all nonnegative mass-twelve elements, only the stated three-minus-one family.

Replay from the repository root:

```sh
python3 research/dot/verify-row-hole-twelve-trades.py
```
