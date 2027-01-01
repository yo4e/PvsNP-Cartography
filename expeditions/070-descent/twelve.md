# A twelve-dimensional obstruction at order five

Let H be an affine twelve-space in E. Assume T(5) with weight
s₀≤512, with no empty seven-flat. Then the binary span of the
**values** has dimension at most four. This is a follow-on for r=3
and uses no univariate cap or pin.

The floors on dimensions 7,…,11 are

    6, 20, 47, 104, 223.

Use k=2 on seven bits, then [the extra isotropic row](short-support.md)
on eight bits and the character inequality there for the other three.
If the value dimension is at least five some nonzero scalar projection
has weight w≤⌊512·16/31⌋=264. This weight is even by degree.

## Strictly below twice minimum

Consider the projection on n=12 or one restriction to n=11.
At positive weight below 2^(n−4), the [binary classification](source-audit.md)
at order five has the following possibilities. The right columns
bound the total number of positions of the field word on this flat.
Here Lᵢ denotes the floors just given.

| Type | add to scalar weight | 12 bits, at least | 11 bits, at least |
|---|---|---:|---:|
| Single codimension-five flat | ⌈31 L_{n−1}/16⌉ | 561 | 266 |
| Pair sum after three indicators, t≥2 | ⌈7 L_{n−1}/4⌉ | 583 | 278 |
| XOR with 5−t common indicators, t≥3 | ⌈49 L_{n−2}/16⌉ | 543 | 256 |

For a projection supported on a codimension-c flat, the hyperplanes
avoiding that flat in the c-bit quotient count each outside position
2^(c−1) times among 2^c−1 hyperplanes. Use c=5 and 3 in the first
two rows. For the XOR impose one affine half-test on each disjoint
group of t variables, avoiding its marked value. These give
(2^t−1)² codimension-two flats, each point covered at most 2^(2t−2)
times. The ratio is smallest at t=3. In both families the scalar
weight is 2^(n−4)(1−2^(−t)), with t=1 in the single-flat case.
Each addition counts only points outside the scalar support.

## Endpoint and above

The twelve-bit column leaves w=256,258,260,262,264. Use the
[068 correlation comparison](../068-projections/rank.md).
Let x and y be the vectors of sums of the 4095 nontrivial characters
on the projected and field supports respectively, with simultaneous
sign changes making xᵢ≥0. If xᵢ>w−256 the lighter projected half
costs <128. When positive it forces ≥256 field positions there,
thus yᵢ≤0. When empty, xᵢ=w and yᵢ≤512−2·223=66.
Consequently yᵢ≤A xᵢ on these large coordinates, A=66/w.

Put X=w(4096−w), c=5/2, p=4095(w−256)²/X.
By orthogonality ‖x‖²=X. The small coordinates carry at most pX.
On large coordinates each squared deviation is ≥(c−A)² xᵢ².
By containment of supports, summing correlations yields

    (1−p)(c−A)² ≤ ‖y−cx‖²/X
      = [s₀(4096−s₀) − 2cw(4096−s₀)]/X + c²
      ≤ [512·3584 − 2cw·3584]/X + c².

The numerator is increasing up to 512. The [exact rational check](checks.txt)
gives a strictly positive left-minus-right gap at each of the five
weights, a contradiction. This use of the strict classification
on proper halves includes no application at weight 128 on eleven
bits. The argument does not rule out value dimension four.
