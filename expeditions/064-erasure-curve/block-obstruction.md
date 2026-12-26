# Obstruction to enlarging the blocks

Here **a** returns to the ambient extension degree. Assume a≥2,
s≥1 and b=s+2a+1. Write D=2a−2, M=2^D and E=GF(2^b). Let W be
**any** binary D-space in E. Suppose R(0)=1 and R meets the weighted
cap of [the boundary moment test](../063-flat-flag/transport.md).

If on every coset of W the restriction of R is given by a univariate
polynomial in Y of ordinary degree at most n<M, then

    |supp R| ≥ 9(M−n).

If a flag marks at least four whole blocks, the joint count satisfies

    |supp R ∪ supp Q| ≥ 4M+5(M−n).

In particular this applies to flags constant on these blocks, pinned
at zero and of binary degree at most s+1. Such a flag has weight
at least 2^(b−s−1)=4M by the binary degree bound. For completeness,
choose a top monomial of degree j≤s+1. At every fixing of all other
bits its coefficient remains one, so its j-bit subcube contributes
at least one position.

A residual within the 8M budget must have some block of degree at
least ⌈M/9⌉, for each such W. With an aligned flag as above, this
improves to ⌈M/5⌉ for that W. At a=2,n=1 the latter count bound
is 31, attained by [five.md](five.md). For a≥3 the affine-in-Y
rule fails on these enlarged blocks even without a flag.
This concerns one block size and ordinary interpolation degrees on
its cosets. Neither bound assumes a six-space analogue or bounded
degree of the functions specifying coefficients from block to block.

## All block coefficients annihilate affine tests

Let T(Y)=∏_{v∈W}(Y+v)=Y^M+Σ_{i<D} c_i Y^(2^i), with c₀≠0.
This follows by adding one binary direction at a time, replacing a
subspace polynomial F by F²+F(v)F. Put K=T(E), of binary dimension
b−D. On T(Y)=z write

    R(Y)=Σ_{d=0}^{M−1} Y^d B_d(z),    A(z)=B₀(z).

These polynomials are unique on their blocks by root counting.
In particular A(0)=1. We use the indices j below 2^b−1 for which
a wt(j)−v₂(j+1)<a(2a−1), so Σ_Y R(Y)Y^j=0. Every j of weight
at most D passes, as does every odd j of weight D+1.

Write P_j(z)=Σ_{T(Y)=z} Y^j. The logarithmic derivative at infinity
of T(Y)+z gives

    Σ_{j≥0} P_j(z) X^j = c₀ X^(M−1) / (F(X)+z X^M),
    F(X)=1+Σ_{i<D} c_i X^(M−2^i).

Thus P_j is constant for j<2M−1, zero below M−1 and c₀ at M−1.
For 0≤d<M put

    V_d(z)=Σ_{T(Y)=z} Y^(M−1−d) R(Y)
          =Σ_{u=0}^{M−1} P_{M−1−d+u}(z) B_u(z).

This is an invertible constant-coefficient triangular change of
variables, with diagonal c₀. Each V_d sums to zero by the tested
index M−1−d.

For every ℓ≥D on these same blocks,

    Y^(2^ℓ)=L_ℓ(z)+Σ_{i<D} u_{ℓ,i} Y^(2^i),

where L_D(z)=z and successive squarings give
L_{ℓ+1}=L_ℓ²+u_{ℓ,D−1}² z. Hence L_D,…,L_{b−1} span the
E-valued binary linear forms on K. Indeed they are triangular with
leading powers z,z²,…,z^(2^(b−D−1)), independent by root counting.

Write j=M−1−d. Then j+2^ℓ is tested for D≤ℓ<b. Its weight
is at most D if d>0, and for d=0 it is odd of weight D+1.
Every j+2^i for i<D is below 2M−1 and therefore has weight at
most D. The formula for Y^(2^ℓ) now gives Σ_z V_d(z)L_ℓ(z)=0.
Thus every V_d annihilates all affine functions, and the triangular
change of variables gives the same property for every B_d.

## Additional tests on the constant coefficients

Take the tested indices j=2M−1+2^ℓ for D+1≤ℓ<b and j=8M−1.
The former have weight D+2 with at least D+1>a trailing ones.
The latter has D+3=2a+1 trailing ones and no other bits, and lies
below 2^b−1 by s≥1. For all these j, j+1 has weight at most two.
For 1≤d<M, d−1 has weight at most D−1. Thus wt(j+d)≤D+1.
Consequently P_{j+d} is affine on K. Indeed the sum on a W-coset
takes D binary differences of a degree-at-most-D+1 function, leaving
degree at most one on the quotient. Hence Σ_z B_d(z) P_{j+d}(z)=0
for every d>0. We are left with Σ_z A(z) P_j(z)=0.

Since P_{2M−1}=c₀(z+C) for a constant C, we have

    P_{2M−1+2^ℓ} = c₀ (z+C)L_ℓ(z) + constant.

The remaining terms are constant because for i<D the weight of
2M−1+2^i is i+1≤D. Hence A annihilates z f(z) for all affine f.
The omitted ℓ=D only asks for z², already linear.

Finally P_{8M−1} has leading term c₀ z⁷ and zero coefficient on z⁶.
The latter is c₀ times the coefficient of X^M in F^(-7)=F/F⁸,
zero because F has degree below M and F⁸ has first possible
nonconstant degree at least 4M. Writing m_i=Σ_{z∈K} A(z) z^i,
the affine and z-times-affine tests give m₀ through m₅ zero,
so this last moment forces m₇=0.

## Why at least nine blocks remain

Put S=supp A and m=|S|. If m≤6 the first m moments contradict
Vandermonde invertibility. Suppose m=7 or 8. The restrictions to S
of binary affine functions form a binary linear code. Every nonzero
word has weight at least three. A singleton is excluded by the
affine check on its indicator within S, and a pair by that check
and the z-times-affine check together, since its labels are distinct.

If S spans a binary r-space, the code has dimension r+1 since 0∈S.
The radius-one Hamming balls around its words are disjoint, so

    (1+m) 2^(r+1) ≤ 2^m.

In both cases r≤3 and cardinality forces r=3. For m=7, the missing
point of this three-space is nonzero and equals the sum of S.
Summing the root polynomial of S against A gives m₇=(Σ S)m₆.
This forces m₆=0 and again contradicts Vandermonde invertibility.
For m=8, S is the entire three-space. Its subspace polynomial
divided by X has the form X⁷+uX³+vX+t with t≠0. Summing it against
A gives zero by the moments, yet also t A(0)≠0 since every nonzero
point is a root. This finishes the exclusion.

Each of at least nine remaining blocks has a nonzero polynomial of
degree at most n and hence at least M−n nonzero values. Charging
four flag blocks in full still leaves at least five of the nine
outside those four. For affine rules n=1 and M≥16, even the
inverse-only bound 9(M−1) exceeds 8M.

## Testing the linear identities

[blocks.py](blocks.py) divides each canonical monomial by T(Y)+z
by the recurrence for multiplication by Y, on every block.
It tests the affine sums for every coefficient and the extra
z-times-affine and seventh-power sums for the constant term.
[Four cases](blocks.json) use two W choices each for (a,b)=(2,7)
and (3,9). All 79 and 175 affordable monomials, respectively,
including the constant, pass. At each W some unaffordable
monomials fail, starting at 56 and 224 respectively. These are
necessary tests. Some unaffordable monomials also pass.

For clarity, “affine in Y” means a single field slope times Y
plus a constant on a block. An arbitrary binary affine function
can also use higher Frobenius powers. The 31 lower bound is for
this single-slope restriction with at least four whole flag blocks.
