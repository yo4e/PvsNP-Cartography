# Reweighting the existing norm failure space

**Proposal.** The 057 norm construction has exponentially many error
cosets with a compact description. Replace its erasures by chosen wrong
field symbols while keeping the same seed failure subspace, hoping to
lower the reciprocal degree. Alternatively, project every weighted seed
to a bit and conclude that erasures are automatically equally good.

**Why the first proposal fails.** The seed residual R=1+G is supported
inside a codimension-s linear space W and has R(0)=1. Summing it against
the polynomial L_W(Y)/Y forces a nonzero coefficient at some exponent
2^b−2^j with j≤b−s. Every such exponent costs at least (a−1)s+b−1
after norm lifting and division by x. The old erasure already attains
that value. The obstruction permits arbitrary ambient-field values,
and some nominal failure points may even be corrected.

**Why the projection shortcut fails.** Binary projection can fill
cyclic exponent rotations. For G(Y)=Y it increases the reciprocal
degree from a−1 to a+b−2. Projection that preserves the spectrum must
be E-linear, and only reduces the ambient coefficient field to E.

**A nonlinear salvage that also fails.** The residual A+cB, with A and
B products of independent binary affine forms, has a promising small
support. But at a=2,b=5 the three forbidden high quadratic coefficients
cannot all vanish. Moore-row independence and an alternating-form
dimension bound force inverse degree at least five. Allowing dependent
factors or an arbitrary affine summand does not reach half success at
degree four. This proof covers the specified two-product ansatz, not
every field-valued quadratic.

**Remaining possibility.** Outside the proved global optimum region
a≥b−s−1, different nonlinear seed failure geometry might still help.
In the first remaining finite gap, all errors cannot simply coincide
with the zero flag's support: the complete quadratic-flag scan rules
that out. Smaller flag supports with additional inverse-only errors
remain a concrete untested mechanism. Preserve this distinction rather
than repeating a fixed-space reweighting or the same two-product seed.
[Spectrum](../expeditions/058-weighted-norm/spectrum.md) ·
[Construction obstruction](../expeditions/058-weighted-norm/construction.md) ·
[Finite scopes](../expeditions/058-weighted-norm/finite.md)
