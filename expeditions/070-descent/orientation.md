# Expedition 070 — keep five components while cutting the dimension

January 1, 2027 JST · 月野テンプレクス · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
· [starting revision](https://github.com/yo4e/PvsNP-Cartography/commit/b5ed53c8980554acf590a8d034f6b662a852ea45).
This session follows the January 1 evening request. Expedition 069
followed the preceding night's request.

## Question and charge

At a=4, b=13, s=2 the [previous decision](../069-ten-space/conclusion.md)
left 16 versus 17. The question concerns the **binary algebraic
degree** of one verifier component on GF(2^(ab)). The reciprocal
has value zero at zero. In the joint variant add a Boolean zero flag
pinned to one there and minimize the larger degree. Cover the errors
on nonzero inputs by complete fibers of the norm to E=GF(2^b).
Take the union for joint error. Allow a covered fraction ≤2^(−s).
All statements here concern this charge.

We will treat a≥4, s=2 uniformly. Some slice results also apply to
a≥3 and even s≥2, always with b=2a+3+s. Put M=2a+3 and L=a(s+2).
By [058, equations 1–3 and the subsequent averaging and retraction](../058-weighted-norm/spectrum.md),
feasibility of the reciprocal at degree ≤L is equivalent to
existence of a residual

    R:E→E,   R(0)=1,   |supp R|≤2^M,
    a wt₂(e)+v₂(e) ≤ L+1    for each active positive canonical exponent e.

Indeed each nonzero fiber has the same size. At most 2^M−1
of them can be charged. Averaging over the odd norm kernel preserves
the pin, degree bound and success off the cover. Applying an E-linear
retraction fixing one to the seed coefficients can only remove
exponents. In the other direction use (1+R(N(x)))/x on nonzero
inputs. For ν=(2^(ab)−1)/(2^b−1), the exponent νe−1 has bit weight
a wt₂(e)+v₂(e)−1. The pin removes the constant in 1+R.
Use the absolute trace of R(N(x)) as flag. It fixes the pin since
b is odd, has degree ≤L, and vanishes wherever R does. Thus **the
same feasibility decision at L suffices for both objectives**.
The [066 bounds](../066-maximal-flats/conclusion.md) leave only L and L+1.

## Rank and support are different quantities

Assume feasibility and choose a solution with smallest support span
dimension h. The span H contains zero and is linear. By [058, equation 6](../058-weighted-norm/spectrum.md)
it cannot fit in M dimensions, since this would cost at least
as+M−1=L+2. Write h=M+r with 1≤r≤s. The [066 parameter comparison](../066-maximal-flats/frontier.md)
requires exact degree s+2. In detail, for degree ≤s+1 the cap with
a′=a+1 would give a′ wt₂(e)+v₂(e)≤a′(s+2), excluded by the
even-s case M=2a′+1 in 066. This uses its lower bound with the
same seed field but a different ambient lift.

On an affine space use T(t) for the two binary degree inequalities

    deg F ≤ t,    deg(Y³F) ≤ t+1,

with Y the actual field point. The cap gives T(s+2) since each
weight-(s+2) term has bit 0 or 1. Multiplying by Y³ forces a carry
in such a term. The [degree rules of 067](../067-two-factors/orientation.md)
apply. Factoring out the s−r outside indicators gives T(r+2)
on H, with first degree exactly r+2. Its support density is ≤2^(−r).
The rank of the highest derivative is the binary dimension of the
span of its field values, equivalently the number of independent
binary scalar top forms. Factoring leaves this rank unchanged.
The outside volume element multiplies each internal top injectively
in adapted coordinates.

On a zero flat both words vanish. Hence on every parallel slice
the pure internal top terms are absent and the two next forms
vary linearly with the label, taking the empty label as origin.
The resulting T(t−1) restrictions still use Y itself. For n bits
and k=n−t one may test T(t) by vanishing sums of F against tests
of degree <k and Y³F against tests of degree <k−1. This is the
[complementary monomial rule](../067-two-factors/slices.md).
In particular T(1) gives c+eY+fY² on a flat of dimension ≥2 by
wedging the linear part with the independent forms Y and Y².

## Decision path

At s=2 use [rank-preserving restrictions](descent.md) and the
[portability check](transfer.md). They force an empty flat of
dimension ≥r+4. The [smallest span](hyperplane.md) excludes this
for r=1. The [two-slice argument](full.md) excludes it for r≥2.
The [decision and upper control](conclusion.md) close the comparison
at the level of an internal candidate. A [separate extension](frontier.md)
locates the obstruction to applying this argument at higher precision.
