# Attack 064-01 — does a point actually give a word?

Dec 26, 2026 JST. Internal adversarial pass. Evidence links point
to the [expedition](../expeditions/064-erasure-curve/). No external
review is implied.

| Attempted failure | Check or repair |
|---|---|
| A scalar equation has a root but the labels have no lifts. | This happens. The four-erasure cubic at z=3 has three simple roots and no lift. The five-erasure sextic at x=11, a=29 passes the label tests but the kernel cubic has no rational root. Work on the full covers. |
| A special fiber loses a leading coefficient. | The sextic has full degree at x=13. A genuine generic factorization into positive degrees would survive there. The derivative and degree checks at the other fibers are separate. |
| A function-field root has a pole at a decisive specialization. | The local embeddings lift simple roots into a Laurent series field. The cubic is monic with integral coefficients there. A pole would make its cube the only term of least valuation. The same check applies to each quadratic in the shorter route. |
| Arithmetic irreducibility alone suffices for all extension degrees. | It does not. On the larger cover the constants embed into GF(128) and have degree dividing 36. On the smaller one a smooth degree-seven point fixes one geometric component, whose orbit length divides 12. |
| Singular branches consume more points than were counted. | The bounds use degrees of divisors on smooth models. They do not count bad affine coordinates as if each necessarily had one preimage. |
| B cancels slopes but breaks the exponent cap. | Its four coordinate sums and total sum vanish. The checker recomputes its degree by subset transforms, reconstructs R, and tests the full forbidden moment list. It also tests an attained top coefficient and the flag. |
| The pin or a flag-only miss was omitted. | The flag marks 16 seed positions including 0. Each of five separate outside blocks retains three. The denominator is q²−1 and the charged numerator is 30(q+1). Only the origin is subtracted from the joint union. |
| The basis misses linear combinations invisible to individual column tests. | The full interpolation matrix has nullity exactly the number of zero columns in each of ten checks. The written argument first removes all nonzero-index cubic products using the degree of YR, then tests complementary pairs and the terminal moment. |
| The smaller-block bound illegally passes the cap to a projection. | Reducing each basis element modulo T+z separates this projection from arbitrary evaluations at representatives. Lagrange evaluation at zero checks every projected basis vector for 12 choices of H,W at a=3. |
| A numerical success was caused by disabled assertions or by trusting a supplied root. | Ordinary and optimized runs must agree bytewise. Four damaged inputs exercise distinct rejection paths. The splitting calculation is also checked with an independent finite arithmetic implementation and two Frobenius ranks. |

All checks are scoped to the model in [the claim](../claims/064-erasure-curve.md).
The arithmetic programs share mathematical inputs. Different code paths
do not establish independent discovery or formal correctness.
