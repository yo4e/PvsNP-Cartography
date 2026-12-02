# Conclusion — exactness thresholds and a fixed-root obstruction

December 2, 2026 JST. Expedition 051 reaches a bounded mathematical
milestone within [Issue #40](https://github.com/yo4e/PvsNP-Cartography/issues/40).
The general polynomial-loss robust converse remains open.

## 1. Actual low failure can force exact low source degree

Let `r_*` be the minimum Boolean degree of a genuine satisfying source
assignment and `V_D` the minimum raw clause-failure count over all
degree-D shared proof rows. Preserve the fixed compiler and constants
of Expedition 050, including `N=2^k`, the strict A cutoff `K_A`,
`kappa_A` and `tau`. Define

    eta_D = ceil((N-K_A+1)/2^(D+1))/N.

Translation closure of RS codes and their distance imply that a
degree-D word less than eta_D from an RS codeword forces that codeword
itself to have Boolean degree at most D. Applying this **after** the
arbitrary-proof rounding step gives

    D < r_*  =>  V_D/N >= max(2^(-min(3D,k)), min(tau, eta_D/kappa_A)).

This includes noncanonical roots and dishonest shared gates/pins. At
fixed rate the RS term has scale `2^(-D)/poly(k)` away from the tau
cutoff; the generic one-clause term has scale `2^(-3D)` before dimension
saturation. Which dominates depends on the parameters. The result
requires every satisfying witness to have degree above D and supplies
no such hard family by itself. [Proof](degree-rigidity.md)

## 2. Very accurate source approximation is already exact

Write the structured source domain as
`H0=F2^ell1 x F2^ell2`, with `J=2^ell2` types. Let
`t(0)=0` and `t(d)=3d-2` for `d>=1`. For each fixed type the three
literal values are translates of one Boolean degree-d function.
Idempotence lowers their product degree from the crude 3d to t(d).
An explicit monomial construction attains this degree and its minimum
nonzero support.

If p is nonsatisfying and differs from any satisfying w on a fraction
delta of **all** H0, injectivity of the three reads gives

    delta >= theta_d := 2^(-min(t(d),ell1))/(3J).

Thus `Delta_d=0` or `Delta_d>=theta_d`; more strongly, a supplied p at
distance below theta_d from a satisfying w is itself satisfying. The
050 exact extension then gives `V_Phi(d)=0`, where the unchanged

    Phi(d)=max(c_sel+3d,1+d)+max(1,a_A,a_B).

The Boolean cancellation does not justify lowering the off-domain
field circuit's 3d bound. At logarithmic d the source threshold is
inverse-polynomial. At counting degrees of order `k/log k`, it is
`2^(-Theta(k/log k))/poly(k)`, so this does not supply the desired
nonzero inverse-polynomial-error lift. [Proof and costs](source-stability.md)

## 3. No B-only repair of a wrong admissible A root

Fix any admissible A codeword whose source restriction is nonsatisfying.
For every B word, recursive continuation, gate assignment and pin
assignment, the actual raw failure sum obeys

    V(Pi)/N > 3/[4(1+kappa_B)]

for the source outer residual's single B read. The proof compares B
with a nearest B codeword, applies the nonzero residual's root bound,
and then charges arbitrary-word RS rejection to actual clauses.

The candidate `B_rat=Q_A inv_0(Z_H)` has low Boolean degree because the
linear vanisher has constant-rank image. Nevertheless it is at symbol
distance greater than `3/4-|H|/N` from the B code under the source
margin. Its arithmetic degree is not the obstruction. This result
strengthens the previous canonical-quotient failure to every
continuation of fixed A, while still allowing the overall V_D minimum
to choose another A. [Proof and limits](fixed-root-obstruction.md)

## Evidence and remaining decision

The general deductions are written proofs under named hypotheses.
Three finite suites check code/degree separation, the structured source
incidence and translated-product identities, and the fixed-root
residual/reciprocal mechanism. Their exact scopes, outputs, immutable
readback and actual executions are in [the evidence record](execution-evidence.md).
Internal same-model review is recorded in [the attack](../../attacks/051-degree-rigidity.md).

**Issue #40 stays open.** To reach the established raw NO budget tau/2
from a nonsatisfying source approximation, the next construction must
allow the A root to change, maintain all physical aliases, and work above
the already-exact source threshold with polynomial loss and a useful
degree constant. The fixed-A floor exceeds tau for the displayed source
parameters; this does not exclude every larger-error B-only guarantee.
Alternatively, an obstruction must quantify over all
satisfying source assignments and all allowed A roots. The bounds here
do not by themselves contradict every `D=O(d+log k)` converse.

The direct structured-CSP exact interface remains prior art. This
session establishes no new complexity separation, Lean/CI acceptance,
external review, global novelty, or optimality of the rigidity constant.
