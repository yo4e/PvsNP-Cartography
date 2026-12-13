# The first separated-error gap is closed

Approved December 12, 2026 JST session. At `a=2, b=5`, a reciprocal and
zero flag of common Boolean degree at most four can be correct on at most
**14 of the 31 nonzero norm fibers**. An explicit pair attains 14. The exact
minimum number of bad fibers is therefore **17**. In particular, the
previously open common-degree minimum at nonzero-input error at most one
half is **five**, for the complete norm-cover model.

The optimum is an exact finite computation with an explicit coverage
argument and two distinct exhaustive implementations. The broader
free-flag statement below is a written mathematical deduction. Neither is
new Lean verification; novelty remains unknown.

## The zero flag is often available at the same degree

For `F=GF(2^(ab))`, `E=GF(2^b)`, `a,b>=2`, write a norm reciprocal as
`U(x)=G(N(x))/x` away from zero, with both `G(0)=U(0)=0`. The exact spectrum
from 058 assigns the exponent `e` the cost

    a wt_2(e) + v_2(e) - 1.

If `deg U<=D`, choose a fixed binary-linear functional `lambda` fixing one
and set `P=lambda(1+G(N(x)))`. This flag is pinned correctly, adds no inverse
error fibers, and has degree at most

    a floor((D+1)/a).

Consequently, for **every fixed complete norm cover**, inverse-only and
joint feasibility coincide whenever `D` is not congruent to `a-1` modulo
`a`. This also equates the optimized cover sizes at these caps. At the
exceptional caps, an extra degree always suffices, and exact inversion at
`D=ab-1` shows that this extra degree is sometimes necessary.

For `a=2,D=4`, the flag therefore imposes no additional degree restriction
on the inverse. Separately supported errors were a necessary freedom in the
search, but they do not create a new degree-four possibility above the
inverse optimum. [Proof and quantifiers](theory-free-flag.md)

## Exact finite exclusion and attainment

The permitted seed polynomial is precisely

    G(Y)=sum_(e in A) c_e Y^e,
    A={1,2,3,4,5,6,8,9,10,17,18},     c_e in GF(32).

An E-linear retraction from GF(1024) to GF(32) fixes one, retains old
successes and cannot add exponent positions. Thus these 11 unrestricted
field coefficients also cover initially ambient-field-valued seeds.

If such a seed succeeded at 15 or more nonzero points, a projected pinned
quadratic flag would have support at most 17 including zero. The possible
quadratic weights force its support to be 8, 12 or 16. All 32,768 pinned
quadratics were enumerated; the relevant 23,622 flags form 762 scalar
orbits. Every 15-point subset of every representative's zero set was tested.
There are **9,151,616 flag-indexed subsets**, all infeasible. This is an
incidence count; a success set can occur under more than one flag.

The first implementation uses GF(32) elimination with justified prefix
pruning and exact completion counts. The second explicitly visits every
subset, expands the 11 field coefficients into 55 binary variables, and
uses GF(2) elimination with independently constructed additive-coordinate
orbit representatives. Both exclude all candidates. Positive interpolation
and contradiction controls guard the elimination routines.

At 14 successes, the search returns explicit coefficients. In
`GF(32)=GF(2)[z]/(z^5+z^2+1)`, using integer polynomial-basis labels,
one seed has coefficients

    [15,9,14,29,22,5,27,3,31,3,11]

in the exponent order above. A separate polynomial-basis Python checker
evaluates 173 retained attaining witnesses on all 1,024 inputs of
`GF(1024)=GF(2)[z]/(z^10+z^3+1)`. Additive Möbius transforms give inverse
and flag degree four. Each has 17 bad fibers, or 561 nonzero ambient
addresses because a fiber contains 33 elements. The origin is correct.

The previous degree-five Boolean erasure witness was also replayed: it has
11 bad fibers and inverse/flag degrees five/four. It supplies a stronger
upper witness than the 15-fiber half-error requirement, but its 11 misses
are **not** asserted to be the unrestricted degree-five optimum.
[Finite statement, coefficients and reproduction](finite.md)

## The attaining example explains a real effect

The degree-four witness is the residual sum of three differently weighted
products of binary affine forms. Each product is supported on eight seed
points; pairwise intersections contain two points, and the triple
intersection is empty. The three weights are binary independent, so the
residual support is their 18-point union, including zero. One product is a
valid flag, while ten additional nonzero fibers are inverse-only errors.

This is outside 058's two-product construction. Weighted errors do improve
on every Boolean erasure seed at degree four, where the only Boolean seed
is zero. Their best attainable success still remains below one half. The
example demonstrates a genuine mechanism without meeting the desired
precision. [Geometry and failed classification shortcut](theory-geometry.md)

## Decision and next frontier

Park the `a=2,b=5,D=4` route to half-error precision: separating the errors
does not rescue it, and the finite optimum is now exact. Retain the
free-flag lemma to remove redundant flag searches at nonexceptional caps.
Retain the three-product witness as a concrete example of weighted
cancellation beyond the previously excluded two-product family.

The next scientific target is a dimension-independent tradeoff between
weighted spectrum, scalar-component geometry and simultaneous field-symbol
success. In particular, can many dependent affine-flat products cancel
expensive coefficients while keeping their union sufficiently small and
their description succinct? A larger census is useful only if it
discriminates a proposed mechanism. A tempting low-support classification
already fails on an explicit rank-three counterexample, which is preserved
in [the graveyard](../../graveyard/059-separated-error-shortcuts.md).

The growing-parameter region `a<b-s-1`, including the earlier
square-root-precision family, remains open. So do the general
`O(d+log k)` verifier converse and machine-image realization in
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40). The aligned
full-proof degree from 055 remains `O(k^(3/4) log k)`.
[Execution and internal review](log.md) · [Sources](source-audit.md) ·
[Barrier audit](barrier-audit.md)
