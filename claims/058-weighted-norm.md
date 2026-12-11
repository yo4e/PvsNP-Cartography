---
id: 058-weighted-norm
status: candidate
statement: "For k=ab, a,b>=2, a joint degree-J reciprocal and pinned Boolean zero flag whose full norm-fiber error cover has nonzero density at most 2^(-s), 1<=s<b, satisfy J>=as+min(a,b-s-1). If a>=b-s-1, the exact minimum is (a-1)s+b-1. For every fixed codimension-s seed subspace, that value is optimal even with arbitrary wrong field values."
dependencies: "canonical exponent weights, finite-field norm, weighted odd-order averaging, subspace vanisher, Boolean minimum-weight rigidity"
novelty: novelty-unknown
last_attacked: 2026-12-11
---

Written internal deductions and bounded computational controls support
these statements. The cover consists of complete fibers of the norm
GF(2^(ab))→GF(2^b); arbitrary actual errors inside an oversized cover
do not satisfy the same density condition. The fixed-space optimum and
the optimum over freely chosen seed failure sets have different scopes.
An E-linear projection preserves the weighted spectrum, but a binary
projection can increase its cost by b−1.

[Proof and quantifiers](../expeditions/058-weighted-norm/spectrum.md) ·
[Internal attacks and sources](../expeditions/058-weighted-norm/barrier-audit.md) ·
[Research conclusion](../expeditions/058-weighted-norm/conclusion.md)
