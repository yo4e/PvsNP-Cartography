# Dense four-flat families and a five-space obstruction

Take the [same setting](flats.md) with **even s≥2**. Thus b=s+7
is odd. Say a four-dimensional affine space D of zeros inside H
has a good parallel slice when another coset of its direction
space contains an affine three-space of zeros. Then D has **at
most eleven** good parallel slices. In particular there is no
five-dimensional binary direction space V⊂H such that both R and
YR restrict to degree at most two on every coset of V inside H.

## Recovering linearity from twelve slices

Suppose D=y₀+U is such a four-flat. By [the gauge argument](flats.md),
write R=A+YB with A,B quadratic on H, A capped and A=B=0 on D.
Index the parallel slices by v in the binary four-space H/U, with
v=0 at D. Let Dᵥ:U→E² be the linear part of the pair (A,B) on
slice v. The pair is affine there, and v↦Dᵥ is linear, since the
pair is quadratic and vanishes identically on D.

Consider these binary linear maps on U:

    J(α,β) : z ↦ (αz+βz², βz),       α,β∈E.

Every nonzero J has rank four. On a good slice there is a three-flat
of zeros, on which YB=A. Both A and B are affine on this slice.
Thus on this three-flat B=α+βY: the linear part of B on its
three-space of directions must be a scalar multiple of z, since
vanishing of the quadratic part of zB says
u·ΔᵥB+v·ΔᵤB=0 for every pair of directions. Changing B by α+βY
and A by αY+βY² on this slice makes both vanish on the three-flat.
Consequently there is a rank-at-most-one map Cᵥ=Dᵥ+J(α,β).
It is unique, since the difference of two such maps would have
rank ≤2. It must have rank one: if it were zero the whole slice
would vanish, making a zero five-flat with D. This is
[impossible](flats.md).

Let S consist of the good labels and zero, and put C₀=0. If
x,y,x+y all lie in S, then Cₓ+Cᵧ+Cₓ₊ᵧ is a J-map of rank ≤3,
hence zero. If there are at least twelve good labels then S omits
at most three elements. This partial additivity extends linearly
to the whole label space as follows.

* For any v choose x,x+v in S. Set Cᵥ=Cₓ+Cₓ₊ᵥ. To compare with a
  choice y,y+v, take z such that z,z+v,z+x,z+y all lie in S.
  At most 12 of 16 choices are excluded. Partial additivity gives
  Cₓ+Cₓ₊ᵥ=C_z+C_{z+v}=Cᵧ+Cᵧ₊ᵥ. On S this agrees with the original
  map by taking x=0.
* For v,w choose z such that z,z+v,z+v+w all lie in S. Applying
  the definition to these three pairs proves additivity.

Now Cᵥ+Dᵥ=J(αᵥ,βᵥ) with αᵥ,βᵥ linear in v by uniqueness of
the parameters. The single global change of B by αᵥ+βᵥY and
corresponding change of A by αᵥY+βᵥY² are valid by [flats.md](flats.md).
After this change the derivatives are Cᵥ on all slices and both
functions vanish on the indicated zero three-flats.

## Two impossible rank-one structures

Every binary two-by-two minor of Cᵥ is a quadratic function of v.
It vanishes on S, hence everywhere, because a nonzero function of
degree at most two on four bits has weight at least four. This
last bound follows by fixing the variables outside a highest
monomial arbitrarily. Thus every Cᵥ has rank ≤1. All its nonzero
members either have the same kernel or have the same image. Indeed
write rank-one maps as σℓ, where σ∈E² and ℓ a binary linear form.
A pair with both factors distinct would have sum of rank two.
Two members differing in the first factor therefore force every
other nonzero member to have the same second factor.

* A common kernel is a three-space of directions along which A
  and B are constant everywhere on H. This is excluded by
  [064, smaller-block obstruction](../064-erasure-curve/obstruction.md).
* For a common image line, the pair projected modulo that line
  is constant on each slice. It is quadratic in v by restricting
  to an affine section. It is zero on S since the pair vanishes
  somewhere in each such slice. The same minimum weight four
  bound, applied componentwise, shows that the pair everywhere
  takes values in the common binary line. By the pin, A is
  Boolean and B=βA for some β in E. Thus A can have at most
  129 support points, as 1+βY cancels at most one. Its weight is
  even by degree, so at most 128. This contradicts the
  [even-s Boolean bound](../062-odd-top/parity.md) since A is capped.

## Application to a parallel five-space foliation

If both R and YR have degree at most two on a coset y+V, write
Y=y+z with z∈V. Then R=P(z)+zM(z) with P affine and M binary
linear, by the same Frobenius basis argument as for B on D in
[flats.md](flats.md). Each coset is nonfull as a zero set. The
large-slice count there at dimension five gives either ≤12 zeros,
or 16 or 17 zeros including an affine four-flat. At most one of
the eight cosets can have ≤12 zeros, since 6·17+2·12=126<128.
Pick a zero four-flat D in one of the at least seven large cosets.
In each of six other large cosets, the zero four-flat cannot be
parallel to D, because two full parallel zero four-flats give a
zero five-flat. Thus it meets each of the two slices parallel to
D in an affine three-flat. This produces at least twelve good
labels, which was just excluded.
