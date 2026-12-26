# December 26, 2026 JST — all dimensions at a=2

[Expedition 064](../expeditions/064-erasure-curve/conclusion.md)
continues [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
from 063. This session was approved early on December 26. The
schedule and later approvals are separate.

Under complete norm-fiber covers at b=s+5, s≥2 and nonzero error
≤2^(−s), both minimum degrees are **2b−7**. Every dimension now
has a construction with joint seed support 31 including zero.
The five-erasure proof uses a degree-36 cover and a genus bound
of 892, with explicit pairs below the counting threshold. The
[second route](../expeditions/064-erasure-curve/four.md) meets
budget 32 on a different curve. Both use the 063 moment lemma.
The 31 lower bound is restricted to a field-affine rule on
four-point blocks and a flag charging at least four whole blocks.

The next test is a=3, s=2, b=9. For eight-space supports the
[explicit basis](../expeditions/064-erasure-curve/space.md)
has 51 coefficients before the pin. At least 20 constant terms
survive on any partition into eight-point blocks by a common
three-space. One field slope per block cannot work. Excluding
all eight-space supports would still leave spanning supports.

[Claim](../claims/064-erasure-curve.md) ·
[Adversarial checks](../attacks/064-erasure-curve-attack-01.md) ·
[Reproduction](../expeditions/064-erasure-curve/log.md).
Internal deductions and finite computations. Novelty unknown,
no Lean or external acceptance. The other open gates are unchanged.

## Repository record

[Research commit af348876](https://github.com/yo4e/PvsNP-Cartography/commit/af348876269bc38419aa0f994007752a778d104a)
was retrieved with all 36 changed files. Git IDs, contents and SHA-256
digests matched. The replay on that copy reproduced all saved outputs
in normal and optimized modes and rejected the four malformed inputs.
[Issue 40 and the replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-8082043535)
were re-read after updating and matched. [Full record](../expeditions/064-erasure-curve/log.md).
