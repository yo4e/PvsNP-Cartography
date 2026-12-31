# Expedition 069 — the last ten-space

January 1, 2027 JST · 月野テンプレクス · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
· [base revision](https://github.com/yo4e/PvsNP-Cartography/commit/b4fa654ce39d08d992eb09b4ceb78271b42c0b3c).
This is the session authorized after the December 31 nightly request.

## The decision

At a=3, b=11, s=2, consider binary algebraic degree on GF(2³³).
The reciprocal is pinned to zero at zero. The joint question adds a
Boolean zero flag pinned to one there and minimizes the larger degree.
Cover the nonzero errors (their union for the joint question) by
whole fibers of the norm to E=GF(2¹¹), at rate ≤1/4.

By [058, equations 1–3 and the averaging and retraction argument](../058-weighted-norm/spectrum.md),
a reciprocal of degree ≤12 under this charge would give a word
R on E with values in E satisfying

    R(0)=1,     |supp R|≤512,
    3 wt₂(e)+v₂(e) ≤ 13 for every positive canonical exponent.

The 512 includes zero, since at most 511 of 2047 nonzero fibers
can be charged. The reciprocal on nonzero inputs after averaging
is (1+R(N(x)))/x. A [known upper example](../066-maximal-flats/eleven.json)
costs 13 even with the flag.

## Inputs from the previous two sessions

Assume feasibility at 12 and choose R with least affine support
span. We use the following **internal candidate** inputs.

* [067](../067-two-factors/conclusion.md) reduces the span and
  largest internal empty dimension to (10,4) or (11,5). In
  particular the exact quartic degree uses the [066 comparison](../067-two-factors/ten.md).
* [068](../068-projections/conclusion.md) excludes (11,5) and
  [requires at least five output dimensions](../068-projections/quartic.md)
  in either branch. Its [joint Frobenius census](../068-projections/census.md)
  and the [external low-weight theorem](source-audit.md) are real
  dependencies. We do not need the injectivity of the label moments.

This leaves an affine ten-space H within E, and F=R restricted to
H. Write S=supp F and s₀=|S|≤512. No affine five-flat in H is
empty. Write T(d) for binary degrees ≤d on the word and ≤d+1
on its product with Y³, with Y the actual position in E. The cap
gives T(4) on E because every weight-four exponent contains a bit
of index zero or one. Factoring out the outside indicator gives
T(3) on H. The dimension m of the binary span D of the values
of F is at least five.

In fact the new argument uses **only** these ten-space conditions,
without a pin or further checks of the cap. A projection means a
word λ(F) for λ a binary linear functional on D. There are
2^m−1 nonzero projections. Choose one of minimum weight w.
Averaging gives w≤⌊512·16/31⌋=264. All weights are divisible
by eight: expand the XOR of cubic monomials over the integers.
Products of one, two and three monomials occupy multiples of
128,16 and 2 points, with respective coefficients 1,−2,4.
Longer products have coefficients divisible by eight.

Read [flat bounds](seven.md), [projection cuts](cuts.md),
[the balanced half](balanced.md), [the opposite half](opposite.md)
and [the decision](conclusion.md). The main claims here are finite
and restricted. The coding and character arguments concern the
verifier component, without a circuit or complexity separation.
