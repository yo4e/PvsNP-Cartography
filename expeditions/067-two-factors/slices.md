# Short sections with the two degree conditions

Work with [T(d)](orientation.md), k=n−d, over E=GF(2¹¹).
On an n-flat a word has degree ≤n−k precisely when its sums against
all binary monomials of degree <k vanish. Products of degree <n
sum to zero. The converse follows by complementary monomials,
testing a highest-degree nonzero coefficient. This works coordinate
by coordinate. In particular at k=2 we have all affine moments of
F zero and the sum of Y³F zero.

## Starting at k=2

A nonempty support of size w spanning t affine dimensions has
w≥t+1+r where r is the binary rank of the nonzero values. Indeed
the binary affine tests on the support have rank t+1 and are
orthogonal to the component rows. A support of size ≤5 thus has
span at most three. At t<2 the factored degree is negative. At
t=2 a nonzero constant is impossible since Y³ has genuine degree
two (polar value uv(u+v) on independent directions). At t=3
the function is c+eY+fY² on the span by T(1), with at most two
holes. Hence every nonempty part costs ≥6. On a five-space with
full span it costs ≥8, since weight seven would require rank one
and odd parity. On a six-space it also costs ≥8, with equality
only for one constant nonzero value on the support.

## Larger k

Write K=2^(k+1). For d≤3 and k=3,…,6, in dimensions at most nine,
a nonempty support either lies on a (k+1)-flat with

    F=c+eY+fY² there, zero outside, weight K−2 through K,

or has at least the indicated weight.

| k | d=2, full span | d=3, full span | lower bound off the first alternative |
|---|---:|---:|---:|
| 3 | 18 | 18 | 18 |
| 4 | 39 | 42 | 39 |
| 5 | 88 | 90 | 88 |
| 6 | 174 | 186 | 174 |

Factor down to the span first. Just as at k=2, dimension ≤k
is impossible, and dimension k+1 gives the displayed form.
At k+2 use the [quadratic calculation](quadratic.md). For
dimension k+3 assume full span.

If an empty codimension-two flat exists, each of the other
three parallel pieces is nonempty (else an empty hyperplane)
and satisfies T(2) with parameter k−1. This gives 3(2^k−2).
Otherwise each hyperplane restriction spans its half. For k=3
the two sides each cost ≥8 by the starting case. At k≥4 use the
preceding **full-span d=3** entry on each half.

In the latter argument apply the elementary character estimate

    w(2^n−w) ≤ (2^n−1)(w−2L)²

when each half costs ≥L. Indeed summing squares of the nontrivial
character sums of the support gives the left side by orthogonality,
and each sum has magnitude ≤w−2L. With (n,L)=(6,8),(7,18),(8,42),
(9,90) the respective first allowed weights are at least
20,42,90,186. The two cases give the table. None of these estimates
requires that a hyperplane through zero be chosen.

For d=2,k=4 in particular, a nonempty word on six bits costs at
least 30. We will use this on a difference, without a pin.
