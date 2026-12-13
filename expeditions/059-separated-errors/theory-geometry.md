# Geometry of the degree-four witness and a failed structural shortcut

Status: an exact finite construction and written elementary deductions;
novelty unknown. The construction explains the fourteen-success certificate.
It does not establish an asymptotic degree improvement.

## Three affine flats, with dependent factors

Use `E = GF(32) = GF(2)[z]/(z^5+z^2+1)`. Integer labels are binary
coefficient strings in the polynomial basis `1,z,z^2,z^3,z^4`. Define the
binary-linear form

    l_m(y) = parity(m & y).

The ampersand refers to bitwise intersection of these five-bit labels;
all displayed sums of binary forms are in `GF(2)`. Let

    A = (1+l_14)(1+l_22),
    B = l_7 l_16,
    C = l_5 l_25.

Set

    R = A + 3 B + 9 C,              G = 1+R.                (1)

The field labels `1,3,9` are binary-linearly independent. Thus `R(y)=0`
if and only if `A(y)=B(y)=C(y)=0`: nonempty combinations of these three
weights cannot cancel.

Each of `A,B,C` is the indicator of a codimension-two affine flat, with
exactly eight points. Any pair of their two defining forms has combined
rank four, so the pairwise intersections each contain two points. The six
forms have rank five, with their only nonzero relation

    l_14 + l_7 + l_16 + l_25 = 0.

The equations for simultaneous membership in all three flats would give
values `0,1,1,1` to these four forms. Their sum is one, contradicting the
relation. Hence the triple intersection is empty. Inclusion-exclusion gives

    |supp R| = 8+8+8 - 2-2-2 = 18.                          (2)

The origin lies in `supp A`, and lies in neither `supp B` nor `supp C`.
Consequently `R(0)=1` and `G(0)=0`; exactly seventeen nonzero seed points
are reciprocal errors. The fourteen successful labels are

    2, 4, 5, 8, 9, 10, 11, 13, 15, 16, 19, 21, 24, 30.

Taking `Q=A` supplies a pinned quadratic Boolean flag. Its seven nonzero
flag errors are already reciprocal errors. Ten additional nonzero errors
are inverse-only. This displays explicitly the separation of the two error
sets which the previous expedition had not yet searched.

## Exact spectrum

Direct expansion in the stated field, or evaluation at all thirty-two
points followed by unique degree-below-thirty-two interpolation, gives

    G(Y) = 15Y + 9Y^2 + 14Y^3 + 29Y^4 + 22Y^5
           + 5Y^6 + 27Y^8 + 3Y^9 + 31Y^10
           + 3Y^17 + 11Y^18.                              (3)

These are exactly the eleven permitted exponent positions at `a=2,D=4`.
Every coefficient in (3) is nonzero, and the exponents `6,8,10,18` have
weighted cost four. The reciprocal norm lift to `GF(1024)` therefore has
Boolean degree exactly four. Since `A` is a product of two independent
affine forms, its seed degree is two and its norm flag has degree four.
The norm fiber size is thirty-three, so the actual joint wrong-address
count is `17*33=561` out of 1024; the origin is correct. The nonzero-input
error density is `17/31`, strictly above one half.

There are six factors in (1), spanning five binary forms. The independent
factor hypothesis in the earlier r-product obstruction is therefore not
satisfied: that result for three products requires six independent forms.
Nor is (1) within the earlier two-product ansatz. Thus the new certificate
is consistent with the previous obstruction and identifies exactly how
that restricted construction class is enlarged.

The same affine-flat incidence pattern with extra unused binary variables
would have support density `9/16`. Such padding does not prove that the
weighted univariate spectrum in (3) survives in larger fields. It supplies
only a support calculation and remains too inaccurate for the one-half
precision target.

## A scalar-component counting constraint

Let an arbitrary vectorial quadratic residual `R : GF(2)^5 -> V` take
values in a binary vector space. Let `L` be the binary space of its scalar
components, so `r=dim L` equals the dimension of the binary span of its
values. Write `S=supp R`. Each point of `S` has a nonzero output and is detected by exactly
`2^(r-1)` elements of `L`. Therefore

    sum_(f in L, f != 0) wt(f) = 2^(r-1) |S|.              (4)

If `|S| <= 16`, all nonzero scalar components have weights in `{8,12,16}`:
these are the nonzero weights at most sixteen of Boolean quadratics on five
bits. One way to see the weight list is to put the polar alternating form
in pairs. If the affine part is nonzero on its radical the function is
balanced; otherwise its nonzero Walsh sum has magnitude `2^(5-t)`, where
its polar rank is `2t` with `t=0,1,2`. The resulting quadratic weights are
`0,8,12,16,20,24,32`.

Let `n_12,n_16` count components of weights twelve and sixteen. Substitution
in (4) gives

    8(2^r-1) + 4 n_12 + 8 n_16 <= 8*2^r,
    n_12 + 2 n_16 <= 2.                                   (5)

A weight-sixteen scalar component must exhaust `S`. If `R(0)=1`, this
component is one at the origin and hence is a pinned flag. The already
excluded weight-sixteen flag case would exclude such a candidate. It leaves
at most two weight-twelve scalar components and all remaining components
of minimum weight eight. Equation (5) is a useful necessary condition,
not a classification of all such residuals.

For the actual eighteen-point residual (1), `r=3`. Its seven nonzero scalar
components have weights `8,8,8,12,12,12,12`; equation (4) reads
`3*8+4*12=4*18`. The three minimum-weight components can be taken as the
flats `A,B,C` themselves.

## Skeptic: an attractive classification is false

An attempted shortcut was:

> If a vectorial quadratic on five bits has support at most sixteen and
> no balanced scalar component, then its support lies in an affine
> hyperplane or its output span has dimension at most two.

This is false. In five independent bits take the three-coordinate map

    H = (x1*x2, x3*x4, x1*x3).                             (6)

Its support has sixteen points. The three component supports each have
size eight, their pair intersections have sizes two, four and four, and
the triple intersection has size two. The seven nonzero scalar components
of (6) have weights `8,8,8,8,8,12,12`, so none is balanced. Its output span
has dimension three. In binary integer labels with `x1` the low bit, its
support contains `3,7,11,19,5,12`. Subtracting the first point gives
`4,8,16,6,15`, five independent vectors; hence the support has full affine
span and lies in no affine hyperplane.

The pin does not repair the shortcut. Translate any point with
`(x1,x2,x3,x4)=(1,1,0,0)` to the origin and identify the corresponding
nonzero output vector with the field element one. Translation preserves
degree, weights and affine-span dimension. The residual is now pinned at
one and still contradicts the proposed classification.

The example is not asserted to meet the forbidden-coefficient conditions
of the inverse problem. In fact, assigning independent nonzero field
weights to the three products makes their alternating matrix on the four
active binary forms nondegenerate: its Pfaffian is the product of the
weights on `x1*x2` and `x3*x4`. The same three-row isotropic-space argument
as in 058 forces one forbidden high-position coefficient. This explains
why it need not contradict the exact finite exclusion. A complete
classification with this spectral condition has not been proved here.

Lesson: the scalar weight-count identity is useful but does not justify a
rank-two reduction. The finite optimum rests on the exhaustive exact search
and replay, not on this failed structural shortcut.

## Reproduction

Run `python expeditions/059-separated-errors/check_geometry.py` from the
repository root. The standard-library checker implements its own field
arithmetic, interpolation, additive ANF transform and binary rank. It
reconstructs (1), matches every canonical coefficient in (3), verifies the
flat incidences and pins, and replays the counterexample including its
forbidden quadratic coefficients. Its exact output is
[geometry-results.json](geometry-results.json). Ordinary and optimized
Python runs produce identical output. The lifted degrees in this small
checker are computed using the proved spectral identity; the separate
whole-field replay evaluates the actual 1024-address lift.
