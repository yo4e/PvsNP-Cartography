# 068 — Try to keep a full-span word alive

**Role:** internal skeptic, December 30, 2026 JST.
[Claim](../claims/068-projections.md) · [Reproduction](../expeditions/068-projections/log.md)

1. **Change the quantifier.** Full span alone does not give the
   nonempty six-flat premise. Use [067](../expeditions/067-two-factors/eleven.md)
   for a minimum-span solution only. The lower bound on output
   dimension applies without this premise.
2. **Break the scalar estimate at equality.** A projection on 11
   bits of weight 256 is outside the strict classification. On ten
   bits 128 is outside too. We apply the theorem to the lighter
   side only below 128 and bound the other character coordinates
   by their energy. Zero projections on a half are allowed and
   cost at least 222 there. The two shapes at 112 and 120 are
   both included. The norm inequality at 264 has positive margin
   476825/32055804. At 268 its sign fails, as the [control](../expeditions/068-projections/checks.txt)
   records. Counting the projected weights requires only 268 as a
   lower bound.
3. **Choose a projection with zero top.** This could invalidate
   the difference argument. Select among those with nonzero top
   using the rank of the quartic component, which may differ from
   the rank of the entire image. The bound 292 already allows a
   full eighth of the projections to lose degree.
4. **Assume arbitrary four conjugates are independent.** This is
   [false](../graveyard/068-projections.md). A second algorithm
   checks actual intersections between the sets of exceptional
   spaces. The exponent table places restrictions only on adjacent
   terms. All other coefficients are free in this argument.
5. **Mix masks or lose a scalar factor.** The two-index pairs
   cannot cancel inside any one compatible group. The affine
   scalar projection may have fewer active orbits. All thirteen
   nonempty choices are checked. In the linear-factor case,
   normalizing by Tr(zY) divides a coefficient on I by
   z raised to Σ_{i∈I}2^i. The exceptional pattern passes the
   zero test on supports, so the coefficient identity and the
   radical test ℓ(h)=0 are essential. In the disjoint-triple
   case the rank argument uses a generating Frobenius, valid
   here since the extension degree is prime.
6. **Allow a radical.** A nonzero top need not have all its
   contractions nonzero. The [difference count](../expeditions/068-projections/quartic.md)
   allows 32 exceptions including the zero shift. It counts ordered
   pairs on 2048 points, so each good direction contributes 512,
   not the quotient weight.
7. **Join blocks with incompatible origins.** The new blocks
   start with an empty four-flat, not an empty five-flat. Their
   leading forms vary affinely, which is why [pairs.md](../expeditions/068-projections/pairs.md)
   uses four labels summing to zero. The common representative
   map uses the actual amplitude in Y. Offsets disappear only in
   the specified two top degrees. Different roots of a common
   polynomial are permitted in two different blocks.
8. **Confuse local feasibility with a global witness.** The
   eight-point sample checks individual words on a generic
   direction. The support inventory tests necessary binary
   dependencies, without assigning arbitrary labels at once.
   The [remaining four weights](../expeditions/068-projections/frontier.md)
   are necessary alternatives for the lightest projection only.

No counterexample to the repaired implications found internally.
The inherited reduction and the external low-weight theorem are
real dependencies. No independent human or external model review,
formal check, or general lower bound is recorded.
