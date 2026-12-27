# At least 26 nonzero subfield lines

Take a=3, s=2, b=9 and R on E=GF(512), with pin R(0)=1,
under the weighted inverse cap 11. This argument does **not**
assume eight-space support. Partition E* into 73 punctured lines
over GF(8), each a multiplicative coset of the seven-element group.
At least 26 of the line sums of R are nonzero. In particular,
a support invariant under these scalars would contain at least
1+7·26=183 positions including the pin. Such a support cannot
meet the 128 budget. Partial lines are still possible.

## Pass to a cyclic set

Write R(Y)=Σ cₑYᵉ in canonical form. Sum R(uY) over all nonzero
u of GF(8). The seven copies of the constant add to 1 in
characteristic two. Only exponents divisible by seven survive.
Since the map Y ↦ Y⁷ has exactly those seven elements as kernel
on E*, the 73 line sums are the values of

    P(Z)=1+Σ c₇ⱼ Zʲ

on the group of 73rd roots of unity. From the cap, the possible
exponents are

    Ω={0,1,2,3,4,5,6,7,8,10,11,12,14,15,19,20,21,23,24,
        28,37,38,39,40,46,47,55,56}.

If deg P≤47 then the ordinary root bound gives at least 26
nonzero values. If deg P=56 with all other indices ≤28, multiply
by Z¹⁷ on the group and reduce exponents modulo 73. The result
has nonzero constant coefficient and degree at most 45, also enough.

## Triangular certificates for the eight other cases

The remaining cases are deg P=55, or deg P=56 with second-largest
nonzero index t in {37,38,39,40,46,47,55}. For each, let Ω′ be
Ω with impossible higher or intermediate indices deleted. If e
is a known nonzero index (including 0), then for 0≤i<9 and
0≤j<73 the function

    Z^(j−2ⁱe) P(Z)^(2ⁱ)

on the group has nonzero coefficient at j and can have coefficients
only at j+2ⁱ(r−e) modulo 73 for r in Ω′. Squaring is a field
automorphism and the index map is injective. The support of this
function lies inside the support of P.

The [eight lists](lines.py) each give 26 triples (e,i,j). In
the listed order, every pivot column j is distinct and no later
pivot belongs to the current possible coefficient set. Thus these
26 functions are linearly independent by a triangular minor of
their coefficient matrix. Polynomial representation in degree
below 73 is unique on the group. The space of functions supported
where P is nonzero therefore has dimension at least 26, as claimed.

The lists came from exploratory searches keeping many future
columns available, with varied tie orders, plus a bounded breadth
search for the case (56,40). There is no assumption of search
completeness or optimal rank. The static checker uses integer
arithmetic only and validates every pivot and case directly.

    python3 -B lines.py > /tmp/lines65.txt
    cmp lines.txt /tmp/lines65.txt

[Recorded checks](lines.txt). No result for arbitrary subsets
of the individual lines follows just from their count.
