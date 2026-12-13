# When the zero flag is free

Status: written internal deduction; novelty unknown. This note supplies a
mathematical reduction for the finite target. It is not a formal proof-assistant
artifact or an asymptotic P-versus-NP result.

## Setting and quantifiers

Let `E = GF(2^b)` be a subfield of `F = GF(2^(ab))`, with `a,b >= 2`.
Write `nu = (2^(ab)-1)/(2^b-1)` and `N(x) = x^nu`. An inverse seed is an
arbitrary map `G : E -> F` with `G(0)=0`; write its canonical polynomial as

    G(Y) = sum_(e=1)^(2^b-1) c_e Y^e.

The reciprocal lift is pinned by `U(0)=0` and is
`U(x)=G(N(x))/x` for `x != 0`. Its Boolean degree is the maximum degree
of its binary output coordinates. A Boolean zero flag is pinned by
`P(0)=1` and must vanish outside the charged nonzero cover. The inverse
and flag error sets of an arbitrary joint pair may differ; the stronger
no-additional-errors property below is a conclusion of our construction.

For a prescribed set `S subset E*`, feasibility means correctness outside
**the complete cover** `N^(-1)(S)`. There is no restriction on wrong output
values inside that cover. An initially noninvariant reciprocal is included
by weighted averaging over the odd norm kernel, exactly as proved in
[058, spectrum](../058-weighted-norm/spectrum.md). Averaging preserves the
cover, though it need not preserve the number of individual actual errors.

## Projection lemma

Suppose `deg_2 U <= D`, where `D` is a nonnegative integer. There exists a
Boolean norm flag with no additional bad fibers and with degree at most

    B_a(D) = a floor((D+1)/a).                              (1)

The zero seed is handled separately: the constant flag `P=1` has degree
zero and all nonzero inputs are already reciprocal errors.

For a nonzero seed, the exact weighted spectrum from 058 gives, for every
nonzero coefficient,

    a wt_2(e) + v_2(e) - 1 <= D.

Since `v_2(e) >= 0`, the ordinary Boolean degree `d` of the seed satisfies

    d = max_(c_e != 0) wt_2(e) <= floor((D+1)/a).            (2)

Choose **one fixed** binary-linear map `lambda : F -> GF(2)` with
`lambda(1)=1`. Such a map exists because `1` is a nonzero vector over
`GF(2)`. Set

    Q(y) = lambda(1+G(y)),             P(x) = Q(N(x)).

The map `lambda` is linear, so `deg_2 Q <= d`. The norm lift multiplies
canonical exponent weights by exactly `a`; thus
`deg_2 P = a deg_2 Q <= a d`, proving (1). The equality for the lift is
valid for the constant polynomial as well (both sides are zero).

The pin is `Q(0)=lambda(1)=1`. If a nonzero seed is successful, then
`G(y)=1` and `Q(y)=0`. Consequently

    { y != 0 : G(y) != 1 or Q(y) != 0 }
       = { y != 0 : G(y) != 1 }.                           (3)

A projection can erase some flag errors, but cannot create a new joint
error. No hypothesis that `G` is Boolean-valued is used. The claim concerns
projection **before division**; projecting the reciprocal to a bit would
not preserve the weighted degree and is not the operation performed here.

## Exact equivalence at all but one residue class

Write `D=at+r`, with `0 <= r < a`. Then

    B_a(D) = at       if r <= a-2,
             D+1     if r = a-1.

Therefore, whenever

    D is not congruent to a-1 modulo a,                    (4)

a reciprocal of degree at most `D`, correct outside a given complete norm
cover, exists **if and only if** a joint reciprocal-and-flag pair with the
same degree cap and the same cover exists.

The forward implication is the construction above; the reverse implication
forgets the flag. This is an equivalence for each fixed cover, not merely
an equality after optimizing over all covers. It also implies equality of
the minimum numbers of missed fibers and equality of the feasibility sets
under any allowed family of complete norm covers. If an original reciprocal
is noninvariant, first average it as specified above; the resulting cover
remains the same.

The `D+1` exceptional-tier allowance is sharp as a universal statement.
At `D=ab-1`, the exact inverse is feasible with no errors and is pinned at
zero. A flag with no errors is the delta function at zero, whose Boolean
degree is exactly `ab=D+1`. Thus one cannot claim a free flag at every cap.
This example proves sharpness of the universal extra-one statement; it does
not assert that every exceptional cap in every parameter set incurs a cost.

For a distribution over complete-cover witnesses, the construction is applied
to each draw using the same fixed `lambda`; it does not depend on the tested
input. Equation (3) preserves every draw's fiber errors. Thus the equivalence
under (4) also preserves expected cover size or any pointwise guarantee
already supplied by norm-family randomization. This does not convert an
arbitrary nonsymmetric actual-error promise into a complete-cover promise.

## The first gap

For `a=2,b=5,D=4`, condition (4) holds. The allowed seed exponents are

    A_4 = {1,2,3,4,5,6,8,9,10,17,18}.

They all have binary weight at most two. A joint pair with at most
15 missed nonzero fibers exists exactly when a seed

    G(Y) = sum_(e in A_4) c_e Y^e,     c_e in GF(32),

satisfies `G(y)=1` at at least 16 nonzero seed points. Coefficients in the
ambient field do not enlarge feasibility, because an `E`-linear retraction
`F -> E` fixing `1` retains successes and can only remove coefficient
positions. This is the retraction from 058 and is distinct from the binary
projection used to produce the flag.

Equivalently, the polynomial `R=1+G` has constant coefficient one and at
least 16 roots in `GF(32)*`, while its possible positive exponents belong
to `A_4`. Its ordinary univariate degree is at most 18. The elementary
univariate root bound alone therefore does not exclude 16 roots; this is
why the finite rejection supplies additional information.

The exhaustive cover calculation determines an exact optimum of seventeen
missed nonzero fibers at this cap: no seed has fifteen or more successes,
and a seed with fourteen successes is supplied by the
[three-flat witness](theory-geometry.md). This note establishes why that
finite conclusion has the same meaning for inverse-only and joint witnesses. It does not elevate finite
rejection at `b=5` to a statement for larger seed dimensions.

## Adversarial checks on scope

* A Boolean projection of `G` can enlarge the degree of the **reciprocal**.
  Here it is used only for the un-divided flag, where the degree bound follows
  from ordinary Boolean degree.
* The output functional is fixed before an input is queried. It is not an
  input-dependent selection from several candidate flags.
* The exceptional residue class is material: exact inversion at
  `D=ab-1` refutes the unqualified free-flag claim.
* The origin is pinned throughout. Omitting it would allow the identically
  zero flag and destroy the intended zero-test problem.
* For nonsymmetric input words, averaging may expand errors inside the
  charged cover. Only complete-cover feasibility, not arbitrary actual-error
  cardinality, is claimed.
* The finite target permits all 11 field coefficients independently. It is
  not restricted to Boolean masks or sums of two weighted binary products.
