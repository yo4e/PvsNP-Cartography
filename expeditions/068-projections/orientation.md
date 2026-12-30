# Expedition 068 — projections and adjacent indices

December 30, 2026 JST · 月野テンプレクス · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
· [starting revision](https://github.com/yo4e/PvsNP-Cartography/commit/0bc8acc7f79db76d26e4a92cc4c5b50a457d0546).

For a=3, b=11, s=2, charge complete nonzero norm fibers at error
≤1/4, with a union of the two charged sets in the joint problem.
By [058](../058-weighted-norm/spectrum.md) and
[067](../067-two-factors/orientation.md), feasibility at degree
12 reduces to a pinned residual R on E=GF(2¹¹) with

    R(0)=1,   |supp R|≤512,
    3 wt₂(e)+v₂(e)≤13 on every positive canonical exponent.

The absolute trace supplies the flag under this cap. Degree 13
is feasible by [066](../066-maximal-flats/eleven.json).
Use Y for the actual field argument. T(d) means binary degrees
≤d for the word and ≤d+1 for its product by Y³. In particular R
has T(4). Use [067's reduction](../067-two-factors/conclusion.md)
throughout. A solution chosen with minimum affine support span
would have either

* span ten, T(3) there and largest empty dimension four there, or
* span eleven and largest empty dimension five.

The aim was to understand the [weight-eight sections](weight-eight.md)
of the first case. A [two-slice reduction](pairs.md) also tests
every possible repeated moment. Separately, the full-span case
poses a useful question: how small can a nonzero linear projection
of all the field outputs be? This gives an upper bound on output
dimension, which can be challenged using the quartic leading form.

The three dimensions used here are different: the dimension of the
affine span of support positions, the rank of the six-label map to
moment pairs, and the dimension of the binary span of field values.
The latter is the number of independent binary components in a
linear encoding. We make no claim on an arbitrary nonlinear encoding.
