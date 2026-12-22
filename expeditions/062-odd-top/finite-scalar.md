# The first Boolean boundary and the cost of moving the pin

**Finite evidence.** At a=s=2, b=7, cap seven, the smallest support
of a Boolean R with R(0)=1 is **36**, attained by 24,130 words. A
minimum example is

    R(Y) = 1 + Tr(Y^19 + Y^5 + Y).

Thus at most 92 of the 127 nonzero seeds succeed. Precision 1/4
requires at least 96 successes. This excludes the scalar branch,
and [061](../061-half-support/spectrum.md) also excludes a gain with
higher output rank and seed degree ≤3. The census by itself does
not cover vector-valued seeds of degree four, or decide flag feasibility
for those seeds. Novelty unknown. No formal verification.

## Coverage

Work in E=GF(128). Use the absolute trace to GF(2). Write the
canonical polynomial of R on **all** of E, with constant coefficient
one. The other coefficients are those of G=1+R. Booleanity gives
R²=R as functions, so the coefficients follow the squaring operation
around each doubling orbit of positive exponents mod 127, keeping
127 as its own positive representative. Every term around a nonzero
orbit must obey 2 wt(e)+v₂(e) ≤ 8. The surviving orbits are

| Representative | All exponents |
|---|---|
| 19 | 19, 25, 38, 50, 73, 76, 100 |
| 21 | 21, 37, 41, 42, 74, 82, 84 |
| 5 | 5, 10, 20, 33, 40, 66, 80 |
| 9 | 9, 17, 18, 34, 36, 68, 72 |
| 1 | 1, 2, 4, 8, 16, 32, 64 |

Both programs recompute this filter. Each orbit has length seven, so
one arbitrary E coefficient c at its representative e determines the
term Tr(c Y^e). Disjoint orbits and uniqueness of interpolation give
exactly 128⁵ pinned words, including the constant one.

Scaling Y by λ in E* preserves support size and pin. It sends c to
c λ^e. As 127 is prime and no representative is divisible by 127,
there is a unique scaling setting the first nonzero c to one.
Every nonconstant normalized word therefore accounts for 127 words,
even when several coefficients are nonzero.

## Countercheck on the pin

The histogram has 127 entries of weight 100 and no weights strictly
between 100 and 128. By complementation the minimum **nonzero**
weight with reversed pin R(0)=0 is 28. One such word is

    H(Y) = Tr(Y^19 + Y^21 + Y^9 + Y).

Translating one of those 28 points to zero looks promising. It fails
for a reason that also applies beyond this census.

Take any a,s≥2, m=2a+1, b=m+s and q=2^b. For a Boolean word of
cap a(s+2)−1 the exponent e₀=q−2^m has cost one too high. An exponent
of weight s+2 is impossible because all its rotations would have to
be odd and s+2<b. Larger weights already exceed the cap. Among strict
bitwise supersets of e₀, the only possible active exponent is

    e* = e₀ + 2^a.

Indeed the added bit must split the 2a remaining zeros into two cyclic
gaps each at most a, since the cost bound applies to all rotations.
Any nonzero word with at most 2^m points of support has at least e₀
roots. Its degree is therefore at least e₀, and every exponent in
[e₀,q−1] contains the s high bits of e₀. Consequently c(e*)≠0.

In the translate R(Y+t), the coefficient of Y^e₀ is precisely
c(e*) t^(2^a). This follows by expanding each monomial as a product of
distinct powers (Y^(2^j)+t^(2^j)). No reduction is needed. Any nonzero
translation violates the cap, including every translation that moves
a point of H's support to zero. This obstruction alone does not
exclude a different, already pinned word in larger fields.

## Reproduction and checks

Run in this directory with C++20 and Python 3.10+ with NumPy.
The local runs used g++ 14.2.0, Python 3.12.16 and NumPy 2.3.5.
There is no randomness.

```sh
g++ -std=c++20 -O3 -Wall -Wextra -Werror finite-scalar.cpp -o /tmp/finite-scalar
/tmp/finite-scalar > /tmp/finite-scalar.json
cmp /tmp/finite-scalar.json finite-scalar.json
python3 finite-scalar-replay.py
```

The [C++ implementation](finite-scalar.cpp) packs each table into two
64-bit words over the polynomial basis T^7+T+1. It visits 270,549,122
normalized tables and records the [full histogram](finite-scalar.json)
with multiplicities. Total 34,359,738,368.

The [second implementation](finite-scalar-replay.py) uses T^7+T^3+1
and different orbit representatives in a different order. Both
implementations verify that the chosen generator visits every nonzero
element once. The replay normalizes only the nonlinear coefficients
and applies a Walsh transform over the additive coordinates for every
linear correction. For a trace sum f and a binary linear form l,
the support of 1+f+l has size (128 + ∑_x (−1)^(f(x)+l(x)))/2.
All intermediate Walsh magnitudes are at most 128, within int16.
The pure linear case contributes one weight 128 and 127 weights
64. The replay checks all bins, the stored witness in its original
basis and the reversed-pin control. Expected stdout is
`Walsh replay matched all 17 bins and the pinned example.`

This is an internal cross-check. The reduction to Boolean spectra
and the scaling argument are shared mathematical assumptions.
