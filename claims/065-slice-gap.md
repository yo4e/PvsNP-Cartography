---
id: 065-slice-gap
status: candidate-survives
statement: "For a>=2, s>=1, b=s+2a+1 and complete norm-fiber charges at nonzero error <=2^(-s), the joint minimum binary degree of the inverse and pinned Boolean flag is a(s+2)-1 for a=2 or odd s, and a(s+2) otherwise."
dependencies: [058-weighted-norm, 061-half-support, 062-odd-top, 063-flat-flag, 064-erasure-curve, Kasami-Tokura-strict]
novelty: novelty-unknown
last_attacked: 2026-12-27
---

Use a common maximum degree and the union of charged nonzero fibers.
The new part excludes the lower cap at a≥3 and even s. The flag
only has to be one at zero and zero at uncharged nonzero inputs.
In particular no equality of inverse and flag error sets is assumed.
The inverse alone remains unresolved in this parameter range.

[Model](../expeditions/065-slice-gap/orientation.md) ·
[Argument](../expeditions/065-slice-gap/conclusion.md) ·
[Sources](../expeditions/065-slice-gap/source-audit.md) ·
[Attack](../attacks/065-slice-gap-attack-01.md) ·
[Failures](../graveyard/065-slice-gap.md).
