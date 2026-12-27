# Quadratic flags and the cubic endpoint on a small span

Internal written deductions, novelty unknown. For a≥3 and even
s≥2 we restrict two flag types. The inverse and flag error sets
may differ. We place no initial span restriction on the inverse.

## Model and conclusions

Let b=s+2a+1, E=GF(2^b), N=2^(2a+1), M=N/8=2^(2a−2).
As in [063](../063-flat-flag/flags.md), average on charged complete
norm fibers and retract the inverse seed output to E. Write Y
for the field argument, R for the pinned inverse residual, Q for
the Boolean flag on E, with R(0)=Q(0)=1. Assume the joint ambient
degree is at most a(s+2)−1 and |supp R ∪ supp Q|≤N.

1. If Q is supported on a (2a+2)-space H and has weight strictly
   below N, it must mark a linear (2a)-space, of size N/2.
2. At weight N, Q cannot be supported on any (2a+3)-space.

The second statement uses a period argument specific to the cubic
restriction on that span. Other affine types are treated separately.

## Tools

* By [058](../058-weighted-norm/spectrum.md), deg Q≤s+1 and every
  positive canonical exponent e of R satisfies a wt(e)+v₂(e)≤a(s+2).
  Thus R and YR have binary degree at most s+2. By
  [062](../062-odd-top/geometry.md), adding Y times any word of
  degree ≤s+1 preserves this cap and the pin. A cover of supp R
  of size ≤N with a nonzero period is impossible. A pinned
  Boolean R of size ≤N meeting the cap is impossible for even s
  by [the parity result](../062-odd-top/parity.md).
* A word supported on an affine subspace of codimension c has
  degree there at most its ambient degree minus c. Factor the
  indicator in adapted coordinates. Thus Q in case 1 restricts
  to a quadratic or lower on H. By the sign calculation below
  its weight below N is N(1−2^(−r)), with polar rank 2r and
  1≤r≤a+1. In rank two the support is a (2a)-flat, linear by
  the pin. In case 2 the restriction is cubic or lower.
* The [small-support gap](gap.md) for a pair F,YF on h bits,
  each of degree ≤h−k with k≥3, implies that at support size
  ≤2^(k+1) a nonzero F equals c+dY on a (k+1)-flat and is
  zero elsewhere. In particular its weight is ≥2^(k+1)−1.

For clarity, the weight formula for quadratics follows by summing
the signs first over differences. If the radical has dimension
h−2r, the squared sign sum is 2^h times the sum of a character on
this radical. Thus the sum is zero or has magnitude 2^(h−r).
With positive sum, the word is constant along its radical.
Translate to any zero and split its quotient into hyperbolic
pairs, giving the form x₁x₂+⋯+x_{2r−1}x_{2r}. Indeed a nonzero
singular vector has a partner of polar pairing one, made singular
by adding the first vector if necessary. Splitting off the pair
halves the positive sign sum, so this repeats. A given totally
singular subspace can be put among the first vectors of the
pairs. At each step add multiples of the chosen first vector to
the remaining subspace basis to make it orthogonal to the partner.
Affine changes here describe geometry only. They do not move the
field pin or impose spectral invariance under coordinate changes.

### A hyperplane observation

If an affine hyperplane has ≤N/4 nonzero values of R, the pair
bound with h=b−1 and k=(b−1)−(s+2)=2a−2 gives either zero or c+dY on a
(2a−1)-flat. In the latter case c=0. To see this set
j=2^(2a−1)−1. The [moment test](../063-flat-flag/transport.md)
annihilates Y^j R against every affine function. Indeed j and
j+2^i, 0≤i<b, satisfy a wt(t)−v₂(t+1)<a(2a−1). For i≥2a−1
the weight is 2a with ≥2a−1 trailing ones, and for i<2a−1
it is i+1, with a positive trailing run when i=2a−2.
The Frobenius powers span the linear tests. Apply the hyperplane
indicator. On the flat the sum of Y^(j+1) vanishes and the sum of
Y^j is nonzero. The latter is the determinant of its direction
basis raised to the powers 1,2,…,2^(2a−2), by extraction of the
full multilinear coefficient. Singularity would give a nonzero
linearized polynomial of degree ≤2^(2a−2) vanishing on 2^(2a−1)
points. This proves the observation.

### A rank-six observation

On an h-bit space let D have positive sign sum and polar rank six.
If an affine subspace U lies in D=0, there is, through any one
of its points, an affine 3-flat in D=0 meeting U only there.
Translate that point to zero. Projection along the radical sends
U to a totally singular subspace. Place its image among the
first vectors of the three hyperbolic pairs. The second vectors
of the pairs span the required complementary 3-flat after lifting.
In particular a quadratic cannot restrict on D=0 to a nonzero
constant on U and zero elsewhere, since its sum on the 3-flat
must vanish. This uses only binary degree and holds for
field-valued quadratics too.

## A quadratic flag on H

Assume r≥2. There are ≤N/4 extra positions off the flag.
Every ambient affine hyperplane disjoint from H misses zero.
If R is nonzero there, the hyperplane observation gives dY on a
(2a−1)-flat, spending the full N/4 extras, hence r=2. All nonzero
positions outside H then lie in a single coset of H. Indeed, if
two different nonzero cosets occur, a linear form on the quotient
takes value one at one and zero at the other, impossible as the
first cut already spends the whole allowance. Thus the directions
of the (2a−1)-flat lie in H. Choose a parallel translate inside H.
The two flats together form a (2a)-flat. Adding dY times its
indicator is free since this flat has codimension s+1. It erases
the first flat and adds at most N/4 positions inside H. We may
therefore take R supported in H. There R and YR have degree ≤3
by factoring the codimension-(s−1) indicator.

### Polar rank at least six

On H set F=(1+Q)R. Both F and YF have degree ≤5 on 2a+2 bits
and |supp F|≤N/8=M. The gap with k=2a−3 forces either zero
or ≥M−1 positions on a (2a−2)-flat U. The latter is possible
only for r=3. The restriction of Q to U vanishes except possibly
at one point, hence everywhere by degree. The direction space
of U contains a nonzero radical direction u of Q, since its
projection into the hyperbolic quotient has dimension ≤3 and
2a−2≥4. On Q=0, the pair of derivatives along u of R,YR
agrees with the derivatives of F,YF. These are supported on U
and constant there since the pair is affine on U. The rank-six
observation forces both constants to vanish. This contradicts
the distinct pairs (R(y),yR(y)) at distinct nonzero entries.
Thus R is supported on the flag.

For rank 2r≥6 any cubic vanishing on Q=0 is Q times an affine
function. In hyperbolic coordinates every monomial must contain a
whole pair, by restricting to subcubes with at most one member
of each pair active. Write the cubic as a sum of pair products
times affine forms in the other variables. Activate two whole
pairs, leave all the other coordinates zero, then vary any single
other coordinate. The two multipliers agree in their constants
and on all common variables. They are therefore restrictions of
one affine form. Write R=Q(u+L) with L linear. Since YR is cubic,
the exterior product of the polar two-form with the linear parts
of Y and L is zero. This is the degree-four coefficient test,
since repeated bits reduce degree. If the two forms were independent
over E, the polar form would vanish modulo their span, impossible
since removing two coordinates loses at most four ranks. Undoing
the affine changes and applying the pin gives R=(1+vY)Q. Subtracting
the free term vYQ leaves a forbidden pinned Boolean residual.

### Polar rank four

Let L be the radical in H, of size M. On Z=H/L of dimension four,
six blocks are flagged, leaving ten unflagged blocks B. Each
affine hyperplane of Z has two or four flagged labels, since the
quadratic sign sum twisted by a nontrivial character has magnitude
four by the same radical calculation. There are ≤2M residual
positions over B.

Write P=(R,YR). Its restrictions to all the L-blocks have the same
cubic top in L coordinates. If this top is nonzero and a≥4,
each of the ten unflagged blocks has ≥M/4−1 entries by the gap
with k=2a−5. Since M≥64, ten such counts exceed 2M.

For a=3, M=16. The sum of P over each block is zero by degree.
Thus one or two nonzero entries are impossible, by distinctness.
A nonzero cubic top makes some first moment of P nonzero and equal
on every block. Indeed a coordinate linear form complementary to
a nonzero triple extracts its coefficient by summation. Two blocks
with three entries each cannot have this same moment. On three
entries summing to zero, any nonzero such moment equals the pair
at one entry (use the complementary subset if necessary), and
the ratio of its coordinates recovers the point. At most one
three-entry block would then give at least 3+9·4>32 positions.
This also rules out a nonzero cubic top.

Thus all block restrictions are quadratic or lower. Every nonempty
block uses at least M/2−1 positions. For a≥4 this follows by the
gap with k=2a−4. For a=3 on four bits the count is at least seven:
if m≤6 the restricted affine tests of rank ≥1+⌈log₂ m⌉ annihilate
the binary rows of the distinct nonzero pair columns of rank
≥⌈log₂(m+1)⌉. The two ranks already sum to more than m.
At most four blocks over B are nonempty since 5(M/2−1)>2M.

Collect all second derivatives in L directions of P. This vector
p is constant on each block and affine on Z. If zero, every
restriction is affine. The mixed differences of YR then give
R=c+dY on each block, since for any directions u,v in L the
linear part l of R satisfies u l(v)=v l(u). Thus each nonempty
block uses ≥M−1 positions. Filling the at most two extra blocks
gives a periodic cover of size ≤8M=N, impossible.

Otherwise p vanishes on at least six of the ten B labels. Its
zero set is an affine hyperplane, since a proper affine subspace
with at least six points has dimension three. Its complementary
hyperplane must contain exactly four B labels, all nonempty,
since it has at most four flagged labels. Hence on the zero
side of p only two flagged blocks can meet supp R. They form
a (2a−1)-flat. Extend this cut to an ambient hyperplane and
use the hyperplane observation. On this side R=dYQ for some
d, possibly zero. Indeed a nonzero result occupies ≥2M−1 points
of a (2a−1)-flat and two distinct such flats overlap in at most M.
Subtract dYQ freely. The result lies in the other side of the cut
in H, a periodic cover of size N. This is impossible as well.

## Equality at weight N

We show directly that every Boolean cubic of weight N on 2a+3
bits has a nonzero period for a≥3. This endpoint is outside the
strict low-weight classification. Write S=supp Q.

First suppose S and S+v are disjoint for some v≠0. Project along
v. The projected support is a balanced quadratic on 2a+2 bits.
By the radical calculation it has a direction of constant
derivative one. In suitable affine coordinates the indicator of
S takes the double-graph form

    Q = (1+u+H(y))(1+z+P(y)),

where z is the coordinate along v, u the second chosen direction
and y has 2a+1 bits. The first factor describes the projection
and the second specifies its unique lift. Once y is fixed, u is
determined on the projected support, so P depends only on y. The
coefficient of u in the multilinear expansion is 1+z+P(y). Thus
deg P≤2 from the cubic degree bound. The top quadratic forms satisfy H₂∧P₂=0 by the
degree-four coefficient. They have a common nonzero radical
vector. Indeed, put H₂ in disjoint pairs. In rank ≥6 a term of
P₂ not a whole pair is excluded by wedging with an unused pair,
and the whole-pair coefficients must all coincide. Then P₂ is
proportional to H₂, which has a radical in odd dimension. In
rank four, terms using any outside coordinate are excluded by
the unused-pair test, so outside directions work. In rank two,
every term of P₂ uses one of the pair coordinates. An outside direction
already annihilates all other outside directions. Pairing with the
two remaining coordinate directions imposes at most two conditions
on a space of dimension 2a−1≥5. In rank zero
use the odd-dimensional radical of P₂. A common direction makes
both derivatives constant, giving a period by shifting u,z
by those constants.

Otherwise tᵥ=|S∩(S+v)| is positive for each v≠0. Its sum over
these v is N(N−1), so some tᵥ<N/4. Write Q=g+zD along v, where
D is quadratic on the remaining 2a+2 bits. Exactly N−tᵥ single
fibers have D=1. Its sign sum is 2tᵥ, so its rank 2r satisfies
tᵥ=N/2^r and r≥3. The marked set on D=0 with g=1 has size tᵥ/2
and indicator (1+D)g of degree ≤5. Its minimum nonzero weight
is N/16. Thus r=3, and the marks are an affine (2a−3)-flat J
by minimum-weight rigidity. To recall the latter, a derivative
of a minimum word has at most twice its weight and one degree
less. The degree bound forces it to be zero or have exactly twice
the weight. Thus any translate meeting the support preserves it,
and the support is a coset. The degree bound itself follows by
fixing the other bits at each setting of the complement of a top
monomial.

If a radical direction u of D moves J, the two parallel flats
form an affine (2a−2)-flat in D=0. On D=0 the quadratic Δᵤg
is exactly its indicator, contrary to the rank-six observation.
Thus J is invariant under the entire radical. Use core and
radical coordinates for D and let g₀ be the restriction of g at
zero radical coordinates, extended constantly along the radical.
Then g+g₀ vanishes on D=0. By the cubic argument above it is D
times an affine function. Absorb that function by an affine
change of z. The transformed Q=g₀+zD has all radical directions
as periods. There are nonzero such directions since 2a+2>6.
The original Q therefore has a period too.

A period in the (2a+3)-space remains a period after extension by
zero, since translation by it preserves the complement. At equality
the flag exhausts the budget, so this period excludes the case.
No feasibility claim for a flat flag follows.

## Finite controls

[flag_checks.py](flag_checks.py) provides arithmetic checks of three
steps. Run `python3 -B flag_checks.py` and `python3 -B -O flag_checks.py`
and compare both outputs bytewise with [flag_checks.json](flag_checks.json).
Only the Python standard library is used.

* On eight bits take D=x₁x₂+x₃x₄+x₅x₆. Enumerate the 200,787
  binary direction spaces of dimension four by reduced row forms.
  Retain directions with zero restricted polar form. For each,
  enumerate coset representatives with pivot bits clear. Testing
  the representative and its four basis neighbors suffices since
  the quadratic is now affine on each coset. This yields **7,425**
  affine 4-flats U contained in D=0. By direct binary elimination
  on D=0, no indicator of such U belongs to the restricted
  quadratic space. Among the 32 binary words affine on U and
  zero on the rest of D=0, the restricted cubic space admits only
  the zero word for 6,480 flats and eight words each for the
  other 945. Every admitted word is invariant on U under all
  directions it shares with the radical.
* On seven bits fix each of the rank 2, 4, 6 disjoint-pair forms
  H₂. Eliminate the equations H₂∧P₂=0 over all quadratic parts
  P₂. The respective kernels have 2,048, 32 and 2 elements.
  The smallest dimensions of the common radicals over those
  kernels are 3, 3 and 1.
* For 3≤a≤8 and even s from 2 through 10, check the 570 moment
  indices used by the hyperplane observation via the original
  cost on complementary exponents.

These finite calculations do not supply the parameter quantifiers.
