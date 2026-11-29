# Conclusion — exact recursion controlled; robust converse remains

The scoped question of Issue #39 has a constructive positive answer.
A public legal choice of recursive auxiliary directions, combined with
one exact Boolean leaf implementation, controls all honest raw and gate
rows at arbitrary depth for fixed source rate exponents.

## Mathematical results

**No depth loss for raw rows.** Public envelopes contain every node of one
path shape. Common auxiliaries and a live-coordinate invariant make all
actual points and frozen parameters affine in the original seed. A joint
formal-parameter q-adic induction preserves the root's binary exponent
weight. The maximum honest raw-row degree is exactly its root degree r.
The ambient alphabet uses O_a(k) bits and public preparation is polynomial.

**An exact leaf predicate with bounded intermediates.** A shape-fixed
anchor subspace gives linearized Lagrange weights with only a public
constant inverse. The all-word RS predicate is unchanged. Every honest
gate has degree at most max(1,r+a); equality tests occur after complete
residual formation. The all-word semantic proof and honest-only gate
bound have different quantifiers, explicitly retained.

**A bridge to genuine satisfying assignments.** For the exact padded
source relation and this fixed compiler, let r_* be the minimum assignment
degree and d_* the minimum maximum degree of a perfectly satisfying full
proof's normalized rows. With the source field/cutoff hypotheses,

    r_* <= d_* <= max(c_sel+3r_*,1+r_*)+max(1,a_A,a_B).

Thus d_*<=3r_*+O(log k), without repeated depth penalties. The lower
bound applies to every accepted proof, not only canonical extensions.

**A necessary bound for actual low-failure proofs.** Let V_d minimize the
raw number of failed clause occurrences over degree-d row tuples, and
Delta_d minimize assignment error over all satisfying assignments and
degree-d Boolean functions. Explicit positive parameters tau and L give

    V_d/N >= min(tau, Delta_d/L).

Here L=2^s0*(2K_aA)^hA and
tau=3/[4*(1+t_A*(2K_aA)^hA+t_B*(2K_aB)^hB)]. The proof rounds nearby
RS roots and uses the outer residual's strict ordinary-degree margin.
V/N is the sum of clause failure probabilities; uniform clause averaging
requires division by the new M. This is a necessary implication, not a
converse that constructs a useful proof from an approximate assignment.

## Attacks and repaired boundaries

Arbitrary legal auxiliaries already have a fixed low vanisher, but this
does not ensure affine seed dependence. A legal RR auxiliary choice
raises a linear root's honest row degree from 1 to 4. The first attempted
version illegally varied one shared root's auxiliaries by its future
child; the repaired version varies actual first-R parent labels.
Both the failed proposal and the valid control are preserved.

The whole proof relies on the token invariant and a joint polynomial,
not fixed-node estimates. Unused source leaf auxiliary labels receive
separate per-node completions and never enter queried computations.
A small field-budget correction retains the historical 16-bit fixture.
The source's universal agreement lemma applies to the enlarged field;
new Boolean clause counts and weights must still be paid.

Canonical extension does not solve approximation: a nonsatisfying
Boolean assignment's Euclidean quotient leaves a nonzero residual of
degree below |H| and therefore rejects on almost all field points.
Other noncanonical B/gate choices remain possible. This failed extension
does not lower-bound the minimum over all proofs.

## Evidence and scientific decision

Three finite suites check actual geometry, independently implemented
q-adic expansions/direct ANFs, and all-word/bit-gate leaf semantics.
Their scopes and discriminating controls are in finite-controls.md.
The general results are written proofs with internal adversarial review;
they are not extrapolated from those finite checks. All three suites passed normal and optimized Python locally and again
from the immutable implementation commit: 12 recorded executions with
stored-output equality. All 23 implementation files matched API content
and Git blob bytes. See [execution evidence](execution-evidence.md).

[Issue #39](https://github.com/yo4e/PvsNP-Cartography/issues/39) is completed.
The next frontier, [Issue #40](https://github.com/yo4e/PvsNP-Cartography/issues/40),
is a quantitative converse or valid all-proof obstruction
for actual low-degree clause failure from approximate source assignments.
It must retain existential witness freedom and the computational ledger.
BV14's direct structured-CSP interface already handles exact assignment
verification, so this bridge is not a new exact hierarchy lower bound.
Further affine-toy or arbitrary compiler-artifact enlargement is parked.

No universal low-degree completeness, new P-versus-NP result, global novelty,
Lean/CI run or external independent acceptance is claimed.
