# Attack 01 — try to break the two exclusions

December 27, 2026 JST. Internal skeptic passes on the
[joint claim](../claims/065-slice-gap.md) and the
[eight-space claim](../claims/065-eight-space.md).
The two exclusions have different domains.

## Flag and cut attacks

* **Drop YR.** A scalar minimum-weight indicator already beats the
  proposed two-word gap if only the degree of R is bounded. The
  proof uses both outputs for the rank bound, the quadratic
  representation and the six-bit endpoint. At that endpoint three
  seven-point pieces would fit the count. Cancellation of both
  quadratic parts is needed to force their directions parallel.
* **Allow one hole.** The gap gives c+dY. Clearing this by a free
  change requires c=0. The moment is evaluated on the whole cut,
  including any hole. At a=3 the hyperplane test uses exponent
  31 and a second cut uses 15. Direct checks against complementary
  exponent costs include the carry at bit eight. A cut through
  the pin cannot have the resulting form.
* **Let the residual escape the quadratic flag span.** Rank four
  can spend a quarter of the budget outside. Two distinct nonzero
  cosets would give a cut spending a positive proper part of that
  quarter. A single coset permits a parallel move. For the flat
  flag the separate averaging argument keeps track of the number
  outside U, even when a move increases the number inside U.
* **Remove the common period of two intersecting flats.** A one-point
  intersection is possible. The strict argument instead uses products
  of two affine masks. At l=3 there are 1,176 pairs of off-axis
  bins, each activating at least 24 masks against at most 17.
* **Attack equality.** The [aperiodic union](../graveyard/065-slice-gap.md)
  refutes a global period assertion. On the quotient count single
  fibers once and double fibers twice in the overlap. For the
  change of flag, subtract dYQ before toggling the two flats.
  Count S₁∪A′, even if residual positions persist where Q is
  toggled off. In the explicit control the new flag has 126 points
  while the guaranteed cover has 127. Confusing these counts
  would understate the possible charge.

## Eight-space attacks

* **Change the pair locally and forget the global cap.** In
  [flats.md](../expeditions/065-slice-gap/flats.md) global changes
  use affine L,M in L+YM and are checked in the 064 basis. In the
  later rank arguments local changes only count zeros of the
  unchanged R. When a common kernel or image is used globally the
  rank-one representatives have first been extended linearly.
* **Seven zeros without a full half.** Crossing planes actually
  attain seven. The 280 positive controls on one four-space include
  examples with three scalar eigenplanes. The odd field degree
  excludes a stabilizer of order three. No assumption of only two
  eigenplanes is made. A separate rereading checked the last
  two-plane change and the rank-one difference. The two image
  planes contain zero because a rank-two affine image avoiding
  zero would supply at most four zeros. Their shared nonzero
  value would need a root in two disjoint slices.
* **Try to leave labels disconnected.** Direct enumeration of all
  32,768 masks confirmed connectivity for every surviving type.
  The common-image count leaves 15 possible punctured three-spaces.
  It takes the last crossing argument to exclude them.
* **Ignore the signs of the Walsh sums.** Energy alone fails at
  58 and 59. The quadratic correlation test and the
  [covering radius comparison](../expeditions/065-slice-gap/source-audit.md)
  independently exclude those local weights. In the nine-bit
  extension, a cut can have a smaller affine span. The cases of
  dimensions six and seven require separate treatment.
* **Extrapolate the orbit maximum.** The six-orbit optimization
  starts at 80 zeros. The recorded witness attains the threshold
  and a separate program recovers its original cap after extension.
  No row count rules out irregular zero sets by itself. A changed
  pin and an out-of-range triangular pivot both fail replay with
  Python assertions disabled.

## Disposition

Both claims remain internal candidates. The key dependencies to
review further are the weighted restriction from 064 and the
lift from single fibers in the equality argument. A failure of the
eight-space result would reopen the search there without by itself
refuting the joint classification. The [computations](../expeditions/065-slice-gap/log.md)
are controls. No formal proof, independent publication review or
general computational lower bound follows.
