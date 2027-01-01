# Skeptical pass on the two ranges in 070

[Claim](../claims/070-descent.md) · [Decision](../expeditions/070-descent/conclusion.md).

## Try to break the quarter-error argument

1. **Replace cover by actual errors.** This would invalidate the
   first averaging step. The claim explicitly charges full nonzero
   fibers and takes a union for the two objectives. The pin counts
   against the seed support but is never a charged nonzero fiber.
2. **Independent outputs could merge.** Keeping five individual
   scalar degrees fails. The [counterexample](../graveyard/070-descent.md)
   requires keeping all nonzero sums. Both affine sides then
   preserve rank while only one is needed for the weight bound.
   No pin or univariate cap is required on that side.
3. **The field has changed.** Import only the 068 upper bound on
   output dimension from the eleven-space argument. Its lower
   bound by an eleven-bit cyclic census cannot simply be transported.
   In the ten-space dependency the old twelfth Frobenius iterate
   would be wrong on the thirteen-bit field. The [odd-b repair](../expeditions/070-descent/transfer.md)
   uses b+1. For the lower bound on the full quartic the distinct
   b=15 exception remains an input of 069.
4. **Double-counted roots.** The five-dimensional slices use
   polynomials in the actual Y. A fixed nonzero coefficient triple
   can lose at most two points in all the disjoint slices taken
   together. In a sum slice, only after its affine image contains
   zero and has rank two can the two endpoint triples and their
   sum be used this way. When zero is absent use the separate
   eight-root bound. Agreement of linear corrections gives the
   same offsets because the map from five parameters is injective.
5. **A shift of the good flat might destroy the pin.** The last
   cut first kills the constant by a forbidden moment. Thus its
   support avoids zero and its amplitude vanishes there. Adjoining
   the parallel translate through zero adds at most K−1 points.
   The same count would fail without the constant test.
6. **Three quarters do not force filled arms.** The weaker statement
   was tested on all masks. For general r the proof fixes one
   normal and covers the opposite dual by two subspaces. The
   resulting containment suffices. The transported difference
   might have weight 2K−2 when the intersection is small. To
   rule it out one must use its possible (k+2)-flat, which can
   meet at most one arm in more than K/2 points.

## Attack the higher-precision extension separately

* **Larger span may reduce output rank.** For the structural
  conclusion use value rank to restrict independent functions
  of possibly different degrees, checking every combination.
  The lower bound uses exact degree, which comes from 066.
  The terminal pair on a proper subspace is certified by the
  polynomial root bound on a common kernel of dimension h−2.
  Using arbitrary adjacent coordinates here would be unjustified.
* **An extra row need not be independent.** If Y³ is dependent
  on the supported columns, the absence of a four-point plane
  replaces the lost dimension. The argument works over E first,
  then over the binary field after projection. The signed sum
  at length 20 was initially misreported as −2048 by dividing
  by 1024 with downward rounding before multiplying back. The
  raw integer is **−1280**. Signed binomial enumeration recovers
  this value and −576 at length 18. Both contradictions survive.
* **The first character step allows 51.** Parseval alone does
  allow it in dimension ten. The even intersection size and the
  deficit of 504 rule it out. Similarly the order-five projection
  check controls only the stated weights. Extending its bound
  mechanically to 266 fails, as [mutation testing](../expeditions/070-descent/replay.txt)
  confirms. The weight cap of 264 is necessary for that estimate.
* **Dimension-free claims.** The grid enumeration and arithmetic
  sweeps are regression controls. The two-subspace, price, rank
  and propagation arguments supply the proposed quantifiers.
  No enumeration of all residuals or formal proof was performed.

**Disposition.** Retain as internal candidates. The 066 comparison,
the 067–069 support arguments and the new higher-precision steps
deserve independent mathematical review. Same-model challenge and
offline replay cannot supply that review.
