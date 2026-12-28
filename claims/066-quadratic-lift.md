---
id: 066-quadratic-lift
status: candidate-survives
statement: "For a>=3, s>=1, m>=2a+2, b=m+s and t=ceil((m+1+(b mod 2))/2), the joint minimum binary degree under complete norm-fiber charges at nonzero union error <=2^(-s) is <=max(a(s-1)+m, a(s+1)+t-2)."
dependencies: [058-weighted-norm, 062-odd-top]
novelty: novelty-unknown
last_attacked: 2026-12-29
---

One Boolean residual also supplies the flag, so the two costs
share the same charged positions. The first maximum term can be
dropped at s=1. Combined with [the lower claim](066-maximal-flats.md)
this gives exact minima at m=2a+2 for all s and at m=2a+3 for odd s.

[Construction](../expeditions/066-maximal-flats/construction.md) ·
[Checks](../expeditions/066-maximal-flats/next-checks.md) ·
[Attack](../attacks/066-maximal-flats-attack-01.md).
