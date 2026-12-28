# 066 — why counting leftover slices fails

**Discarded inference.** With an empty label at codimension three,
one might try to arrange that a changed residual is confined to
two of eight parallel slices, then invoke the original support
budget. In dimension nine with m=7 this looks sufficient. Two
six-flats hold 128 points.

**Failure.** The span dimension is m+r. The same count allows
2·2^(m+r−3)=2^(m+r−2) positions. Already at m=7 and r=3 two
whole seven-flats have capacity 256 against a budget of 128.
This refutes the capacity implication. It does not provide a
counterexample to the degree bound. Even for r=2 a change of
representative must still be justified.

**Salvage.** Keep R and compare leading moments across three
nonempty labels. Two small slices force their sum to be large
or spanning. The [counts](../expeditions/066-maximal-flats/cuts.md)
now use actual lower bounds on occupied positions. Moving a
slice is only used at codimension two after its exact cost is
known.

**Another tempting shortcut.** Optimizing the distribution of
weights of affine sections discards the directions of their
small supports. Exploring counts of empty sections and singletons
did not settle the nine-bit question. The directional information
in the contracted moments is what permits the argument above.
No infeasibility claim for a linear program is being made.

**Boundary of reuse.** At the following even-s question simply
retaining deg(YR)≤s+2 would delete every possible endpoint
witness. The [parameter transfer](../expeditions/066-maximal-flats/frontier.md)
forces degree s+3 there.
