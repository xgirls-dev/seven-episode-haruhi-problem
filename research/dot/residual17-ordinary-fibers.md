# Ordinary attachments: a rooted-cycle obstruction

Scope: ordinary one-row hanging components in the [standard-configuration model](defect17-small-complement.md). The pair incompatibility below applies even when other, nonordinary components are present. The concrete ten-class obstruction concerns a complement made of two ordinary components (in particular retained weight 100 at cost 137). This is a restriction on possible complements, not a new numerical lower bound.

## Fibers and incompatible pairs

A physical class is a cyclic ordering of the seven labels. Fix a label (m) and a cyclic order of the other six. The corresponding **fiber** consists of the six classes obtained by inserting (m) in each gap. There are 120 fibers for each of the seven labels.

An ordinary attachment has a slot class (h) in one fiber and owns the other five classes of that fiber. To see this in literal entries, normalize the slot to `0123456`. The first block entry is `2345610` (the unique weight-two successor); four weight-two row steps give the other owned classes, all with the same last label, and the final return has exact weight two. Thus the omitted label is the first label of the slot. There is one literal slot for each choice of host and fiber.

Two different fibers of the same label are disjoint. For two different labels, erase them both. For an intersection, the two projected orders must agree on the remaining five labels. They also specify a gap for each of the two labels in that common order. Different gaps allow only one interleaving, and the same gap allows both orders. Consequently distinct fibers meet in at most two classes.

**If two fibers meet in two classes, ordinary components in those fibers cannot coexist.** To avoid overlap of owned classes, each of the two shared classes must be the host of a different component. Each host is then owned by the other component. The parent relation is a directed two-cycle, which cannot occur in a hanging forest rooted at the retained configuration. More components cannot repair the cycle, because they cannot own either of those already-owned host classes.

The union of such a fiber pair is a ten-class missing mask with no ordinary two-component completion. Every other fiber meets each one in at most two classes, so cannot own five classes of the union. Every viable host in the original two fibers lies in the missing set. This also identifies the pair from its union, so the masks are distinct. There are 21 choices of the two omitted labels, 24 cyclic orders of the common five, and five shared gaps, giving **2,520 distinct forbidden ten-class masks**. These are possible complement masks removed by the rule, not a count of realized configurations.

## Use before the retained geometry is complete

Let (A) contain the classes that may still be omitted, (M\subseteq A) the classes that must be omitted, and let (k) be the number of ordinary components still needed. Keep each tile whose five owned classes lie in (A). Mark all classes reachable from potential retained roots by repeatedly following a viable tile from its host to its five owned classes. Respect the phase of any known fixed root; when a root's eventual phase is unknown, leave that phase unconstrained for this test. Every real attachment can be reached by following its parent chain.

Thus every class of (M) must be reached, and at least (5k) distinct classes of (A) must be reached. An unreached class of (A) is forced retained in an ordinary-only completion. Passing this test is not sufficient: it deliberately ignores disjointness between different possible tiles. To use it in a mixed complement, fix the exceptional components first or explicitly include their admissible host/owned moves.

The [checker](verify-residual17-ordinary-fibers.js) regenerates the 720 physical classes, 840 fibers and 5,040 literal tiles, verifies the overlap census, checks the mutual-parent condition for every disjoint placement on an intersecting pair, and checks that all 2,520 corresponding missing masks fail the root test.

```sh
node research/dot/verify-residual17-ordinary-fibers.js
```
