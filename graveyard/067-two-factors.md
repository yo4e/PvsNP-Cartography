# 067 — the line estimate stops one dimension early

At a largest empty five-flat, two slices of weight below eight
might force the sum slice to cost at least twelve. The mixed-quarter
calculation one dimension higher suggests this. On three-dimensional
quarters the last remaining sum only rules out a singleton.

## A local counterexample

Represent E by X¹¹+X²+1 with low bit constant. Put
V=⟨1,2,16⟩, W=⟨1,1025,32⟩, U=V+W. In the seven-space
U+⟨4,8⟩ take

    f(Y) = (Y+2)(Y+4)/(2·4),
    g(Y) = (Y+1025)(Y+8)/(1025·8),
    R = f 1_{V+⟨4⟩} + g 1_{W+⟨8⟩}.

Multiplication and division are in E. On the four U-cosets with
offsets 0,4,8,12 the weights are **10,7,7,0**. At the intersection
{0,1} the two contributions agree (1 and 768) and cancel.
The support spans seven dimensions. Each summand is affine
times an indicator of codimension three. After multiplication
by Y³ the amplitudes are at most quadratic. The exact degrees
are 4 and 5 by [direct evaluation](../expeditions/067-two-factors/checks.py).
Recenter at the empty coset. The sum of the two seven-labels
has weight ten.

This refutes the local deduction. It does not have the global
pin and supplies no eleven-bit solution. The [weaker exclusion](../expeditions/067-two-factors/short.md)
survives.

## Two seven-point slices can have the same moments

In a direction U of dimension four or five take a three-space V⊂U
and w outside U. Use Y²+wY on V and w+V, zero elsewhere in their
respective parallel slices. The two roots lie one in each flat.
The affine top and the quadratic top after multiplication by Y³
coincide by translation. The [multiplicity argument](../expeditions/067-two-factors/moments.md)
allows both sevens, still saving at most two positions.

## Count repair

The first test expected 13 free field entries in a moment pair
at d=5. Evaluation disagreed. The alternating tensor contributes
10−1, and the second moment contributes 5−2, giving **12**.
The corrected count has both a construction and a separate rank
calculation.
