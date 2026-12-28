# Skeptic pass on 066 — December 28 session, completed December 29 JST

Scope: [lower](../claims/066-maximal-flats.md) and
[upper](../claims/066-quadratic-lift.md). Internal attack only.

## Can a small support evade the count?

1. **Replace the field-valued word by a bit.** This would
   simplify the lower argument but discard the actual open
   case. Keep both outputs of P=(R,YR). Their nonzero values
   separate the positions even when R alone is constant.
2. **Assume that parallel slices must span.** Minimal empty
   codimension only forces spanning over the preimage of the
   four labels 0,x,y,x+y. In [the local argument](../expeditions/066-maximal-flats/deep-cuts.md)
   individual full span on x+y requires a second step. Below
   twice the minimum, vanishing of a contracted moment implies
   constancy of its test on that support. This first forces
   Vₓ+Vᵧ=U. A nontrivial compression on x+y would then identify
   two k-spaces inside an intersection of dimension ≤k−1.
   At the threshold use the weight directly. The intersection
   inequality needs r≥2.
3. **Ignore punctures.** At k=2 three-spaces can carry seven
   points. Keeping the missing point in the affine sum is free
   because the column is zero. A puncture forces nonzero slope
   and hence the extra rank on the sum slice. At j=2,3 the
   complementary moment kills the constant term. The pin
   then rules out the only possible hole. The cut equations
   must be extended to E before applying the moment formula.
4. **Circular gap proof.** Use only 065 for the no-line lemma.
   Apply the local lemma without a budget at k=2, j=2, r=n−5
   when improving the k=3 full-span bound in dimension n≥7.
   For n=6 the intersection inequality fails. Use the separate
   cubic exclusion from 065 there. Weight 21 is not excluded
   globally by the 22-point full-span bound.
5. **Cost of reducing span.** At j=2 the moved indicator has
   degree r+1 on H. It extends to degree s+1 and is multiplied
   by Y. Clearing K points pays for the at most K new ones.
   This operation preserves the pin even if the translate
   crosses zero. A direct attempt to retain two entire slices
   at j=3 fails for r>2. See the [post-mortem](../graveyard/066-maximal-flats.md).
6. **Cubic endpoint.** The missing high coefficients concern A
   after any permitted change, without requiring the support
   of A to meet the budget in intermediate steps. In the
   [small-span argument](../expeditions/066-maximal-flats/small.md),
   d=5 permits deficit five, so a uniform six would be unjustified.
   At d=4, M=32 use g≥ceil(85/4)=22. Local changes of affine
   representatives only become a single global change after
   linearity has been established. With the common image line,
   even weight of A is essential to move from N+1 to N.

## Can the construction overspend?

* At b=2t the opposite outer indices coincide on E. Use the
  explicit T=X^(2^b)+X before starting any width argument.
  At b=2t−1 use the trace construction.
* The negative sign sum is on **all** roots. For odd b>2t
  it does not count roots over E. The nonidentity Frobenius
  shift off K is orthogonal to K, and nondegeneracy forces
  its quadratic value to be one. This supplies the missing
  balance on K. For p=m+2 the averaging bound is strictly
  below 2^m+1 and the hyperplane contains zero.
* The lowest bit can move when multiplying by an indicator
  term. Track a descendant of the low quadratic bit through
  every carry, including the circular carry. Off-domain values
  of Q are immaterial only because the indicator is present.
* Changing a transfers the residual, never an arbitrary word
  on the original ambient field. Top weight with v₂=1
  breaks the earlier pair bound. At b=11 rotation excludes
  Boolean residuals at cost 12. A separately chosen flag
  gives no such restriction on a field-valued residual.

[Replay](../expeditions/066-maximal-flats/log.md) checks selected
instances and deliberately corrupts four local copies. No
finite exclusion search over all words was performed. The most
sensitive dependencies remain the inherited cubic base, the
two contractions in the local comparison and the change of
representative in the addition graph. No external or formal
certification.
