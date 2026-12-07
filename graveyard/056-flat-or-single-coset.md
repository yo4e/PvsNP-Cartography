# Two tempting supports for inverse errors

**Proposal.** Hide the rare failures on a proper linear flat, as in an optimal Reed–Muller minimum-weight word. Alternatively, improve the degree permitted by a fixed single multiplicative coset by filling its wrong addresses with arbitrary field values.

**Why each fails.** The first strategy leaves a whole parallel affine hyperplane away from zero on which the exact reciprocal has full restricted degree k−1. For example, erasing only {0,a} for a≠0 even gives full degree k in the erasure model. In the second strategy, power-moment rows for one subgroup coalesce modulo its order L. If another tested row coincides with the row for exponent one, the inverse syndrome cannot be supported there at all. When none coincides, erasing the coset already realizes the inverse syndrome at the same cap D≤k−2. This does not compare sparse subsets within an oversized allowable coset.

**Salvage.** Different cosets have different row phases; the [two-coset example](../expeditions/056-reciprocal-density/two-cosets.md) exploits these phases in GF(256). Allowing genuinely different error values already beats erasure-only corrections in odd dimensions at degree k−2. [Flat calculation](../expeditions/056-reciprocal-density/unrestricted.md) · [Multiplicative calculation](../expeditions/056-reciprocal-density/joint.md)
