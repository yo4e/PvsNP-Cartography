# December 9 JST — the number of cosets is a real resource

[Expedition 057](../expeditions/057-coset-obstruction/conclusion.md)
parks the attempt to scale the finite reciprocal improvement using
only polynomially many multiplicative cosets. At square-root precision,
a complete cover of that size forces the joint reciprocal/zero-flag
degree to be at least ceil(k/2), eventually. Products of translated
flags and the parity identity below full Boolean degree give the
all-size proof. An unrestricted inverse inherits the bound with a
one-degree loss, provided the same cover budget is charged.

The quadratic-extension family has an exact minimum coset count at
every intermediate degree. Its GF(256), degree-four instance has
75 actual joint misses, beating the global erasure-only minimum 85.
A norm construction realizes square-root precision at O(k^(3/4))
degree using exponentially many cosets with a short description;
its exact degree and fixed-seed tower limitation are proved.

This leaves a concrete next question: can arbitrary wrong values on
a succinctly described large union improve the erasure degree scale
while retaining the low-degree zero flag? The general approximate
inverse and the full compiler target in
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) remain
open. [Experiments and replay](../expeditions/057-coset-obstruction/log.md) ·
[Failed scaling route](../graveyard/057-few-coset-scaling.md) ·
[Classical antecedents and barrier scope](../expeditions/057-coset-obstruction/barrier-audit.md)
