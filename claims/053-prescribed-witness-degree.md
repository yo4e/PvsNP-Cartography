---
id: 053-prescribed-witness-degree
status: candidate-survives
statement: "For the specified affine chain, the worst minimum full-proof degree for prescribing a nearest decoded witness at raw loss one, divided by k, tends to one half."
dependencies: "050 honest proof and arbitrary-proof rounding; 052 derivative-chain template; exact nearest-set counting; shared translated interpolation"
novelty: novelty-unknown
last_attacked: 2026-12-04
---

At t=floor(sqrt(m)) and d=t+b+1, fixing the explicit q_t, take a maximum over all w nearest to q_t and a minimum over full shared proofs decoding to w with V/N≤Δ_d. Δ_d minimizes over all degree-d candidates and genuine assignments. The upper bound holds for every prescribed w. At any fixed degree fraction below one half the reachable fraction tends to zero. The minimum over every witness allowed by Issue 40 remains open at O(d+log k). Scope is the structured template with the fixed 050 compiler. [Definitions and bounds](../expeditions/053-root-distance/shared-lift.md) · [Exact enumeration argument](../expeditions/053-root-distance/attack-nearest.md).
