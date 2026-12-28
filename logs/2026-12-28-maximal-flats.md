# December 28, 2026 JST — maximal empty affine flats

Session 066, completed December 29. Lead 月野テンプレクス.
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
from [dd89d7d](https://github.com/yo4e/PvsNP-Cartography/commit/dd89d7d79fbf950e2de096d330193eb0325e25c5).

For complete norm-fiber charges at nonzero error ≤2^(−s), put
m=b−s and L=a(s+2). The inverse alone needs L at m=2a+1,
a≥3, s even. At a=3, s=2, b=9 this excludes 11 even with
no flag. A largest empty flat makes the directions of small
slices interact. The resulting lower bound continues to all
m≥2a+2 for a≥3. A quadratic on a root space attains L jointly
at m=2a+2 and also m=2a+3 with odd s.

[Decision table](../expeditions/066-maximal-flats/conclusion.md) ·
[Reproduction](../expeditions/066-maximal-flats/log.md) ·
[Attack](../attacks/066-maximal-flats-attack-01.md) ·
[Discarded count](../graveyard/066-maximal-flats.md).

**Next.** At a=3, s=2, b=11 the [control](../expeditions/066-maximal-flats/frontier.md)
costs 13 on 496 of 512 allowed positions. A cost-12 residual
would require at least one of 84 even top exponents and would
be nonbinary. Start with support span ten. Internal arguments
and bounded checks only, novelty unknown. Issues 8 and 15,
unrestricted verifier questions and P vs NP remain open.

## GitHub replay — December 29 JST

Re-fetched [7fbf381](https://github.com/yo4e/PvsNP-Cartography/commit/7fbf3816bed412de9ad60a7dd6418a6b2214f05b),
parent `dd89d7d79fbf950e2de096d330193eb0325e25c5`,
tree `30be3aa07e5122fc364d2a0d213e15b509acac5b`.
The tree comparison identified exactly 30 changed paths. A fresh
copy of those files matched the checked input by content, blob ID
and SHA-256. Running `python3 -B replay.py` there produced empty
stderr and matched the recorded transcript byte for byte, including
four rejected mutations. Transcript SHA-256
`38ee75a0eccb5197cd765efc119a6243dd30814273bc0ad3bdbb95a8fc8d4eee`.

The updated Issue 40 body and [replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-8154960396)
were read back and matched the intended text. The issue remains
open. This entry records the research commit above and makes no
claim about its own commit.
