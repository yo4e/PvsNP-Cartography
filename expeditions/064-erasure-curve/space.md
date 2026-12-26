# A monomial basis on a small containing space

This reduction also gives a smaller next problem. It makes no
assumption about blocks or a chosen flag.

Fix a≥2, s≥2, b=s+2a+1 and H⊂E=GF(2^b) a binary linear space
of dimension n=2a+2. Let R:E→E vanish off H. For this section the
pin and support budget are initially free. The cap means that
every positive canonical exponent e of R on **E** has

    a wt(e)+v₂(e)−1 ≤ a(s+2)−1.

On **H** the entire space of such functions has the following
E-basis. Write Xⱼ(Y)=Y^(2^j). Extend each listed function by zero
off H, including the constant.

| Type | Terms on H | Index range |
|---|---|---|
| Constant | 1 | — |
| Linear | Xᵢ | 0≤i<n−1 |
| Quadratic | Xᵢ Xⱼ | 0≤i<j<n, i≤a |
| Cubic | X₀ Xᵢ Xⱼ | 1≤i<j<n |

The pin R(0)=1 sets exactly the constant coefficient. At a=2 the
dimension is 28. At a=3 it is **51** before the pin, leaving 50
field coefficients on any given eight-space. No basis change on
H is being assumed to preserve the weighted cost.

## Proof

All square-free products of X₀,…,Xₙ₋₁ are independent on H by
ordinary univariate root counting, since the exponents run from
0 to 2ⁿ−1. Products of at most r factors span the functions of
binary degree ≤r by counting binary multilinear monomials. In
particular X₀,…,Xₙ₋₁ span the E-valued binary linear forms. The
same holds after shifting all indices by one, by Frobenius.

An extension by zero from H adds exactly b−n=s−1 to the binary
degree of a nonzero function. Use linear coordinates extending
ones on H and multiply by the indicators that every extra bit
is zero. The cap implies binary degree ≤s+2 on E and only odd
exponents at that weight. Thus both R and YR have degree ≤s+2 by
[062](../062-odd-top/geometry.md), hence at most three on H.
Every cubic term missing X₀ would give a distinct degree-four
term in YR. Multiplying terms containing X₀ creates a square,
which is a linear form, so they cannot cancel this. Only cubics
in the table can occur. Each such cubic is allowed separately,
by the same free summand rule since the extension of Xᵢ Xⱼ
has degree ≤s+1.

Subtract the cubics and call the remainder A. Write M_j=Σ A(Y)Y^j
on H with 0⁰=1. By [063](../063-flat-flag/transport.md) the forbidden
indices 0≤j≤2^b−2 are those with a wt(j)−v₂(j+1)<a(2a−1).
All weights ≤2a−1 already give zero by binary degree, since the
summand has degree below n. The remaining tests are exactly

* weight 2a with at least a+1 trailing ones,
* j=2^(2a+1)−1.

Indeed at weight 2a+1 all bits must be trailing ones, and higher
weights are excluded by (a−1)(2a+2)≥a(2a−1).

In the first family take the n-bit exponent missing just i,j
with a+1≤i<j<n. Pairing with A leaves only the coefficient of
Xᵢ Xⱼ times the sum of X₀⋯Xₙ₋₁. Any overlap leaves degree <n.
The sum is nonzero, since summation kills every lower-degree
term and does not kill the whole function space. This eliminates
precisely the pairs outside the table. Conversely for any tested
weight-2a exponent, even with bits above n−1, all surviving pairs
overlap the initial run in at least one bit. The same degree
argument gives the required zero.

For the last moment use the subspace polynomial
P(Y)=∏_{v∈H}(Y+v)=Y^(2ⁿ)+Σ_{j<n} cⱼ Xⱼ with c₀≠0.
Additivity follows inductively on adjoining a basis element u,
by replacing P with P²+P(u)P. Its logarithmic derivative gives

    Σ_{m≥0} (Σ_{v∈H} v^m) Z^m
       = c₀ Z^(2ⁿ−1) / (1+Σ_{j<n} cⱼ Z^(2ⁿ−2^j)).

The first nonzero sum is c₀ at 2ⁿ−1 and the next possible one
lies at least 2^(n−1) farther up. Adding the test exponent
2^(n−1)−1 to the constant or to any linear term below index n−1
stays below that first sum. The last linear term hits it exactly.
A quadratic with both indices below n−1 stays below it. One
with j=n−1 overshoots by 2ⁱ<2^(n−1). Hence the test kills just
the last linear coefficient. This proves necessity and sufficiency.

## Direct check

[space.py](space.py) reconstructs the kernel without assuming
a degree bound on the restriction. Its matrix has all 2ⁿ ordinary
powers on H as columns. The row for each unaffordable exponent e
on E is the list of power sums at offsets 2^b−1−e. The script
identifies the zero columns and also computes rank by field
elimination, to exclude hidden linear combinations. The power table
is validated by traversing every nonzero element before using it.
Two explicit bases per (a,b) give [ten results](space.json), at
(2,7),(2,8),(3,9),(3,10),(3,11). The 36 and 205 ranks are local
checks. The proof above supplies the quantifier over H and b.

For a=3 the same program also tests the projection used in
[the smaller-block obstruction](obstruction.md). On each of the
six H choices it takes the first three and last three basis vectors
as separate W choices. For each of the 51 terms it evaluates the
degree-<8 block interpolant at zero by Lagrange weights on every
coset, extends the resulting block constants, and checks all raw
forbidden moments. This includes unpinned inputs for linearity.
