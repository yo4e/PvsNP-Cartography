# Expedition 065 — a gap for slices of the residual

December 27, 2026 JST. Lead 月野テンプレクス.
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) ·
[Starting commit](https://github.com/yo4e/PvsNP-Cartography/commit/2e66c9f5b34a8edd582fbe1b7bf9baa353eb6417).

## Decision to make

[064](../064-erasure-curve/conclusion.md) found a joint construction in
every dimension at a=2. Does the gain persist at a=3, s=2?
On the proposed eight-space, the [51-term space](../064-erasure-curve/space.md)
must admit a pinned combination zero on at least 128 of 256 points.
We test this without a block assumption. Separately, can a flag share
the error budget on an arbitrary support? This second question has
a useful extra constraint even when the inverse support is unknown.
A flag with exactly the maximum weight must cover the entire residual.

## Model and inherited results

Fix integers a≥2, s≥1. Write m=2a+1, b=s+m, N=2^m, L=a(s+2).
Use E=GF(2^b) inside F=GF(2^(ab)), and the field norm ν from F to E.
A seed G on E with G(0)=0 gives the word G(ν(x))/x for x≠0,
zero at zero. Put R=1+G. The optional Boolean flag Q on E satisfies
Q(0)=1. On nonzero inputs the targets are 1/x and Q(ν(x))=0.
Charge whole nonzero norm fibers, taking the union for the joint
question. If t counts positions of supp R, or of supp R ∪ supp Q
for a pair, **including zero**, the fraction is (t−1)/(2^b−1).
By integrality it is at most 2^(−s) exactly when t≤N.

Minimize the maximum binary algebraic degree among output coordinates.
[058](../058-weighted-norm/spectrum.md) gives kernel averaging and
an E-linear retraction fixing the targets. This suffices for lower
bounds even on initially arbitrary words under a complete-fiber cover.
We may work with E-valued R. The flag costs a deg Q, and each active
positive canonical exponent e of R costs a wt₂(e)+v₂(e)−1.
[061](../061-half-support/spectrum.md) gives the lower bound L−1
even without a flag. Taking R=Q equal to the indicator of an m-space
through zero attains L. [062](../062-odd-top/parity.md) attains L−1
for odd s, including s=1. For a=2 and s≥2 use 064.

## Lower cap in the remaining cases

Take a≥3, even s≥2. Feasibility at L−1 requires

    R(0)=Q(0)=1,   deg Q≤s+1,   |supp R ∪ supp Q|≤N,
    a wt₂(e)+v₂(e) ≤ a(s+2)  for all active e>0 of R.

Omit Q throughout for the inverse alone. By
[062](../062-odd-top/geometry.md), R and YR on E both have binary
degree ≤s+2, with Y denoting the actual field argument. Adding YB
for any E-valued B of degree ≤s+1 is free, meaning that it preserves
the cap and the pin. Support must be recounted after such a change.
No periodic set of size ≤N can cover supp R. A Boolean R is excluded
by 062 at this parity. We also use the
[forbidden moments](../063-flat-flag/transport.md) to distinguish
the full weighted cap from a bound on ordinary binary degree.

All spans, dimensions and flats are over the binary field unless
specified. Coordinates may be adapted to subspaces for ordinary
degree and weight. The exponent cap is always evaluated with the
original field structure. [Outcome and reading order](conclusion.md).
