# 069 — Three unsafe shortcuts

## Weight alone recovers the selected half

The hoped-for assertion was that a weight-128 cubic on nine bits
with leading form ℓ∧Q must be supported on one ℓ-half.
It would turn all the light projections into half selectors.
Take ℓ=t and

    g=(1+t)x₁x₂ + t x₃x₄.

Both halves have weight 64, and the cubic top is
t∧(x₁∧x₂+x₃∧x₄). The [control](../expeditions/069-ten-space/geometry.py)
checks this explicitly. The repair requires rank ≥6 on ker ℓ,
since two polar ranks of two cannot add to six. We obtain that
rank from a nonsingular eight-variable quadratic.

## Recovering the polar rank from every weight

A preliminary numerical check tried to assign a unique rank to
each weight in all four-piece partitions. It failed on the unused
w=256, a=64 case with a balanced quarter. The two examples in
[geometry.txt](../expeditions/069-ten-space/geometry.txt) have the
same weights 0,64,64,128 and the last polar has rank zero or four.
Both come from actual cubic words. The other polars compensate.
The repaired argument uses character bounds at a=64,96 and rank
only on the necessary unbalanced partitions. The checker now
distinguishes a balanced weight explicitly.

## Losing one degree too many

In the [separate quartic argument](../expeditions/069-ten-space/extension.md),
a zero restriction of the quartic top to a hyperplane might tempt
one to treat the two sides of the word as quadratic. Only the
quartic terms disappear. For instance jx₁x₂x₃ restricts to a cubic
on j=1. Taking differences **within** that hyperplane first gives
two quadratic restrictions. Their polar ranks can then be compared
using the row of the cubic difference. This repair matters at b=15.
The example diagnoses a degree inference and is not a counterexample
to the full quartic statement.
