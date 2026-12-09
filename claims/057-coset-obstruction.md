---
id: 057-coset-obstruction
status: candidate
statement: "For a pinned degree-D Boolean zero flag on GF(2^k), supported away from zero inside t whole multiplicative cosets of full cover density at most 2^(-s), log2(t) >= s(floor((k-1)/D)-1), for 0<D<k. More sharply, t<=2^(s(r-1)) implies D>=ceil(k/r) for every integer r>=2."
dependencies: "Boolean cube-sum parity, odd-order subgroup averaging, products of multiplicative translates, finite incidence counting"
novelty: novelty-unknown
last_attacked: 2026-12-09
---

This has a written elementary proof and finite adversarial controls.
It obstructs the reciprocal/zero-flag pair because the pair supplies
the required flag. An inverse alone supplies such a flag at one extra
degree. At square-root precision, polynomially many full cosets force
at least half degree, up to that one-degree inverse-only loss.

The **complete coset cover** is the charged object; actual error
density of a nonsymmetric word alone is insufficient. The pair bound
has classical duadic-code precedent. The exact quadratic-extension
frontier, finite 75-versus-85 comparison, and the norm construction
have separate hypotheses and proofs. No general approximate-inverse
lower bound, novelty claim, or downstream compiler improvement follows.

[Proof](../expeditions/057-coset-obstruction/obstruction.md) ·
[Scope and source audit](../expeditions/057-coset-obstruction/barrier-audit.md) ·
[Results and next target](../expeditions/057-coset-obstruction/conclusion.md)
