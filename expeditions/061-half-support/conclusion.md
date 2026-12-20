# When the flat construction is optimal

[Expedition 060](../060-spectral-support/conclusion.md) limited the number
of products that could appear in a low-degree quadratic seed. We asked
whether allowing arbitrarily many products could help. At half error the
quadratic optimum is now explicit. The argument extends to higher precision
because the relevant support allowance is exactly twice a Reed–Muller
minimum distance.

## Result

In the complete norm-fiber model let a,b ≥ 2 be the extension factor
and seed dimension and take 1 ≤ s < b. Let m=b−s, and allow failure on
at most a fraction 2^(−s) of nonzero inputs, charging the entire cover.
The inverse degree D satisfies

    D ≥ as + min(m,2a) − 1.

The same inequality applies to the common degree cap of a reciprocal
and Boolean zero flag. Throughout **m ≤ 2a**, both minima equal
**as+m−1**. This covers arbitrary wrong field values and arbitrary
choices of complete fibers. Averaging also covers initially nonsymmetric
words correct outside the charged cover. An actual error count on
partially correct fibers does not provide that hypothesis.

| Regime | Inverse alone | Common cap with a flag |
|---|---|---|
| m ≤ a | 058 already exact | 058 already exact |
| m = a+1 | Now exact | 058 already exact |
| a+2 ≤ m ≤ 2a | Now exact | Now exact |
| m = 2a+1 | Within one degree of the flat construction | Same |
| m ≥ 2a+2 | At least a(s+2)−1 | Same lower bound |

At m=2a+1, s=1 the smaller degree is attained for every a. The known
trace of a nested norm at b=2a+2 has inverse degree 3a−1 and flag degree
2a. Thus the sufficient range is sharp uniformly in s. At higher s,
attainment at the first point outside the range remains open.

For s=1, restricting the seed to Boolean degree at most two gives the
exact inverse and joint minimum min(a+b−2, 2a+ceil(b/2)−2) for every
split. The minimizing construction can always be chosen scalar. For
a=2,b=5 this independently recovers the half-error threshold from 059.
For b=6 with the same a, degree five is again optimal. The earlier
fixed-layout calculation at b=6 gave six and missed the precision
target. The construction attaining five has a different geometry.

## Why the obstruction strengthened

A strict improvement below the flat degree using a seed of degree at
most s+1 forces binary output after norm averaging. The proof counts
the supports of all scalar components at once. At most two nonzero
components exceed minimum weight. From rank four up, the minimum
components force a common codimension-s flat. Rank three has exactly
two exceptional forms outside such a flat. In both, a top coefficient
must survive in the original field regardless of input orientation.
Rank two uses 060's projection bound. The remaining Boolean case is
controlled by a cyclic gap between exponent bits.

* [Full proof and quantifiers](spectrum.md)
* [Support argument for all degrees](twice-minimum.md) and
  [four quadratic types](geometry.md)
* [Finite controls](finite.md) and [quadratic census](census.md)
* [Prior art](source-audit.md), [barriers](barrier-audit.md) and
  [failed shortcuts](../../graveyard/061-half-support.md)

Status is **candidate-survives, novelty-unknown**. These are internally
reviewed written deductions. The finite checks corroborate specific
claims. The study has no new Lean certificate or external mathematical
review. The known scalar examples are credited separately.

## Decision

Park the search for a nonscalar gain at seed degree s+1. Any such gain
requires seed degree at least s+2. At the split a=v, b=v³, s=v², v≥3
the inverse lower bound rises from v³+v−1 to v³+2v−1. The leading order
and the full 055 verifier upper bound are unchanged.

Next study m=2a+1 at s≥2. At the only possible improving cap a(s+2)−1,
a Boolean degree-(s+1) solution must have a leading run of s ones
with two zero gaps of length a each. A degree-(s+2) solution can use
only odd exponents at that weight. For a joint pair a flag averaged
over norm fibers must have seed degree at most s+1. These are distinct
constraints. Requiring all inverse errors to coincide with flag errors
would lose the separation already seen in 059.

[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) remains
open for the full converse. [Session log](log.md).
