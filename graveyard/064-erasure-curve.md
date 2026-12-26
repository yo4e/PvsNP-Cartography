# Expedition 064 — three plausible shortcuts that fail

## Rational labels imply rational blocks

The attraction was to solve only e₃=0, treating the independent
labels as coordinates. In the [four-erasure family](../expeditions/064-erasure-curve/four.md)
at z=3 over GF(128), the three cubic roots 23, 88 and 99 all miss
the image of T. In the [five-erasure family](../expeditions/064-erasure-curve/sextic.md)
the parameters (11,29) have independent labels but no cubic root,
and (2,91) have one root instead of three. The kernel needs four
points counting zero. Salvage the exceptions as local obstructions
to proper subextensions, then count on the whole splitting cover.

## Enlarge the blocks, retaining one field slope

The a=2 construction charges four complete blocks and most of five
more. Scaling each block to M=2^(2a−2) points preserves the 8M
budget ratio but a nonzero affine field polynomial still erases
at most one position. Allowing different labels or more active
blocks cannot repair this. [At least nine](../expeditions/064-erasure-curve/block-obstruction.md)
constant coefficients must be nonzero, giving 9(M−1)>8M for
a≥3 even before charging a flag. The lower bound does not exclude
an arbitrary binary affine function with several Frobenius powers.

## Shrink the directions just enough to fit one extra label

Inside a (2a+2)-space, blocks of size k=2^a might appear to allow
2k+1 or 2k+2 active constants. At a=3, 17 blocks of eight with a
single erasure each would fit 128 positions. The missing constraint
is the zero set of the projected quadratic. Its derivatives force
[at least 5k/2 labels](../expeditions/064-erasure-curve/obstruction.md)
for a≥3, hence at least 20 at a=3. Retain the [full capped
basis](../expeditions/064-erasure-curve/space.md) and allow smaller
directions, nonlinear corrections or no common block description.
