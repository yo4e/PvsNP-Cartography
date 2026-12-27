# Finite controls for the eight-space argument

Run [flat_checks.py](flat_checks.py) from this directory under
Python 3.11 or later. There are no nonstandard imports or random
choices. The [output](flat_checks.json) should be byte-identical
under ordinary and optimized execution.

    python3 -B flat_checks.py > /tmp/flat-normal.json
    python3 -B -O flat_checks.py > /tmp/flat-optimized.json
    cmp flat_checks.json /tmp/flat-normal.json
    cmp flat_checks.json /tmp/flat-optimized.json

* **Crossing planes.** Use GF(512) in the polynomial basis modulo
  X⁹+X+1, bit zero constant. Check inverses of every nonzero
  residue. Inside the four-space with encodings 0 through 15, take
  all 280 unordered complementary pairs of binary planes. On
  writing z=x+y in their direct sum, M(z)=y has two eigenplanes
  in 256 cases and three in the other 24. The affine pair (y²,y)
  gives the seven-zero function xy in every case. Six directions
  each contribute four ordered pairs of zeros. This is a local
  positive control for the [crossing argument](four-flat.md).
  It tests one four-space and does not assert that such slices
  can coexist in a global solution.
* **Label counts.** Try every one of the 32,768 subsets of the
  fifteen nonzero binary four-bit labels. Apply the bounds on the
  number of good labels and the deficit inequality before the
  connectivity deduction. The four surviving types all have
  connected addition graphs. Applying the stronger deficit bound
  from the common pair value leaves precisely the 15 punctured
  three-spaces, handled by the final crossing argument.
* **Walsh endpoints.** Compute integer energy gaps over the closed
  ranges in [six.md](six.md) and [seven.md](seven.md). For weights
  24,25,58,59 enumerate possible signed multiplicities using only
  total count, energy, inversion at zero and the vector-sum
  congruence. At weights 24 and 25 the exceptional character sum
  must be 3 on every nonzero input, impossible. At weights 58 and
  59 the least absolute quadratic correlations are 576 and 544,
  above the respective bounds 512 and 528.

These checks concern finite substeps. The proof of the cap
reduction, the local changes to the pair and the final
incompatibility of image planes are written deductions.
