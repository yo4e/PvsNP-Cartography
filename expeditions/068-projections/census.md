# Which adjacent indices can coexist?

This finite calculation supplies one implication in the
[quartic argument](quartic.md). Given a binary four-dimensional
output space D⊂E, use any basis bⱼ. Encode a four-set I of indices
by Σ 2^i, i∈I, taking the smallest integer among its eleven cyclic
rotations. Call I adjacent when it contains neighbors on the cycle,
including the edge 10,0. Its missed shifts are the i such that
neither i nor i+1 belongs to I, calculated modulo 11.
Call a mask possible when the rows (bⱼ^(2^i))ⱼ on the missed
shifts have E-rank <4. This is necessary for a nonzero component
at that mask. Shift sets can be translated by Frobenius. The test
is unchanged by a binary basis change or a common field multiplier.

The complete **sets** of possible adjacent masks are below.
For each mask the last column lists the other indices after rotating
its unique adjacent edge to 0,1. Entries correspond in order.
The empty row has no adjacent masks. Nonadjacent masks are outside
this test entirely.

| Possible masks | Missed shifts up to translation | Scaling classes | Pairs |
|---|---|---:|---|
| none | — | 421773 | — |
| 75,77 | 0128 | 187 | 3,6 and 4,9 |
| 83 | 0126 | 209 | 4,6 |
| 89,105 | 0125 | 187 | 3,8 and 6,9 |
| 101 | 0127 | 209 | 6,8 |
| 139,141 | 0145 | 198 | 3,7 and 5,9 |
| 147 | 0158 | 209 | 4,7 |
| 201 | 0147 | 209 | 5,8 |

### Direct check

[spaces.cpp](spaces.cpp) builds the entire power cycle using modulus
X¹¹+X²+1. It enumerates all four-spaces through 1 by reduced binary
bases: pivot 1 and three increasing high bits, with earlier pivot
positions cleared. There are 1023·1022·1020/(7·6·4)=6347715
such spaces. The multiplicative stabilizer of a proper nonzero binary
subspace is trivial: stability by any element outside GF(2) implies
stability by the whole field, since 11 is prime. Therefore each class
has 15 spaces through 1, giving 423181 classes. All 25 cyclic
representatives of adjacent masks are generated. A consecutive run
of four missed shifts implies independence by ordinary root counting
after shifting to 0,1,2,3. For the rest, field Gaussian elimination
computes the ranks and the **joint** pattern. The [output](spaces.txt)
includes a witness basis for each surviving mask. Exactly 21120
spaces through 1 pass at least one adjacent test.

### Second check by incidences

[independent.py](independent.py) starts from the four-subsets instead.
Any four missed shifts in arithmetic progression force independence
by the generating-Frobenius root bound in [the proof](quartic.md).
The remaining shift sets translate to exactly the seven rows above,
each with shifts 0,1,i,j. Fix the first two basis elements 1,x
with x even in polynomial coordinates, x≠0. For y outside the
span of those two elements, clear the constant column and divide
by y²+y. The last two entries are now

    u(y)=(y^(2^i)+y)/(y²+y),  v(y)=(y^(2^j)+y)/(y²+y).

Subtract (u(x),v(x)). The determinant is zero on 1,x,y,z exactly
when the resulting pairs at y,z have equal projective direction.
Use one representative per nonzero class modulo ⟨1,x⟩ by clearing
the lowest bit and the high bit of x. The computation checks there
are no (0,0) pairs and that all nonsingleton buckets are triples
summing to zero. Each gives a four-space recorded as its full point
set, seen seven times as x ranges over nonzero classes modulo 1
inside it. In particular no fourth class can have been left out
of a larger bucket. The seven sets of four-spaces are disjoint.
Their [individual sizes](independent.txt) recover the first tally
and the program checks membership of all its witnesses.

These counts do not enumerate residuals or decide feasibility.
The two calculations use different tests but share the field model
and the mathematical interpretation of missed shifts.
