# Ordinary six-cycle fill

This note is the dependency behind every exact-cover certificate. It is a written argument. No certificate in this repository claims to have machine-checked it.

An ordinary cycle is one of the 840 directed six-cycles on six distinct letters stored in `research/turn3/dna/cycles-6.txt`. Its six states are the six rotations of that word. Each state has six distinct letters, the six states lie in six distinct rotation classes, and the cycle has no repeated-letter state. The only way it can meet an earlier piece of a decomposition is at a class.

Take a completion of an open path, and of any exceptional cycles fixed with that path, by ordinary cycles. Order the ordinary cycles so that the path comes first and each later cycle shares a class with an earlier piece. In that order each ordinary cycle has at least one class already covered, so it contributes at most five classes that are new. Those sets of new classes are disjoint and exhaust the classes outside the path and the exceptional cycles.

`continuation/finish-attachments.py` searches exactly the assignments of at most five new classes to each selected ordinary cycle, and only when the slack `5 * slots - (number of missing classes)` is an integer from 0 through 4. A negative run of that program therefore rules out an ordinary-cycle completion inside that slack range. It does not rule out slack above 4, a filler that is not an ordinary six-cycle, or an open path that was never passed to the program.
