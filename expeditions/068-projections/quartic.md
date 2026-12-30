# A sparse quartic needs at least five output bits

Candidate finite-parameter lemma. On E=GF(2¹¹) suppose R has
binary degree **exactly** four, weight ≤512 and deg(Y³R)≤5.
Write D for the binary span of all its values. Then dim D≥5,
conditional on the [explicit shift census](census.md) and
the [strict low-weight classification](source-audit.md).

In the application exact degree follows as in [067](../067-two-factors/ten.md):
at degree ≤3 the cap 3 wt₂(e)+v₂(e)≤13 implies
4 wt₂(e)+v₂(e)≤16, excluded by [066](../066-maximal-flats/conclusion.md).
All other arguments here are on E itself, even for words
supported in a proper subspace.

## Frobenius rows

Write R=Σ bⱼ fⱼ in a binary basis b of D, and Tⱼ for the quartic
exterior part of the binary fⱼ. The Xᵢ(Y)=Y^(2^i) for i modulo
11 form a basis of linear forms after scalar extension, by the root
bound. For every four-index set I, the coefficients tⱼ of Tⱼ at I
satisfy

    Σ bⱼ^(2^i) tⱼ = 0    whenever I misses both i and i+1.

Indeed the exterior quartic of R wedges to zero with X₀∧X₁.
Raising its values to the 2^i power fixes binary functions and
rotates the two factors. Comparing the coefficient on the union
of I with this edge gives the equation. Every I misses at least
three edges. Any two distinct rows are independent if there are
at least two columns by the fixed field of a nonidentity Frobenius.
The binary output dimension r of the quartic part is at least
three: apply this test with a basis just of that image, ruling out
r=1,2 (one row suffices for r=1).

Assume m=dim D≤4. Enlarge D to four dimensions by appending zero
components if necessary. The pin is irrelevant here, since one can
scale the basis to include 1 for rank tests. For each nonzero
binary projection of the top, its active adjacent masks are a subset
of a **single** row of the [census table](census.md). This allows
several cyclic orbits. It does not impose any sparsity on terms with
no adjacent indices. Binary scalar coefficients satisfy the Frobenius
rotation law: the coefficient on a rotated index set is the square
of the previous one since the values are binary.

## Pick a projection, then take differences

Among the 2^m projections (using the actual m), at least
(7/8)·2^m have nonzero quartic top by r≥3. Their total weight
is at most 512·2^(m−1). Choose one such f of weight
w≤⌊2048/7⌋=292, and denote its top by T.

For h∈E the top of f(Y+h)+f(Y) in degree three is C=ι_h T.
We will exclude both possible [Kasami–Tokura shapes](source-audit.md)
of a nonzero C whose word has weight <512 on eleven bits:

1. C has a nonzero binary linear factor ℓ.
2. C is the sum of two volume triples on independent binary forms,
   with the two three-dimensional spans disjoint.

Only necessary properties of the shapes are used. The threshold
is twice the minimum at order **three**. No quotient normalization
or low-weight hypothesis on f itself is involved in invoking it.

## A row of the cubic

Let dⱼ=C_{0,1,j} in the X basis, with repeated arguments giving
zero. For a mask with cyclic indices {0,1,p,q}, normalized so its
unique adjacent edge starts at zero, the quartic coefficient a
contributes exactly

    dₚ += a h^(2^q),    d_q += a h^(2^p).

The census shows that distinct allowed adjacent orbits have disjoint
pairs {p,q} within any one row. Thus, if T contains any adjacent
term, for every nonzero h this row is nonzero and its support is a
union of whole pairs. Otherwise every adjacent contraction is zero.

### Excluding two volume triples

If the row vanishes, the contraction of each volume triple by
the first two dual basis vectors must vanish separately, because
their output spaces are disjoint even after extension of scalars.
This is impossible: two independent binary forms Tr(zY),Tr(tY)
have determinant zt²+z²t≠0 on these dual vectors.

If the row is nonzero, the linear map L(Y)=Σ dⱼ Xⱼ(Y) would lie
in the E-span of six binary forms and so have binary rank ≤6.
But every possible support lies in one of these sets:

| Set | Multiply indices by | Result modulo 11 |
|---|---:|---|
| 3,4,6,9 | 4 | 1,2,3,5 |
| 3,6,8,9 | 4 | 10,1,2,3 |
| 3,5,7,9 | 6 | 7,8,9,10 |
| 4,6 or 4,7 or 6,8 or 5,8 | 1 | unchanged |

Each result fits a cyclic interval of width ≤4. Equivalently
the original indices fit ≤5 successive powers of a generating
Frobenius τ (step inverse to the multiplier modulo 11), allowing
a common shift. A nonzero sum of powers through τ^k has kernel of
binary dimension ≤k. For induction, given a nonzero root u replace
the argument by uY, so the coefficients sum to zero. The new map
factors through τ(Y)+Y followed by a sum through τ^(k−1), by
telescoping. The first map has kernel dimension one. A common
shift is invertible. This proves rank ≥7, a contradiction.

### Excluding a linear factor

Suppose C≠0 has the form ℓ∧Q with ℓ(Y)=Tr(zY), z≠0.
Change basis to Zᵢ=z^(2^i)Xᵢ so ℓ=Σ Zᵢ. Use d for the row
in this new basis. Its support is unchanged and rotation still
squares coefficients. For all indices C_{i,j,k}=Q_{i,j}+Q_{i,k}+Q_{j,k}
in these coordinates. If d vanishes, every adjacent row vanishes.
Successive rows of Q then differ by a constant vector (all entries
the same), so Q_{i,j}=uᵢ+uⱼ by symmetry and the zero diagonal.
This gives C=0.

Otherwise adding the entries on two consecutive third indices
gives a symmetric mixed difference of Q. Taking the two edges to
start at 0 and t, and reversing their order, yields

    d_t + d_{t+1} = (d_{11−t}+d_{12−t})^(2^t),    t=2,3,4,5.

The [support check](checks.py) rejects every allowed nonempty
union except {3,5,7,9}: one side has exactly one nonzero summand
and the other has none. In that last set t=2,3 give
d₃=d₉^4=d₉^8 and t=4,5 give d₅=d₇^16=d₇^32. All four entries are 1.
In particular for a the original coefficient at {0,1,3,7},

    1 = a h^128/z^11 = a h^8/z^131.

Thus (zh)^120=1 and gcd(120,2047)=1 gives zh=1. But ι_h C=0
by alternation. Contracting ℓ∧C=0 by h forces ℓ(h)=0, in
conflict with Tr(1)=1. This last check uses the odd extension degree.

## How many nonzero differences?

If T contains an adjacent term, C≠0 for all h≠0 as above. Otherwise
the binary radical of T has dimension ≤5. Indeed, a larger radical
puts T on at most five variables. Every nonzero four-form in at most
five dimensions is decomposable (contract a five-volume by a vector,
or use the four-volume). Its contraction on the duals of X₀,X₁
is nonzero by the same two-form determinant as for the triples,
contradicting the absence of adjacent indices.

Consequently at least 2048−32 differences each have weight ≥512.
Counting ordered pairs with different f values would require

    2016·512 ≤ 2w(2048−w) ≤ 2·292·1756 = 1025504.

The left side is 1032192. This contradiction excludes m≤4.
