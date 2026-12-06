# Three mistakes that survive pointwise checks on the graph

**Dropping a whole segment when no source factor covers it.** An incoming power can carry out of a short empty segment. For q=T²+T, the numerator T² has rectangle Y+T. Deleting the empty segment would also delete the Y coefficient. The transfer matrix includes the incoming exponent even when its local factor count is zero. [Small-segment control](../expeditions/055-quotient-recursion/check_transfer.py)

**Using the same top index before and after division.** Euclidean division of sum C_j S_v^j by the monic S_v drops C_0 and lowers every other power by one. At the actual m=1 chain, omitting this shift changes 2,684 of the 2,688 distinct path-argument tuples of the integrated control. On the virtual shifted tree the divisor is S_v(X+theta); all local coordinates must use the corresponding translation. Pooling expanded products before arguing that their total remainder is zero is essential. [Integrated data](../expeditions/055-quotient-recursion/chain-transfer-results.json)

**Treating a repeated pole as a simple one, or filling it with zero.** When mu denominator factors vanish together, the ordinary first derivative can also vanish. Order-mu Taylor coefficients give the correct removable value. Event counting must also exclude every seed at which the denominator is genuinely zero: the mask's zero flag is then correct. Affine fibers must be counted only once per distinct root, and repeated *read occurrences* retain their separate charges. [Three-factor algebra](../expeditions/055-quotient-recursion/triple-carry.md) · [Mask counting](../expeditions/055-quotient-recursion/derandomization.md)

None of these failures is a lower bound against the existential verifier tuple.
