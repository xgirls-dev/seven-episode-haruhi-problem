# Exact ordinary completion by a rooted incidence forest

Scope: a residual completion made entirely from ordinary one-row hanging components, with the missing circular classes and retained block entries fixed. If some physical slots are already reserved, pass them as a blocked-slot set. The test does not certify the geometry of the retained components.

## From fibers to a tree criterion

Each ordinary component occupies a six-class [fiber](residual17-ordinary-fibers.md) and chooses one of those classes as its host. The other five are its owned classes. For a proposed set of fibers, form a bipartite graph with a vertex for each fiber, a vertex for each class in their union, and an edge for each membership.

In a valid placement, direct each host edge from class to fiber, and all other edges from fiber to owned class. Each fiber has indegree one. An owned class has indegree one, and a retained class has indegree zero. A directed cycle is impossible because the components form a hanging forest. An undirected cycle is also impossible: along such a cycle, its edges contribute exactly one incoming edge per vertex on average. Since every vertex can receive at most one, they would all receive one, making a directed cycle.

Conversely, suppose the incidence graph is a forest, its union contains every missing class, and each connected component has exactly one retained class in its union. Orient each tree away from that retained root. This uniquely chooses the host at every fiber and gives a disjoint ownership cover of the missing classes, in parent-before-child order. The entry phase must still permit the first attachments at each retained root. The internal phase checks are automatic: an ordinary component writes its marker as the last label in each owned block entry. A child using that same marker at such a class would lie in the same fiber, which cannot be selected twice. Every other child marker passes that phase test. Distinct selected fibers also use distinct physical slots, since a host class and slot's first label determine the fiber. Exclude any slot reserved in the retained geometry.

This is an equivalence for the fixed ordinary completion, not only a lower-bound filter. The search branches on fibers containing an uncovered missing class. It discards a partial selection as soon as the incidence graph has a cycle, a connected component has two retained classes, or the retained root phase forbids a selected attachment. A rootless partial component can still acquire a root later; a final one cannot.

## A further 1,680 forbidden masks

There are 6,720 triples of fibers in which each pair meets in exactly one class. For 1,680 of them the three shared classes are distinct, so the incidence graph contains a six-cycle. Their unions are 1,680 distinct masks of fifteen classes. The checker verifies that for each such union no other fiber has five classes in it, so an ordinary three-component completion would have to use precisely the cyclic triple. All these masks are impossible regardless of the retained phases, for example at retained weight 99 and cost 137. This does not change the numerical lower bound or count actual candidate playlists.

```sh
node research/dot/verify-residual17-ordinary-forest.js
```

The replay checks every triple and compares the new exact solver against independent enumeration of rooted attachment orders on 260 cases (139 feasible, 121 infeasible), including changed root phases and perturbed masks. It separately verifies that reserving a necessary physical slot blocks a one-component completion.
