# A Fano-plane obstruction at quartic coefficient rank three

Internal written deduction, novelty unknown. This argument uses just
the odd top condition and the support budget, without the pin or the
lower spectral restrictions.

Let E be the field of 128 elements, V its seven-dimensional binary
space, and R a function from E to E of binary degree exactly four.
Require that its canonical univariate exponents of binary weight four
are odd. Equivalently, the binary degree of YR(Y) is at most four.
Assume that R has at most 32 nonzero values counted by input.

Write R in squarefree binary coordinates of V. Let L be the binary
span in E of all its degree-four coefficients. Its dimension r is
basis independent since invertible linear substitutions act invertibly
on degree four modulo degree at most three. We show **r ≥ 4**.
This rank concerns only the top coefficients. The entire set of output
values can span a larger space. The conclusion also holds for outputs
in an extension field containing E, by the linear reduction
at the end of this note.

## Restricting the triples

Choose a binary basis λ₁,…,λᵣ of L. Project onto its coordinates,
extending the coordinate maps binary linearly to the output space in
any way. Write the resulting Boolean functions as f₁,…,fᵣ. Thus

    R = Σᵢ λᵢ fᵢ + a function of degree at most three.

Each nonzero binary combination of the fᵢ has degree four, because
no nonzero functional on L annihilates all the top coefficients.
Each is supported inside the support of R.

Take Xⱼ(Y) = Y^(2^j) for j modulo seven. These form a basis over E
of the E-valued binary linear forms by the polynomial root bound.
The products with four distinct indices form a basis in degree four
modulo degree three. Indeed products over all subsets correspond to
the 128 canonical exponents, and each Xⱼ² is linear. Write cᵢ(I) for
the coefficient of fᵢ at a four-set I in this basis. Since fᵢ is
Boolean, squaring its expansion gives cᵢ(I+1)=cᵢ(I)², where +1
rotates the indices. For j outside I, the four-set I−j does not
contain 0. Its coefficient in R must vanish. Raising that equality
to the 2^j power gives

    Σᵢ λᵢ^(2^j) cᵢ(I) = 0                for every j outside I.      (1)

For outputs in an extension field the pairwise ratio argument below
must be applied **after** reduction to E. We give the proof for E here.

If r=1 or 2, the matrix in (1) has full column rank. For two columns
a singular pair of distinct rows would force the ratio of the two
basis values to be fixed by a nonidentity Frobenius power on E. Its
fixed field is binary because seven is prime. This contradicts binary
independence. Thus r=1 and r=2 are impossible.

Suppose r=3. Every three-set J complementary to a nonzero coefficient
vector must be singular in (1). Singularity is invariant under cyclic
shift of J. Its five orbits have respective bit masks 7, 19, 21, 11
and 13, writing the mask of J as the sum of 2^j over J. Each orbit
has length seven, and together they cover all 35 triples. The first
three have representatives {0,h,2h} for h=1,3,2 respectively, up
to rotation. Their matrices are nonsingular. For a direct argument,
let σ be the h-th power of Frobenius, divide each row by its first
entry, and denote the other two normalized basis values by A,B.
A vanishing determinant would make

    (σB+B)/(σA+A) = (σ²B+σB)/(σ²A+σA).

The ratio is fixed by σ and hence binary, contrary to independence.

The remaining orbits have representatives {0,1,3} and {0,1,5}
(the latter is a rotation of mask 13). They cannot both be singular.
Otherwise, because the first two rows are independent, on the whole
binary space L one would have

    x^8 = a x² + b x,       x^32 = c x² + d x.

Here b is nonzero, since x^8 + a x² is the square of a nonzero
polynomial of degree four and cannot have eight distinct roots.
Raising the first relation to the fourth power and using both
identities would give a degree-four polynomial with leading
coefficient b⁴ vanishing on L. This too is impossible.

Consequently each nonzero binary combination f of the fᵢ has top
part on the complements of just one orbit, with mask t=11 or 13.
The coefficient rotation rule identifies that top part with

    Tr(c Y^(127−t)),       c ≠ 0,

where Tr is the absolute trace. Since 127 is prime, a nonzero
rescaling of Y makes c=1 and preserves support size. The remainder
has arbitrary binary degree at most three.

## Every such Boolean function has weight at least 20

Write S for the support of the normalized f and w for its size.
All sums over S of monomials of binary degree at most two vanish in E,
as their products with f have degree below seven. In particular w is
even. The cubic moment tensor

    T(U,V,W) = Σ_{y∈S} U(y) V(y) W(y)

on E-valued binary linear forms is alternating since U² is linear.
The arbitrary cubic remainder of f contributes nothing to T.
On basis triples of distinct Xⱼ, this tensor is exactly one on the
rotations of t and zero elsewhere. Indeed, in the expansion of the
trace monomial each term gives a positive exponent, and its sum over
E is one exactly for a multiple of 127. This happens precisely when
the triple fills the complement of that term's four-set.

The seven exceptional triples form the lines of the Fano plane.
For an explicit indexing, use the seven nonzero points of the binary
three-space given by the field of eight elements. Take a root α of
Z³+Z+1 there, of order seven. For t=11 label index j by α^j.
For t=13 use α^(−j), because negation takes the first line family
to the second. Each line consists of two distinct nonzero points and
their sum.

Let ℓ be a binary-valued linear form with ℓ(1)=1. Express ℓ as
the sum of a_p Xⱼ over the labels p of j, and put a₀=0. The matrix
of T(ℓ,·,·) is obtained by deleting row and column zero from the
eight-by-eight matrix B with entries B_{p,q}=a_{p+q}. In characteristic
two, B²=(Σ a_p)² Id, since the translations commute and square to
the identity. This is Id by evaluation at 1. Deleting the row and
column leaves rank at least six, hence exactly six by alternation.

Both cuts ℓ=1 and ℓ=0 of S have second-moment matrix of rank six,
since their sum is the zero matrix. Each cut has even size and zero
first moment, by the degree-two identities. In binary coordinates,
if M lists the points of one cut as columns, its second-moment
matrix is MMᵀ with M annihilating the all-ones vector. Thus the cut
has at least seven points and by parity at least eight.

If w≤18, each of the 64 Walsh sums

    Σ_{y∈S} (−1)^ℓ(y),       ℓ(1)=1,

has absolute value at most two. Pick any binary complement to the
line generated by 1. The displayed sums are the Walsh transform on
that complement of the signed differences of the two indicators in
each pair {y,y+1}. Parseval gives at most four pairs with exactly one
member in S.

In the quotient by the line generated by 1 these singleton pairs
have vanishing binary moments through degree two, by pulling back
tests to the original space. A nonempty set of at most four distinct
points cannot have this property. Indeed vanishing constant and
linear sums would force four points forming an affine plane, and a
product of two affine coordinates on that plane can pick out one
point. Therefore S must be a union of whole pairs.

But then T must vanish whenever all three tests vanish at 1.
Take a Fano line with indices i,j,k and an index h off that line.
The forms Xᵢ+Xₕ, Xⱼ+Xₕ and Xₖ+Xₕ vanish at 1, yet T on them
is one. Repetitions vanish, and replacing one index of the line by h
cannot make another line. This contradiction proves w≥20.

## Counting the seven projections

The seven nonzero binary combinations would have total weight at
least 140. At each point at most four combinations take value one,
and outside the support of R none do. Their total weight is at most
4·32=128. This excludes rank three. More generally the same argument
requires support at least 35 for any odd-top residual of quartic
coefficient rank three in E. Higher ranks require a separate argument.

For outputs in a larger binary field containing E, a rank below four
could first be reduced by an E-linear functional that is nonzero on a
chosen top coefficient. This preserves the odd top constraint and
cannot increase the support or the binary coefficient rank. The
argument for E then gives the same contradiction. This reduction
does not require the zero pin.

[Finite cross-check](rank_check.py) and [output](rank_check.json)
verify the normalized determinant counts and the monomial tensors
and contraction ranks. The deduction above does not depend on a
search over the cubic remainders.

## What remains at rank four

At r=4 the three-by-four matrix in (1) always has rank three.
For the progression triples the same normalized-ratio argument works
on any three columns. Each exceptional triple rotates to {0,1,3}
or {0,2,3}. Row dependence after that rotation would give a nonzero
polynomial of degree at most eight vanishing at all sixteen points
of L. Row rank is unaffected by a common Frobenius power.

Thus for each complement J of I, with matrix M_J in (1), one has

    cᵢ(I) = b_J det(M_J with column i removed).

There are no signs in characteristic two. The unique proportionality
scalars satisfy b_{J+1}=b_J². Hence five E-scalars suffice to describe
the top for fixed λ₁,…,λ₄. This is an odd-top parametrization only.
It guarantees neither low weight nor the rest of the cap.

## Eliminate single-orbit tops at every rank

For any r≥4 suppose the nonzero quartic coefficients in Frobenius
coordinates fall into only one cyclic orbit. Every binary output
functional on E is a trace against a multiplier. Applying one rotates
the original exponent set upon taking the trace and cannot introduce
a second top orbit. Consequently all 2^r−1 nonzero combinations of
the fᵢ have normalized quartic top Tr(Y^(127−t)) for the same orbit
representative t. For a larger output field one can first apply the
E-linear reduction above.

The Fano cases have weight at least 20. For any progression mask
t=7,19,21, put the seven indices in the cyclic order of the
progression step. The triples of the tensor T are now consecutive
triples. For every nonzero binary test ℓ=Tr(cY), its coefficients
aᵢ in this order are all nonzero since they are powers of c.
The alternating contraction matrix C has cyclic band radius two,
with C_{i,i+2}=a_{i+1}. Its kernel vectors are determined by the
first four coordinates, using rows 2,3,4 in zero-based order to
solve successively for coordinates 4,5,6. Thus its rank is at
least three and hence at least four by alternation.

At c=1 each adjacent entry cancels, and C is the adjacency matrix
of the seven-cycle of step two. Its kernel consists of constants.
Deleting any one row and the matching column gives the adjacency
matrix of a six-vertex path, with a unique perfect matching. For
general c the sum over perfect matchings on these six indices of
the products of the three matrix entries is a polynomial of degree
at most three in the seven binary coordinates of c. Its square is
the determinant, by the ordinary permutation expansion pairing
non-involutions with their inverses and using the zero diagonal.
At c=1 the matching sum is one. This polynomial is nonzero on at
least 16 inputs. Indeed, after binary multilinear reduction choose
a monomial of maximal degree and fix all variables outside it.
Its full coefficient remains nonzero for each fixing, so at least
one input in each such slice is nonzero. Thus at least 16 of the
127 nonzero tests have rank six.

The [finite controls](rank_check.json) give the stronger count
of 64 in each progression case. The [checker](rank_check.py)
forms the binary seven-by-seven matrix by adding the outer products
of the support points of each pure trace monomial on one side of
each cut. As above all lower terms contribute zero to these matrices.
The written argument needs only the lower bound of 16.

A rank-six cut needs eight points on either side, a rank-four cut
needs six by the same first-moment argument. Weight 16 would give
Walsh sums zero on the former and at most four in absolute value
on the latter. Even including the constant test, the Walsh energy
would then be at most

    16² + (127−16)·4² = 2032 < 128·16,

contrary to Parseval. Thus each nonzero projection has weight at least
18. But the average over these projections is at most

    32·2^(r−1)/(2^r−1) ≤ 256/15 < 18.

This rules out every single-orbit top under the support budget. At
rank four in the preceding parametrization at least two of the five
orbit scalars must therefore be nonzero.
