# Scope and adversarial audit

## What changes

At m=2a+1 the two candidate polynomial degrees differ by one. The
calculation is conditional on a prescribed norm split, an origin pin,
and a complete union of fibers. Weight in the seed interpolation
controls the ambient degree after averaging. A bound on the size of
an arbitrary partial-fiber error set does not imply this hypothesis.

* **Relativization.** The identities for norm averaging, moments and
  alternating rank have no oracle-machine premise. They survive
  attaching an irrelevant oracle. No reduction from arbitrary oracle
  computations to this restricted family is available. There is no
  new class relation to test against Baker–Gill–Solovay.
* **Natural Proofs.** The Boolean test for a cheap pinned residual is
  constructive from the seed truth table by interpolation in time
  polynomial in q. For s≥2 at most ∑_{j≤q/4} binom(q,j) tables qualify,
  an exponentially small fraction by the binary entropy bound at
  1/4. More importantly there is no usefulness statement against
  general circuits. The explicit witnesses even have small algebraic
  descriptions. This provides no escape from the conditional barrier.
* **Algebrization.** The trace calculation requires a particular
  multiplicative norm map on an actual field and a specified zero
  value. No analogue is proved for arbitrary bounded-multidegree
  extensions with the asymmetric oracle access of Aaronson–Wigderson.
  The use of polynomials by itself establishes no barrier escape.

See the [barrier map](../../map/BARRIERS.md) for the original settings.

## Attempts to break the deductions

1. **Push the weight theorem one step too far.** At the budget M the
   standard classification used here has a strict endpoint. The
   Laurent calculation excludes M *before* invoking it. At a=2 the
   last forbidden linear coefficient has acceptable weight and fails
   only the trailing-zero test. For the square contribution its
   source offset is M/2+3A/2. The first possible cubic offset 3M/2 is
   larger even at A=4. The factors at zero are handled by 0⁰=1.
2. **Move the origin.** A cap-seven reversed-pin weight-28 example at
   b=7 beats the budget numerically. Every nonzero shift creates the
   forbidden coefficient at q−M. The classification is used only for
   containment and periods in the original field, never to preserve
   the weighted cost under affine equivalence.
3. **Conflate a polynomial and a table.** In constructing the map,
   Frobenius indices wrap on E. Once the shifted linearized polynomial
   has been chosen, the telescoping identity is ordinary polynomial
   equality. The s=1 endpoint has coincident outer indices as maps
   and needs its own polynomial. In the reverse direction the
   coefficient at M in the interpolant vanishes. Leaving it free
   would invalidate the alternating-rank inference.
4. **Lose the pin or the sign.** Splitting T as (Q/X^(2^r))(Q+1)
   gives M−A zeros on K including the origin. The opposite Boolean
   level has M+A points. For s≥3 the support spans K by the 058
   flat bound. Otherwise counting forms could overcount a single
   seed. Counting distinct seed tables does not count inverse words
   prior to averaging.
5. **Infer a scalar solution from every odd top.** The punctured
   space in [geometry.md](geometry.md) falsifies support separation.
   Periodic covers are ruled out by a periodic replacement. A
   separate high-rank quadratic flag needs the extra argument of
   [quadratic.md](quadratic.md), including the rank-six endpoint.
   For n=8, the exterior rank after quotient may be exactly six,
   still sufficient for the three-pair argument. For n=6 this proof
   stops. A general flag may have support outside every such space.
6. **Overstate the scaling consequence.** [Wider splits](wider.md)
   fix the seed field and only transfer a Boolean table. They do not
   transport an arbitrary ambient inverse between extensions. The
   construction for odd s does not match every known lower bound at
   larger m.

All checks are internal. The imported weight and rank statements have
different roles. No new proof-assistant result, external validation,
asymptotic separation, improvement to the full 055 verifier, or
general O(d+log k) converse is claimed.
