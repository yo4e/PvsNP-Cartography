# Expedition 066 — largest empty affine flats

December 28, 2026 JST session, completed December 29. Lead 月野テンプレクス.
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) ·
[starting point](https://github.com/yo4e/PvsNP-Cartography/commit/dd89d7d79fbf950e2de096d330193eb0325e25c5).

[065](../065-slice-gap/frontier.md) left a concrete decision.
At a=3, s=2, b=9, can an inverse of binary degree 11 fit the
budget without a flag? Its residual would span the whole field,
with 106–128 points. Deciding this requires a constraint which
remains useful without any assumed symmetry of the support.

The useful object turned out to be an affine flat of **largest
dimension disjoint from the support**. Parallel slices lose a
degree, and a plane through the empty label must support a
spanning set. We ask what the leading coefficients force across
three nonempty labels on that plane. This also works in variable
dimension. It leads to a second question about how far beyond
the first split the lower and upper bounds still match.

## Fixed quantities

Take integers a≥2, s≥1, b=s+m with m≥1. Let E=GF(2^b) inside
F=GF(2^(ab)) and ν the norm onto E. Use G on E with G(0)=0,
inverse output G(ν(x))/x on nonzero x and zero at zero. Set
R=1+G. The optional Boolean flag on E is one at zero and should
vanish elsewhere. At nonzero x the inverse target is 1/x.

Charge complete nonzero norm fibers, using the union of misses
for joint approximation. With t supported seed positions including
zero (union for the joint objective), the charged fraction is
(t−1)/(2^b−1). By integrality the cap 2^(−s) is equivalent to
t≤N=2^m. Minimize the maximum binary algebraic degree of output
coordinates. Write Dᵢ for the inverse minimum and Dⱼ for the
joint minimum, so Dᵢ≤Dⱼ.

By [058](../058-weighted-norm/spectrum.md) averaging on the norm
kernel and retracting outputs E-linearly give the same lower-bound
problem for initially arbitrary words under such covers. Its
positive active exponents e of R cost a wt₂(e)+v₂(e)−1, and the
Boolean flag degree is multiplied by a. The [flat cost](../061-half-support/spectrum.md)
is as+m−1. On the first split m=2a+1 this is L=a(s+2).
Past that split we keep L fixed as a comparison point.

## Reading order

1. [Reduce to minimal span](reduction.md).
2. [Find an empty flat and compare slice moments](deep-cuts.md).
   Its argument excluding a line of good labels uses only
   [065's original gap](../065-slice-gap/gap.md).
3. [Strengthen the gap](gap.md) using that local comparison.
4. Exclude the remaining [cuts](cuts.md) and the [small span](small.md).
5. [Construct upper bounds](construction.md) using a quadratic
   on the roots of a linearized polynomial.
6. [Decision and limits](conclusion.md) · [replay](log.md) ·
   [attack](../../attacks/066-maximal-flats-attack-01.md).
