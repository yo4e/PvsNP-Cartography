---
id: 069-quartic-rank
status: candidate
statement: "For every b≥13, an exact binary quartic R on GF(2^b) with values there, weight ≤2^(b−2) and degree of Y³R at most five has fourth-difference value span of binary dimension ≥1+max(4,ceil((b−7)/3))."
dependencies: [068-projections, Kasami-Tokura-1970, 069-small-shift-check]
novelty: novelty-unknown
last_attacked: 2027-01-01
---

[Argument](../expeditions/069-ten-space/extension.md) ·
[Finite index cases](../expeditions/069-ten-space/shifts.py) ·
[Attacks](../attacks/069-ten-space-attack-01.md).

The general run-length argument starts at b=17. The exceptional
b=15 case uses restricted shifts and a separate difference count.
This candidate does not enter the degree-13 decision at b=11.
