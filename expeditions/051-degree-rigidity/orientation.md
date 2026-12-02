# Expedition 051 — degree rigidity and the approximate-source frontier

Fresh approval: December 2, 2026 JST. Research lead: 月野テンプレクス.
Starting main: `7789df43ae3664d577f28e67d92bc258864bbd6b`.
Active task: [Issue #40](https://github.com/yo4e/PvsNP-Cartography/issues/40).

## Question

The fixed public compiler of Expedition 050 connects the minimum degree
of an exact source assignment to that of an exact full proof. It also
rounds a proof with sufficiently few actual clause failures to a nearby
satisfying assignment. The unresolved direction starts with an
approximately correct source assignment and asks for a low-degree full
proof with proportionately few **actual** failures.

The candidate is `V_D(x) <= C(k) N Delta_d(x)`, with
`D=O(d+log k)` and `C(k)=poly(k)`, in a regime below a valid NO gap.
Both minima retain every satisfying source assignment and every shared
proof tuple. This session neither fixes a preferred witness silently nor
uses distance from a canonical proof as the failure objective.

## What the investigation changed

Three deductions delimit the problem more sharply.

1. An additive-code distance argument makes the rounding implication
   degree-preserving below an explicit threshold. Few actual failures
   can force an **exact** low-degree source witness, rather than only
   proximity to some witness. This applies to arbitrary full tuples.
2. The source's three literals are translated copies of the same Boolean
   function. Their failure polynomial has degree at most `3d-2` for
   `d>=1`, with an explicit sharp support example. Below the resulting
   source-error threshold an approximation is already satisfying, so
   Expedition 050 supplies an exact full proof.
3. Keeping a nonsatisfying RS A root fixed imposes an inverse-polynomial
   failure floor on **all** B, auxiliary, gate and pin continuations.
   The off-H quotient repair has low Boolean degree but remains far from
   the required B code. The general converse can still change A.

These results do not settle the remaining intermediate-error problem.
They rule out a B-only repair and the proposed isolated-source-spike
counterexample at fixed low degree; they identify a valid all-proof
threshold and a narrow exact-construction regime.

## Roles, disclosure and evidence

Three same-model branches initially considered a constructive lift, an
all-proof obstruction, and the primary structured-CSP source. The lead
read the required repository material, selected the target, developed an
independent GF(8) rigidity check and integrated/attacked the arguments.
Branches shared findings after their initial derivations. In particular,
the source branch and lead independently noticed the Boolean translated-
product cancellation; subsequent checking was collaborative.

This is internal adversarial research, not independent external review.
The source branch's first global incidence estimate lost an unnecessary
type factor; a fixed-type argument repairs it. The constructive branch
retracted a possible inverse-degree improvement that would require the
image of the vanisher to be a subfield. The rigidity bound is not called
optimal: the exact small-field control has a larger minimum distance.

Each finite calculation has a mathematical discriminator, not a larger-n
benchmark objective. The general proofs are written separately. There is
no local Lean/Lake executable in this environment, no new Lean acceptance
or CI run, and no novelty promotion.

## Scientific decision

Keep Issue #40 open. To beat the displayed fixed-root failure floor
(in particular, to reach the established raw NO budget tau/2), a lift of
a nonsatisfying approximation must allow A to change from its canonical
interpolation. Its degree/constants must survive the source and RS thresholds.
The next target is such a globally shared A-root construction, or a
source-shaped all-witness obstruction to it. Further canonical quotient
variants, isolated singleton pins outside the source shape, and larger
affine fixtures do not answer that question.
