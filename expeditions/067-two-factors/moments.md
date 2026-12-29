# What the six pairs of moments can decide

Use the two cases in [the remaining problem](frontier.md), with
d=4 or 5. Denote by Φ(v)=(Aᵥ,Bᵥ) the two moments for label v.
Take the binary tensor A in coordinates, so
A(ℓ,g)=Σ Fℓg, and B(ℓ)=Σ Y³Fℓ. They extend by linearity to
E-valued tests. Coordinates are on the common direction U,
and the actual field position is Y=tᵥ+u. The lower moments allow
constant shifts in either linear test. In particular Φ is linear
over the binary field on labels. There are **two ranks** here:
the rank of this map for a fixed word, and the number of freely
specifiable field coordinates when varying the word.

## A fixed solution needs binary rank at least four

Consider two distinct labels of weight six or seven with the same
pair. The [classification and contraction calculation](short.md)
works in dimensions four and five: it uses only the affine and
cube sums, the span, and T(d−2). Equality of A determines the
support direction V by its annihilator. Whenever a rank-one
contraction exists, equality of A and B identifies the same
nonempty pair of actual points by the cube argument there,
impossible on disjoint slices. Such a contraction always exists
for a scalar six, the two-plane seven (annihilate just one plane)
and the three-flat six (choose a plane containing the kernel
direction of its slope).

The remaining shape is the seven on a three-flat. In this case A
recovers the slope L(u)=bu+cu² on V: in any basis, test with the
two dual forms other than the desired direction and sum on the
three-flat. This determines b,c by the root bound. In
Y³(a+bY+cY²)=aY³+bY⁴+cY⁵ the quadratic part on V depends on a,c,
independently of translation. Thus B recovers a by the nonzero
polar of Y³ on any two independent directions of V. The affine
three-flats of the two labels would have parallel direction V
and the same polynomial. Each has a root. This alone would not
exclude two roots in distinct cosets, so check their difference.
It is a nonzero direction w in the kernel of bY+cY² on E, but
need not be in V.

### Count allowing the second root

Use the safe multiplicities: at most one label of weight six
per moment value, and at most two of weight seven. There is no
mixing of the two cases, since any match involving a rank-one
contraction was excluded, and all sixes have one. Hence each
nonzero moment value saves at most two against the baseline eight.
The zero value itself lowers both degree bounds by one and costs
at least fourteen on a nonempty slice by [the k=3 bound](slices.md).
If Φ has binary rank r, the total is at least

    63·8 + 6(2^(6−r)−1) − 2(2^r−1).

For r≤3 this is ≥532. Thus r≥4. The counting argument does not
assume that all short moments are distinct.

## Varying the word gives all six pairs independently

Let Xᵢ be the linear form u↦u^(2^i) on U. Always

    A alternating,  A(X₀,X₁)=0,  B(X₀)=0,  B(X₁)=A(X₀,X₂).

These follow by the affine and cube sums, Y·Y³=Y⁴ linear,
and Y²·Y³=Y⁵. Offsets introduce only terms already annihilated.
Thus each pair takes at most binom(d,2)−1+d−2 free E-coordinates:
seven or twelve.

All of them are available on each of six basis labels even after
fixing the pin and zero flat. Let q be the affine binary label
coordinate selecting that basis label and zero on the empty flat
and the other five basis labels.

1. Products q times square-free degree-(d−2) monomials in
   X₀(Y),…,X_{d−1}(Y) containing at least one of X₀,X₁
   realize every allowed A. Here Xᵢ(Y) means the actual power,
   with no offset subtracted. Complementary monomials pair
   by the same nonzero determinant and overlapping ones give zero.
   The only excluded pair of tests is X₀,X₁.
2. To adjust B without changing A use q times degree-(d−3)
   products from X₂,…,X_{d−1}. Multiplication by Y³ supplies the
   missing first two bits. Testing with each remaining Xᵢ again
   gives the complementary determinant, so these d−2 adjustments
   are independent.

All products vanish at field zero. Terms in step 1 are free Y or Y²
multiples by the tracked-bit bound, including the outside indicator
when h=10. For step 2 at h=10 the low factor is X₂ or X₃, with
at most two further bits from q and the hyperplane indicator. At
h=11 the two factors have indices ≤4 with at most one further bit.
The cost is ≤12 before collisions, and each carry can increase the
tracked index by at most one while losing a bit. This checks the
weighted cap on the original E. On each other basis label the term
is identically zero.

Consequently fixing consistent values on a label basis imposes
exactly 42 or 72 independent equations over E. After the empty
slice, pin and these moments there are **50 or 309 free field
coordinates**. This proves surjectivity for the linear tests.
It does not imply that any assigned support sizes are possible.
[Six numerical controls](sections.json) check the successive ranks
by evaluating the words on actual slices and eliminating over E.
