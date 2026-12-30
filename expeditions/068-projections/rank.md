# How few output bits could suffice?

Let S be the support, s=|S|≤512. Under the full-span assumptions,
[the projection bounds](projection.md) exclude nonzero binary linear
projections f of weights ≤256. We extend the exclusion to 264.
In eleven variables a binary polynomial of degree ≤4 has weight
divisible by four. Expand its XOR in integers: a single monomial
has weight divisible by 128, pair products by eight, and the other
terms have coefficients divisible by four. Thus only 260 and 264
need consideration.

## Control the small character sums separately

For w in {260,264} let x and y be the vectors of nontrivial
character sums on supp f and S respectively. Their squared norms
and inner product by orthogonality and containment are

    X = w(2048−w),    s(2048−s),    w(2048−s).

For a coordinate with |xᵢ|>w−256 orient the common sign so xᵢ>0.
The lighter half of f has weight a<128. If a=0 then yᵢ≤68.
At a=64,96,112,120 the [ten-bit table](projection.md) gives
respectively yᵢ≤−6,8,6,−10, and xᵢ=w−2a. Thus yᵢ≤A xᵢ
for A=68/w. The remaining coordinates account for at most
p=2047(w−256)²/X of the squared norm X. Set c=5/2. We would have

    (1−p)(c−A)² ≤ ‖y−cx‖² / X
                  ≤ 512·1536/X − 2c·1536/(2048−w) + c².

The left bound exceeds the right by 165527091/163676500 for
260 and 476825/32055804 for 264. These are exact rational
[checks](checks.py). The small coordinates were allowed arbitrary
yᵢ. In particular the strict low-weight theorem was never used at 128.

## Count output coordinates

Write D for the binary span of the values of R and m for its
dimension. All 2^m−1 nonzero linear functionals on D yield nonzero
projections. Each supported position contributes to exactly 2^(m−1)
of them. Thus

    268(2^m−1) ≤ 512·2^(m−1),

forcing m≤4. This **upper** bound uses the absence of empty
six-flats in E. In contrast the [lower bound m≥5](quartic.md)
uses the top restriction and small support, irrespective of empty
flats. Their contradiction eliminates full span for the chosen
minimum-span solution.
