# December 16 scheduled night — output rank and quadratic product cost

The fresh approval for this night arrived after midnight on December 17,
2026 JST. [Expedition 060](../expeditions/060-spectral-support/conclusion.md)
answers the growing-dimension question opened by 059: the three-product
degree-four construction cannot keep degree four past five seed bits,
even with dependent factors, dependent amplitudes, and affine corrections.

For a pinned norm seed with inverse cost `D`, output-span rank `r`, and
`rho=min(r,b)`, every nonzero Boolean projection has cost at most
`D+rho-1`. Linearized kernel vanishers attain the `r-1` loss for every
`1<=r<=b`. An affine-flat scalar component of codimension `h` consequently
forces `D>=(a-1)h+b-rho`. Independent amplitudes expose such components
even when the underlying flats overlap arbitrarily.

A separate Moore-row argument proves that a nonzero quadratic represented
by `t` weighted binary-affine products plus an affine correction satisfies
`D>=max(2a-1,2a+b-t-2)`, without factor or amplitude independence.
Thus `a=2,D=4` needs `t>=b-2`. The classical quadratic norm-trace family
has `b=2h,t=h,D=2a+h-2` and is a sharp known control, equivalent to the
older construction through a nested norm split.

A leading-exponent/cyclic-gap consequence also gives a necessary output-rank
floor at prescribed precision without a flat-component hypothesis. None
of these statements improves the full 055 compiler bound, classifies all
nonlinear supports, or resolves the general converse. The arbitrary-word
extension still requires a complete norm-fiber cover and measures rank
after averaging. [Written proofs](../expeditions/060-spectral-support/theory.md)

Two different implementations check all 4,096 pinned `GF(4)->GF(16)` maps
and their 53,760 nonzero binary projections. Further finite controls cover
sharp rank fixtures, dependent products, the exact leading-gap formula,
the known norm-trace family, and padded copies of one coordinate diagram.
The second implementation directly measures the ambient inverse ANF.
Normal and optimized Python reproduce the stored JSON exactly.
[Finite scopes](../expeditions/060-spectral-support/finite.md)

Padding preserves the diagram's support density but not its inverse degree.
At `b=6`, the original weights give degree seven; the best seed-field weights
for that fixed layout give six. Counterexamples preserve the need for an
actual flat component, a nonzero quadratic part, and binary-valued factors.
[Graveyard](../graveyard/060-spectral-support-shortcuts.md)

The source audit identifies prior coefficient-gap/subspace-polynomial tools
and the classical positive family. Novelty remains unknown; this is internal
written proof and computational corroboration, with no new Lean or external
review claim. Park fixed-product padding. Next examine a growing-product
or higher-degree family that controls support precision and the spectrum
together, checking for a disguised change of norm factorization first.

[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) remains open;
Issues 8 and 15 and the larger verifier/machine-image obligations are unchanged.
[Execution, review, and publication record](../expeditions/060-spectral-support/log.md)

This records one approved session, not permission for another nightly cycle.

## Publication completed — December 17, 2026 JST

[Research commit 539f194](https://github.com/yo4e/PvsNP-Cartography/commit/539f194fae7555ec00f6c66bc679527291a11961)
was published to main without force and with an expected-head check.
Its tree `9373d8599e677d5b8c08b50b1cc553c577c05a4a` exactly matched the
reviewed local tree. All 15 changed files were then fetched at the immutable
commit and matched in text, Git-blob SHA, and SHA-256.

At 00:54 JST, both retrieved Python programs completed in ordinary and
optimized modes with exit zero, empty stderr, and output byte-identical to
their committed JSON. The actual proof and finite scopes are unchanged.
Issue 40's replacement body and
[replay evidence comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7776959204)
were re-fetched and matched; the issue remains open and retains its history.
The [detailed log](../expeditions/060-spectral-support/log.md) records the
commit, checks, output digests, and unchanged scientific limits.

The initially recorded shell TLS problem did not block publication through
the authenticated GitHub connection. No reviewed research patch remains
unapplied. This completes the approved night and grants no standing approval.
