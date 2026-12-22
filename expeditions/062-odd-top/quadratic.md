# A quadratic flag can force a scalar inverse

Internal derivation, novelty unknown. We use the same notation as in
[the decomposition](geometry.md), with a≥3 and s≥2. Set

    n=m+1=2a+2 ≥ 8,     M=2^m,     d=s+2.

Let V be an n-dimensional binary subspace of E. Suppose the joint
flag on E is zero outside V, and is a pinned Boolean quadratic Q
on V whose alternating polar form has binary rank at least six.
In fact the quadratic degree bound on V follows automatically from
support in V and flag degree at most s+1, by factoring the s−1
defining affine indicators. Assume the joint support budget M and
the inverse cost cap ad−1. Use the E-valued residual R after linear
retraction, and write Y for the identity map on E.

Then an improving **Boolean** residual of degree ≤s+1 exists with
the same flag and joint budget. This implication permits different
inverse and flag supports. In fact the flag must have full polar
rank n, and the actual support of R must be contained in that of
the flag. The argument does not decide all possible flags. In
particular it leaves a=2 and polar rank at most four outside its
scope.

## How many off-flag errors are possible?

Write 2h for the polar rank and Z for the support of Q in V.
Then |Z| ≥ M−M/2^h. To see this, square the sum of (−1)^Q on V
and use pairs y,y+u. The sum over y vanishes unless u is in the
radical of the polar form, and then it is ±2^n. The square is
at most 2^(2n−2h), proving the bound. On the radical Q(u)+Q(0)
is linear. If |Z|<M this linear function is zero, since a radical
direction on which it is one would exchange the two levels of Q.

By the joint budget at most M/2^h ≤ M/8 points of supp R lie
outside Z. Both R and YR have degree ≤d by the odd top condition.
If a support point lies outside V, take an affine hyperplane
through that point disjoint from V. On this hyperplane a nonzero
restriction of R has support at least 2^(b−1−d)=M/8. Equality is
impossible here and in the analogous minimum argument below. An
E-valued minimum word must be a nonzero constant on its support,
since each nonzero binary component has at least that minimum and
so occupies the entire support. The same would hold for YR if
nonzero there. Even if YR were zero throughout, the ratio Y would
then be constant on a set of more than one point. Thus R is
supported in V.

In adapted coordinates a word supported in V is the product of
the s−1 affine indicators with its restriction to V. The degree
of a nonzero word therefore drops by s−1 on restriction. Thus
f=R|V and Yf have degree at most three. Put g=(1+Q)f. The words
g and Yg have degree at most five on V and combined support of
size at most M/2^h. For h≥4 this is at most their minimum
2^(n−5)=M/16, so the same ratio argument gives g=0.

## The rank-six case

Suppose h=3 and g is nonzero. Now g and Yg have combined support
at most twice that minimum. Their binary component code is the
span of all binary linear projections of (g,Yg). Its dimension
is the binary rank of the output values. The nonzero pairs are
distinct because their ratios recover Y. There are at least
M/16 ≥ 8 such pairs, so the rank is at least four. By the
[twice-minimum lemma](../061-half-support/twice-minimum.md)
the support is contained in a codimension-four affine flat W
of V. Both g and Yg are affine on W by the same factorization
argument.

In coordinates tᵢ on W write Y=y₀+∑ yᵢtᵢ and g=g₀+∑ gᵢtᵢ.
The yᵢ are binary independent. Vanishing quadratic terms of Yg
give yᵢgⱼ=yⱼgᵢ for every pair, so g is a constant plus a scalar
multiple of Y there. It misses at most one point of W. Hence Q
vanishes on all of W, since a nonzero quadratic restriction has
weight at least 2^(n−6)>1. We have |Z|<M as g is nonzero.

The direction space of W is totally isotropic for the polar form
of Q. In the six-dimensional quotient by its radical that direction
space projects to dimension at most three, since a totally isotropic
space lies in its orthogonal complement. Thus it meets the radical
in dimension at least n−4−3 ≥ 1. Every nonzero vector there is a
common additive period of Z and W. Moreover

    |Z ∪ W| = |Z| + M/8 ≤ M.

For this last inequality, |Z|<M forces |Z|=M−M/8. Indeed in the
character sum computation all radical directions contribute +2^n
when Q(u)=Q(0) on the radical. The cover Z ∪ W contains supp R,
contradicting the [period obstruction](geometry.md#periods-split-the-summands-and-force-expansion).
This eliminates g≠0 also when h=3.

Now in every case supp R ⊆ Z. If the radical has positive
dimension it has dimension at least two by even parity of n and
the alternating rank. Some nonzero radical direction annihilates
the linear function Q(u)+Q(0), hence is a period of Z, again
impossible. Thus Q has full rank.

## Removing the cubic part

Work in the graded space of Boolean polynomials on V over E.
In binary coordinates the degree-j part is identified with the
j-th exterior power of the space of E-valued linear forms. Indeed
in the top product any repeated coordinate drops the degree, and
signs disappear in characteristic two. Write ω for the cubic
part of f, B for the quadratic part of Q and y for the nonzero
linear form Y|V. As Yf has degree ≤3 and Qf=f, we have

    y ∧ ω = 0,       B ∧ ω = 0.

In a basis beginning with y the first relation gives ω=y∧η.
Reducing the second relation modulo the line spanned by y yields
an equation on the exterior powers of the quotient of the space
of linear forms,

    B̄ ∧ η̄ = 0.

The rank of B̄ is at least n−2 ≥ 6. A change of basis preserves
the rank n of B over E, and dropping one row and column loses
at most two.

For any alternating two-form of rank at least six over E the
kernel of wedging it with another two-form is precisely its own
span. Choose a basis writing the form as the sum of at least
three disjoint pairs, with any remaining basis vectors unused.
For a coefficient of the second form on a non-designated pair,
choose a designated pair disjoint from it. In the resulting
four-set the chosen designated pair is the only full designated
pair, so the coefficient must vanish. For two designated pairs
their four-set forces their two coefficients to agree. Conversely
the square of a two-form is zero here in characteristic two.

Thus η̄=c B̄, and ω=c y∧B. The word R+cY 1_V Q is supported
inside Z and has degree at most two on V, hence at most s+1 on
E. Its pin remains one, and subtracting the free summand cY 1_V Q
preserves the prescribed cap. By [061](../061-half-support/spectrum.md)
this replacement is Boolean. No inference about the rank of an
original unaveraged inverse word is needed.
