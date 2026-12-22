# Finite controls and reproduction

Run from this directory. The source and output are
[check_parity.py](check_parity.py) and [parity.json](parity.json).
Python 3.10+ standard library suffices for this script. There are
no random choices.

```sh
python3 check_parity.py > /tmp/062-parity-normal.json
python3 -O check_parity.py > /tmp/062-parity-opt.json
cmp /tmp/062-parity-normal.json parity.json
cmp /tmp/062-parity-opt.json parity.json
```

The [cap-seven census](finite-scalar.md) has a separate C++20
generator, Python/NumPy replay and reproduction commands. It tests
the opposite parity. Both experiments are internal finite controls.

## Constructive checks

* For b=6,8,10,12 take all a from 2 to b/2−1 and s=b−2a−1.
  Use the direct formula at s=1. Otherwise run the kernel-growth
  construction with the least admissible nonzero c at each step,
  then with the greatest. The 16 rows describe executions, with no
  assertion of independence or distinctness. Integers use polynomial
  bases with the displayed binary modulus. Each chosen generator
  visits every nonzero element.
* Compose the maps on tables, recover paired coefficients by field
  sums, and verify the ordinary polynomial identity against the
  product over the radical. For each resulting support interpolate
  every positive coefficient, evaluate the seed ANF, check the
  support vanisher and all nonzero translation bounds. At s>1 also
  check the indicator term and the cost after substituting each
  smaller outer degree ≥2. The `formula_count` fields in these rows
  are evaluations of the [rank formula](source-audit.md), not
  exhaustive computations.
* At a=2 and b=6,8 embed the seed field by a root of its defining
  polynomial in the full ambient field. Construct the pinned inverse
  and flag on every input, evaluate both additive ANF degrees by
  subset differences and count actual joint misses using polynomial
  multiplication. This test does not infer degrees from the weighted
  spectrum.

| a | b | s | ambient inputs per run | inverse degree | flag degree | nonzero joint misses |
|---|---|---|---|---|---|---|
| 2 | 6 | 1 | 4096 | 5 | 4 | 1755 |
| 2 | 8 | 3 | 65536 | 9 | 8 | 6939 |

The second row holds on both construction runs. Here the seed support
is 28, meaning 27 nonzero errors. Each lifts to 257 errors. For the
ascending choice at b=8, the paired coefficients are (1,0,1).
The kernel dimension is six, which does not divide eight, so this
example cannot take the kernel to be a subfield.

## Rank-two census

For b=8, r=3, enumerate all 10,795 binary two-spaces of trace labels
u,v, using the least two nonzero labels in each space. The alternating
rank-two map is

    x ↦ Tr(ux)v + Tr(vx)u.

Indeed a rank-two alternating form descends to the quotient by its
radical, where there is just one nonzero alternating form in dimension
two over GF(2). The dual label plane specifies that quotient.
The coefficient at index four must vanish for the map to have paired
indices 1,2,3. It is u v^16 + v u^16. Exactly 595 maps pass. For
each, compare the evaluation table with the paired representation,
rebuild the scalar word and run the constructive tests above on the
seed. The resulting 595 supports are distinct. This independently
enumerates the **rank-two family** underlying the formula. Connecting
it to all improving Boolean seeds requires the written converse.

## Boundary and negative checks

The script inspects 705,132 exponent indices in the truncated
power-sum argument for a=2,…,8 and s in {2,3,4,7}. It computes
the largest cyclic zero gap directly. It checks the four forbidden
windows and last linear and square positions. This does not check
formal Laurent division in a proof kernel.

At a=s=2 the nonflat example in [geometry.md](geometry.md) with c=1
has support 24 and only odd top exponents but costs nine at cap seven.
A punctured four-space has 15 points and passes the two degree-four
tests. The obstruction to separating its summands is a written
argument. No unrestricted vector-valued census is claimed.
