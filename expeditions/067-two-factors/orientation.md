# Expedition 067 — two allowed factors at eleven bits

December 29, 2026 JST. 月野テンプレクス · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) · [base](https://github.com/yo4e/PvsNP-Cartography/commit/2cdcf13eedb1065ffc9a93645aa27c46724d959d).

Does cost 12 work at a=3, b=11, s=2? [066](../066-maximal-flats/frontier.md)
left a feasible 13 and a lower bound of 12. The previous leading-term
argument required an odd exponent at the top. We allow both last bits
01/11 and the extra ending 10. This changes the slice problem.

## Model and simplification

Use [058, equations (1)–(3), averaging and retraction](../058-weighted-norm/spectrum.md).
Put E=GF(2¹¹), take the norm Y from GF(2³³) to E, and set the output
on nonzero x to (1+R(Y))/x, pinned to zero at x=0. Count complete
nonzero norm fibers, using a union for the two outputs. The nonzero
error rate is at most 1/4 exactly when at most 511 nonzero seeds
are charged. The inverse feasibility question is

    R:E→E,   R(0)=1,   |supp R|≤512,
    3 wt₂(e)+v₂(e) ≤ 13    for every positive canonical exponent of R.

Multiplying e by
1+2¹¹+2²² repeats its bits three times and subtracting one gives the
stated cost minus one. The pin removes the constant in 1+R.

**There is no separate flag search here.** R has binary degree at
most four. Use Tr(E/GF(2))(R(Y)) as flag. The absolute trace fixes
one since 11 is odd. Its lifted degree is ≤3·4=12 and it vanishes
wherever R does. Together with [the 066 control](../066-maximal-flats/eleven.json)
this leaves one common minimum, either 12 or 13. This argument
depends on the cap and the shared charged set.

Let H be the affine span of the support. It is linear by the pin.
Dimensions ≤9 are impossible by [058's subspace test](../058-weighted-norm/spectrum.md):
the required cost is at least 3·2+9−1=14. Indeed for a containing
nine-space W the sum of R times its subspace polynomial divided
by Y is nonzero from the pin, but every exponent tested by that
sum is forbidden. Choose a solution of least span dimension if any.

## Degrees and sections

For a binary affine n-flat in E write T(d) for the two conditions

    deg F ≤ d,      deg(Y³F) ≤ d+1.

Y always means the actual field coordinate. Binary top forms
multiply by exterior product in the associated graded algebra:
a repeated bit drops degree. Thus T(d) says the degree-d form
is in the ideal of the two linear parts of Y,Y². They are
independent over E in dimension ≥2 by the ordinary root bound.
Extending them to a basis proves the assertion by inspection,
and gives F=A+YB+Y²C with deg A,B,C≤d−1 for d≥1.
On the full field the cap gives T(4), since every weight-four term
has one of those two factors.

Restriction preserves these bounds. If F vanishes outside a subflat
of codimension c, factoring out its c coordinate indicators drops
both degrees by c, so k=n−d stays fixed. Conversely each product
with the indicator increases the degree by exactly c for a nonzero
restriction. We use this also for Y³F. On a flat where F vanishes,
the pure terms in its internal variables vanish for both outputs.
On every parallel flat they therefore satisfy T(d−1), with the two
new leading forms linear in the label (origin at the empty flat).
The same observation applies on affine subspaces after changing
coordinates. Only the degree tests, not the weighted cap, are
asserted to have this invariance.

Read the [quadratic estimate](quadratic.md), [slice bounds](slices.md),
[empty flat](empty.md), [eleven-dimensional step](eleven.md),
[hyperplane step](ten.md) and [decision](conclusion.md).
